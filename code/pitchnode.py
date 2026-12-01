##### Graph stuff
import rdflib
import csv
import json
from rdflib import URIRef, Graph, Namespace, Literal
from rdflib import OWL, RDF, RDFS, XSD, TIME
# Prefixes
name_space = "https://kgrain.github.io/"
pfs = {
"kg-res": Namespace(f"{name_space}resource/"),
"kgrain": Namespace(f"{name_space}ontology#"),
"geo": Namespace("http://www.opengis.net/ont/geosparql#"),
"geof": Namespace("http://www.opengis.net/def/function/geosparql/"),
"sf": Namespace("http://www.opengis.net/ont/sf#"),
"wd": Namespace("http://www.wikidata.org/entity/"),
"wdt": Namespace("http://www.wikidata.org/prop/direct/"),
"dbo": Namespace("http://dbpedia.org/ontology/"),
"time": Namespace("http://www.w3.org/2006/time#"),
"ssn": Namespace("http://www.w3.org/ns/ssn/"),
"sosa": Namespace("http://www.w3.org/ns/sosa/"),
"cdt": Namespace("http://w3id.org/lindt/custom_datatypes#"),
"ex": Namespace("https://example.com/"),
"rdf": RDF,
"rdfs": RDFS,
"xsd": XSD,
"owl": OWL,
"time": TIME
}
# Initialization shortcut
def init_kg(prefixes=pfs):
    kg = Graph()
    for prefix in pfs:
        kg.bind(prefix, pfs[prefix])
    return kg
# rdf:type shortcut
a = pfs["rdf"]["type"]

# Initialize an empty graph
graph = init_kg()

# Initialize from a file
# filename = "path/to/file"
# with open(filename, "w") as f:
#     graph.parse(f)

# Read an export
def load(name):
    with open(f"data/raw/{name}_rows.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

TYPE = {"technical": "Technical", "behavioral": "Behavioral", "hr": "HR"}
DIFFICULTY = {"easy": "Easy", "medium": "Medium", "hard": "Hard"}

# A rule table is used in steps 2 and 3. It returns the value of the first
# keyword found in the text, or None if no keyword is found.
def first_match(text, rules):
    text = text.lower()
    for keyword, value in rules:
        if keyword in text:
            return value
    return None

# Rows that no rule matched. Printed at the end, so you know what to add.
not_matched = []

##### 1. Rubrics  (table: rubrics)
rubric_rows = load("rubrics")

# every RubricCriterion has exactly one weight, but PitchNode stores none. 
# We split the weight equally, so we first count the criteria
# of each rubric (Technical has 5, Behavioral 4, HR 4).
count = {"Technical": 0, "Behavioral": 0, "HR": 0}
for row in rubric_rows:
    t = TYPE[row["interview_type"]]
    count[t] = count[t] + 1

# synthetic thresholds (scores are 0-1):
# below 0.4 = Weak, 0.4 to 0.7 = Acceptable, 0.7 and above = Strong
LOW_SCORE_THRESHOLD = "0.4"
WEAK_THRESHOLD = "0.4"
STRONG_THRESHOLD = "0.7"


# One Rubric per interview type.
for t in count:
    # a rubric has exactly one low-score threshold.
    rubric = pfs["kg-res"]["Rubric_" + t]

    graph.add( (rubric, a, pfs["kgrain"]["Rubric"]) )
    graph.add( (rubric, pfs["kgrain"]["hasLowScoreThreshold"], Literal(LOW_SCORE_THRESHOLD, datatype=XSD.decimal)) )
    # each InterviewType has exactly one weak and one strong threshold
    graph.add( (pfs["kgrain"][t], pfs["kgrain"]["hasWeakThreshold"], Literal(WEAK_THRESHOLD, datatype=XSD.decimal)) )
    graph.add( (pfs["kgrain"][t], pfs["kgrain"]["hasStrongThreshold"], Literal(STRONG_THRESHOLD, datatype=XSD.decimal)) )


for row in rubric_rows:
    t = TYPE[row["interview_type"]]
    key = row["dimension_key"]
    rubric = pfs["kg-res"]["Rubric_" + t]
    criterion = pfs["kg-res"]["Criterion_" + key]
    rubric_criterion = pfs["kg-res"]["RubricCriterion_" + t + "_" + key]

    graph.add( (criterion, a, pfs["kgrain"]["Criterion"]) )
    graph.add( (criterion, pfs["rdfs"]["label"], Literal(row["dimension_label"])) )
    graph.add( (rubric, pfs["kgrain"]["hasRubricCriterion"], rubric_criterion) )
    graph.add( (rubric_criterion, a, pfs["kgrain"]["RubricCriterion"]) )
    graph.add( (rubric_criterion, pfs["kgrain"]["hasCriterion"], criterion) )


    # synthetic: equal weights (1/5 = 0.2, 1/4 = 0.25)
    weight = round(1 / count[t], 4)
    graph.add( (rubric_criterion, pfs["kgrain"]["hasWeight"], Literal(str(weight), datatype=XSD.decimal)) )

    # each rubric words its criterion differently.
    graph.add( (rubric_criterion, pfs["rdfs"]["comment"], Literal(row["description"])) )




##### 2. Questions  (table: questions)
# Pitchnode writes new questions for every session
# a question gets its skill from keywords in its text.

# synthetic: keyword -> skill. The first keyword found wins, so the more
# specific keywords come first (e.g. "autocad" before "latency"). 
# Technical questions test field-specific skills,
# behavioral and HR questions test general skills.
TECHNICAL_SKILL_RULES = [
    ("end-to-end architecture", "SystemDesign"),
    ("end\u2011to\u2011end architecture", "SystemDesign"),   # PitchNode writes some hyphens as \u2011
    ("autocad", "CADDesign"),
    ("autolisp", "CADDesign"),
    ("autodesk", "CADDesign"),
    ("navisworks", "CADDesign"),
    ("p&id", "CADDesign"),
    ("stormwater", "CivilEngineering"),
    ("grading", "CivilEngineering"),
    ("guardrail", "Security"),
    ("testing strategy", "SoftwareTesting"),
    ("regression", "SoftwareTesting"),
    ("kafka", "DataEngineering"),
    ("dbt", "DataEngineering"),
    ("iceberg", "DataEngineering"),
    ("snowflake", "DataEngineering"),
    ("etl pipeline", "DataEngineering"),
    ("ci/cd", "DevOps"),
    ("containerize", "DevOps"),
    ("docker", "DevOps"),
    ("webrtc", "RealTimeCommunication"),
    ("websocket", "RealTimeCommunication"),
    ("asynchronous", "AsynchronousProgramming"),
    ("restful", "RESTAPIs"),
    ("rest endpoint", "RESTAPIs"),
    ("postgresql", "Databases"),
    ("data warehouse", "Databases"),
    ("database schema", "Databases"),
    ("monitoring", "Monitoring"),
    ("latency", "PerformanceOptimization"),
    ("caching", "PerformanceOptimization"),
]

GENERAL_SKILL_RULES = [
    ("five years", "CareerPlanning"),
    ("production issue", "ProblemSolving"),
    ("incident", "ProblemSolving"),
    ("root cause", "ProblemSolving"),
    ("drift", "ProblemSolving"),
    ("tasked with", "ProblemSolving"),
    ("coordinat", "Teamwork"),
    ("stakeholder", "Teamwork"),
    ("collaborat", "Teamwork"),
    ("contributed", "Teamwork"),
    ("educate", "Communication"),
    ("communicat", "Communication"),
    ("error", "Accountability"),
    ("failure", "Accountability"),
    ("security", "Responsibility"),
    ("deadline", "TimeManagement"),
    ("lead time", "TimeManagement"),
    ("zero-downtime", "Planning"),
    ("zero\u2011downtime", "Planning"),
    ("designed and delivered", "Ownership"),
    ("automated", "Initiative"),
    ("built observability", "Initiative"),
    ("evidence", "AnalyticalThinking"),
    ("learn", "LearningAgility"),
]

# synthetic: the question gets the session's difficulty 
# Technical questions also need a number.
SCORE_OF_LEVEL = {"Easy": "0.3", "Medium": "0.5", "Hard": "0.7"}

for row in load("questions"):
    t = TYPE[row["interview_type"]]
    question = pfs["kg-res"]["Question_" + row["id"][:8]]

    # One question bank per interview type.
    bank = pfs["kg-res"]["QuestionBank_" + t]
    graph.add( (bank, a, pfs["kgrain"]["QuestionBank"]) )
    graph.add( (bank, pfs["kgrain"]["hasQuestion"], question) )

    # Facts PitchNode does store.
    graph.add( (question, a, pfs["kgrain"]["Question"]) )
    graph.add( (question, pfs["rdfs"]["label"], Literal(row["prompt"])) )
    graph.add( (question, pfs["kgrain"]["hasBankPosition"], Literal(int(row["order"]), datatype=XSD.integer)) )
    graph.add( (question, pfs["kgrain"]["hasInterviewType"], pfs["kgrain"][t]) )
    graph.add( (question, pfs["kgrain"]["usesRubric"], pfs["kg-res"]["Rubric_" + t]) )
    graph.add( (question, pfs["kgrain"]["hasExpectedMinutes"], Literal("6", datatype=XSD.decimal)) ) # Approx. 6 minutes per question

    # axiom asks for a difficulty score only on technical questions.
    level = DIFFICULTY[row["difficulty"]]
    graph.add( (question, pfs["kgrain"]["hasDifficultyLevel"], pfs["kgrain"][level]) )
    if t == "Technical":
        graph.add( (question, pfs["kgrain"]["hasDifficultyScore"], Literal(SCORE_OF_LEVEL[level], datatype=XSD.decimal)) )

    # The skill the question tests.
    if t == "Technical":
        skill = first_match(row["prompt"], TECHNICAL_SKILL_RULES)
        skill_type = "FieldSpecific"
    else:
        skill = first_match(row["prompt"], GENERAL_SKILL_RULES)
        skill_type = "General"

    # If no keyword fits, we do not guess. We note it and add no skill.
    if skill is None:
        not_matched.append("question " + row["id"][:8] + ": " + row["prompt"][:80])
        continue

    skill_node = pfs["kg-res"]["Skill_" + skill]
    graph.add( (skill_node, a, pfs["kgrain"]["Skill"]) )
    graph.add( (skill_node, pfs["kgrain"]["hasSkillType"], pfs["kgrain"][skill_type]) )
    graph.add( (question, pfs["kgrain"]["hasMainSkill"], skill_node) )



##### 3. Sessions, candidates, job descriptions, CVs  (tables: sessions, job_descriptions)

# synthetic: PitchNode only has a free-text JD title, so a keyword in the
# title gives the profession. First keyword found wins.

PROFESSION_RULES = [
    ("data engineer", "DataEngineer"),
    ("data scientist", "DataScientist"),
    ("devops", "DevOpsEngineer"),
    ("civil", "CivilEngineer"),
    ("autocad", "CADDesigner"),
    ("nurse", "Nurse"),
    ("software", "SoftwareDeveloper"),
    ("developer", "SoftwareDeveloper"),
]

# synthetic: the field of each profession
PROFESSION_FIELD = {
    "DataEngineer": "Computing",
    "DataScientist": "Computing",
    "DevOpsEngineer": "Computing",
    "SoftwareDeveloper": "Computing",
    "CivilEngineer": "Engineering",
    "CADDesigner": "Engineering",
    "Nurse": "Healthcare",
}

for profession in PROFESSION_FIELD:
    profession_node = pfs["kg-res"]["Profession_" + profession]
    field_node = pfs["kg-res"]["Field_" + PROFESSION_FIELD[profession]]
    graph.add( (profession_node, a, pfs["kgrain"]["Profession"]) )
    graph.add( (field_node, a, pfs["kgrain"]["Field"]) )
    graph.add( (profession_node, pfs["kgrain"]["belongsToField"], field_node) )

# we can find a JD's title and company by its id.
jd_of_id = {}
for row in load("job_descriptions"):
    jd_of_id[row["id"]] = row

# The CVs that still exist (the export only has the ones sessions use).
cv_ids = []
for row in load("cvs"):
    cv_ids.append(row["id"])

# Step 4 needs each session's interview type and candidate role.
type_of_session = {}
role_of_session = {}

for row in load("sessions"):
    short_id = row["id"][:8]          # first 8 characters, enough to tell sessions apart
    session = pfs["kg-res"]["Session_" + short_id]
    t = TYPE[row["interview_type"]]

    # The session itself (all real PitchNode values).
    graph.add( (session, a, pfs["kgrain"]["Session"]) )
    graph.add( (session, pfs["kgrain"]["hasSessionID"], Literal(row["id"])) )
    graph.add( (session, pfs["kgrain"]["hasInterviewType"], pfs["kgrain"][t]) )
    graph.add( (session, pfs["kgrain"]["hasChosenDifficultyLevel"], pfs["kgrain"][DIFFICULTY[row["difficulty"]]]) )
    graph.add( (session, pfs["kgrain"]["hasLengthInMinutes"], Literal(int(row["duration"]), datatype=XSD.integer)) )

    # Supabase writes "2026-11-30 16:39:08.019435+00". xsd:dateTime needs a
    # "T" between date and time and "+00:00" at the end.
    start = row["created_at"].replace(" ", "T") + ":00"
    graph.add( (session, pfs["kgrain"]["hasStartTime"], Literal(start, datatype=XSD.dateTime)) )

    # The candidate (AgentRole pattern): Person -> CandidateRole <- Session.
    # WHY only 8 characters of the user id: enough to tell people apart,
    # and no names or emails go into the public graph.
    person = pfs["kg-res"]["Person_" + row["user_id"][:8]]
    role = pfs["kg-res"]["CandidateRole_" + short_id]
    graph.add( (person, a, pfs["kgrain"]["Person"]) )
    graph.add( (role, a, pfs["kgrain"]["CandidateRole"]) )
    graph.add( (person, pfs["kgrain"]["performsAgentRole"], role) )
    graph.add( (session, pfs["kgrain"]["providesAgentRole"], role) )

    type_of_session[row["id"]] = t
    role_of_session[row["id"]] = role

    # The job description.
    if row["jd_id"] in jd_of_id:
        jd_row = jd_of_id[row["jd_id"]]
        jd = pfs["kg-res"]["JobDescription_" + row["jd_id"][:8]]
        label = jd_row["title"].strip() + " (" + jd_row["company"].strip() + ")"
        graph.add( (jd, a, pfs["kgrain"]["JobDescription"]) )
        graph.add( (jd, pfs["rdfs"]["label"], Literal(label)) )
        graph.add( (session, pfs["kgrain"]["usesJobDescription"], jd) )

        profession = first_match(jd_row["title"], PROFESSION_RULES)
        if profession is None:
            not_matched.append("JD " + row["jd_id"][:8] + ": " + jd_row["title"])
        else:
            graph.add( (jd, pfs["kgrain"]["forProfession"], pfs["kg-res"]["Profession_" + profession]) )

    # The CV, only if there is one.
    # WHY no CV text: it holds names, phone numbers and emails.
    if row["cv_id"] in cv_ids:
        cv = pfs["kg-res"]["CV_" + row["cv_id"][:8]]
        graph.add( (cv, a, pfs["kgrain"]["CV"]) )
        graph.add( (session, pfs["kgrain"]["usesCV"], cv) )


    
##### 4. Turns, answers, criterion scores, bands  (table: evaluations)
# The turn number is simply "how many turns this session has so far + 1".

turn_count = {}        # session id -> number of turns made so far
last_turn = {}         # session id -> the previous turn (for hasNext)

for row in load("evaluations"):
    session_id = row["session_id"]
    short_id = session_id[:8]
    session = pfs["kg-res"]["Session_" + short_id]

    # Turn number: 1, 2, 3, ... inside each session.
    if session_id in turn_count:
        turn_count[session_id] = turn_count[session_id] + 1
    else:
        turn_count[session_id] = 1
    number = turn_count[session_id]

    # The turn (Sequence pattern): part of the session, asks one question.
    turn = pfs["kg-res"]["Turn_" + short_id + "_" + str(number)]
    question = pfs["kg-res"]["Question_" + row["question_id"][:8]]
    graph.add( (turn, a, pfs["kgrain"]["Turn"]) )
    graph.add( (turn, pfs["kgrain"]["subEventOf"], session) )
    graph.add( (turn, pfs["kgrain"]["hasTurnNumber"], Literal(number, datatype=XSD.integer)) )
    graph.add( (turn, pfs["kgrain"]["asksQuestion"], question) )

    # hasNext links each turn to the one after it, so the order is in the graph.
    if session_id in last_turn:
        graph.add( (last_turn[session_id], pfs["kgrain"]["hasNext"], turn) )
    last_turn[session_id] = turn

    # PitchNode scores 0-100, our thresholds are 0-1.
    answer = pfs["kg-res"]["Answer_" + row["id"][:8]]
    score = float(row["overall_score"]) / 100
    graph.add( (answer, a, pfs["kgrain"]["Answer"]) )
    graph.add( (turn, pfs["kgrain"]["hasAnswer"], answer) )
    graph.add( (answer, pfs["kgrain"]["hasScore"], Literal(str(round(score, 4)), datatype=XSD.decimal)) )
    graph.add( (answer, pfs["kgrain"]["attributedTo"], role_of_session[session_id]) )

    # The band, from the thresholds of step 1 (our axiom: every answer has one band).
    if score < float(WEAK_THRESHOLD):
        band = "Weak"
    elif score < float(STRONG_THRESHOLD):
        band = "Acceptable"
    else:
        band = "Strong"
    graph.add( (answer, pfs["kgrain"]["hasBand"], pfs["kgrain"][band]) )

    # One CriterionScore per rubric criterion.
    # dimension_scores looks like {"communication": 70, "result": 65, ...}
    dimension_scores = json.loads(row["dimension_scores"])
    for key in dimension_scores:
        criterion_score = pfs["kg-res"]["CriterionScore_" + row["id"][:8] + "_" + key]
        value = float(dimension_scores[key]) / 100
        graph.add( (criterion_score, a, pfs["kgrain"]["CriterionScore"]) )
        graph.add( (answer, pfs["kgrain"]["hasCriterionScore"], criterion_score) )
        graph.add( (criterion_score, pfs["kgrain"]["hasCriterion"], pfs["kg-res"]["Criterion_" + key]) )
        graph.add( (criterion_score, pfs["kgrain"]["hasScore"], Literal(str(round(value, 4)), datatype=XSD.decimal)) )


# kastle_members = ["Cogan", "Andrea", "Brandon"]
# for x in kastle_members:
#     # Add a specific triple
# 	# g.add( (subject_node, predicate_node, object_node) )
# 	graph.add( (pfs["ex"][x], a, pfs["ex"]["Person"]) )

output_file = "data/pitchnode.ttl"
temp = graph.serialize(format="turtle", encoding="utf-8", destination=output_file)
print(len(graph), "triples")