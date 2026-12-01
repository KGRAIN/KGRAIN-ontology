##### Graph stuff
import rdflib
import csv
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
# WHY: the synthetic data is built on top of the real PitchNode sessions,
# so we read pitchnode.ttl (made by pitchnode.py). Run pitchnode.py first.
pitchnode = init_kg()
pitchnode.parse("data/pitchnode.ttl")

kgrain = pfs["kgrain"]
res = pfs["kg-res"]

# Small helpers so the code below reads like the schema.
def name(node):
    # kg-res:Skill_Databases -> "Skill_Databases"; kgrain:Technical -> "Technical"
    return str(node).split("/")[-1].split("#")[-1]

def decimal(number):
    return Literal(str(round(number, 3)), datatype=XSD.decimal)

def integer(number):
    return Literal(number, datatype=XSD.integer)



#### EVERYTHING BELOW IS SYNTHETIC. PitchNode does not record any of it.



##### 1. Difficulty levels and scale settings
# Each difficulty level has one base level, and each
# session uses one ScaleSettings (cut points and CV raise).
BASE_LEVEL = {"Easy": 0.3, "Medium": 0.5, "Hard": 0.7}   # same numbers as the difficulty scores
LOWER_CUT_POINT = 0.0
UPPER_CUT_POINT = 1.0
CV_RAISE = 0.1

for level in BASE_LEVEL:
    graph.add( (kgrain[level], kgrain["hasBaseLevel"], decimal(BASE_LEVEL[level])) )

scale = res["ScaleSettings_Default"]
graph.add( (scale, a, kgrain["ScaleSettings"]) )
graph.add( (scale, kgrain["hasLowerCutPoint"], decimal(LOWER_CUT_POINT)) )
graph.add( (scale, kgrain["hasUpperCutPoint"], decimal(UPPER_CUT_POINT)) )
graph.add( (scale, kgrain["hasCVRaise"], decimal(CV_RAISE)) )


##### 2. Selection rules, in order, per interview type
# "How the next question is chosen".
RULE_ORDER = {
    "Technical": ["Opening", "EasierQuestion", "PrerequisiteCheck", "FollowUp", "HarderQuestion", "NewSkill", "Revisit"],
    "Behavioral": ["Opening", "CriterionFollowUp", "NewSkill", "Revisit"],
    "HR": ["Opening", "CriterionFollowUp", "NewSkill", "Revisit"],
}
# Which band makes a rule apply (only the rules that react to the last answer).
RULE_BAND = {"EasierQuestion": "Weak", "PrerequisiteCheck": "Weak",
             "FollowUp": "Strong", "HarderQuestion": "Strong"}

for rule in RULE_BAND:
    graph.add( (kgrain[rule], kgrain["triggeredByBand"], kgrain[RULE_BAND[rule]]) )

for t in RULE_ORDER:
    rules = RULE_ORDER[t]
    for i in range(len(rules)):
        position = res["RulePosition_" + t + "_" + str(i + 1)]
        graph.add( (position, a, kgrain["RulePosition"]) )
        graph.add( (kgrain[t], kgrain["hasRulePosition"], position) )
        graph.add( (position, kgrain["usesRule"], kgrain[rules[i]]) )
        graph.add( (position, kgrain["hasPosition"], integer(i + 1)) )
        # The first position uses Opening and nothing comes before it
        # The last one has nothing after it.
        if i == 0:
            graph.add( (position, a, kgrain["FirstRulePosition"]) )
        if i == len(rules) - 1:
            graph.add( (position, a, kgrain["LastRulePosition"]) )
        else:
            graph.add( (position, kgrain["hasNext"], res["RulePosition_" + t + "_" + str(i + 2)]) )


##### 3. Skills: fields, prerequisites, subskills
# Field of each field-specific skill (a field-specific skill belongs to a field).
SKILL_FIELD = {
    "SystemDesign": "Computing", "Security": "Computing", "SoftwareTesting": "Computing",
    "DataEngineering": "Computing", "DevOps": "Computing", "RealTimeCommunication": "Computing",
    "AsynchronousProgramming": "Computing", "RESTAPIs": "Computing", "Databases": "Computing",
    "Monitoring": "Computing", "PerformanceOptimization": "Computing",
    "CADDesign": "Engineering", "CivilEngineering": "Engineering",
}
# (skill, its direct prerequisite)
PREREQUISITES = [
    ("SystemDesign", "RESTAPIs"),
    ("SystemDesign", "Databases"),
    ("RESTAPIs", "AsynchronousProgramming"),
    ("RealTimeCommunication", "AsynchronousProgramming"),
    ("DataEngineering", "Databases"),
    ("PerformanceOptimization", "Monitoring"),
    ("DevOps", "SoftwareTesting"),
    ("CivilEngineering", "CADDesign"),
]
# (skill, one of its subskills)
SUBSKILLS = [
    ("SystemDesign", "PerformanceOptimization"),
    ("SystemDesign", "Security"),
    ("Teamwork", "Communication"),
]
# General skills that appear only in the tables below .
GENERAL_SKILLS = ["Communication", "Teamwork", "ProblemSolving", "AnalyticalThinking",
                  "Planning", "TimeManagement", "Accountability", "LearningAgility"]

for skill in SKILL_FIELD:
    field_node = res["Field_" + SKILL_FIELD[skill]]
    graph.add( (field_node, a, kgrain["Field"]) )
    graph.add( (res["Skill_" + skill], a, kgrain["Skill"]) )
    graph.add( (res["Skill_" + skill], kgrain["hasSkillType"], kgrain["FieldSpecific"]) )
    graph.add( (res["Skill_" + skill], kgrain["belongsToField"], field_node) )

for skill in GENERAL_SKILLS:
    graph.add( (res["Skill_" + skill], a, kgrain["Skill"]) )
    graph.add( (res["Skill_" + skill], kgrain["hasSkillType"], kgrain["General"]) )

for skill, prerequisite in PREREQUISITES:
    graph.add( (res["Skill_" + skill], kgrain["hasPrerequisite"], res["Skill_" + prerequisite]) )

for skill, subskill in SUBSKILLS:
    graph.add( (res["Skill_" + skill], kgrain["hasSubskill"], res["Skill_" + subskill]) )


##### 4. Skills each job description requires
# Every job description of a profession requires the same skills.
# (skill, importance rating 1-5)
PROFESSION_REQUIREMENTS = {
    "SoftwareDeveloper": [("SystemDesign", 5), ("RESTAPIs", 5), ("Databases", 4), ("AsynchronousProgramming", 4),
                          ("RealTimeCommunication", 3), ("SoftwareTesting", 3), ("ProblemSolving", 4), ("Communication", 3), ("Teamwork", 3)],
    "DataEngineer": [("DataEngineering", 5), ("Databases", 5), ("PerformanceOptimization", 3), ("Monitoring", 3),
                     ("ProblemSolving", 4), ("Communication", 3), ("Teamwork", 3)],
    "DataScientist": [("AnalyticalThinking", 5), ("Databases", 4), ("DataEngineering", 3), ("Communication", 4)],
    "DevOpsEngineer": [("DevOps", 5), ("Monitoring", 4), ("Security", 4), ("PerformanceOptimization", 3),
                       ("ProblemSolving", 4), ("Teamwork", 3)],
    "CADDesigner": [("CADDesign", 5), ("CivilEngineering", 3), ("TimeManagement", 3), ("Teamwork", 3)],
    "CivilEngineer": [("CivilEngineering", 5), ("CADDesign", 4), ("Planning", 4), ("Communication", 3), ("Teamwork", 3)],
    "Nurse": [("Communication", 5), ("Teamwork", 5), ("Accountability", 4), ("ProblemSolving", 4)],
}

required_of_jd = {}   # job description -> list of (skill, rating)

for jd in pitchnode.subjects(a, kgrain["JobDescription"]):
    profession = pitchnode.value(jd, kgrain["forProfession"])
    if profession is None:
        continue
    requirements = PROFESSION_REQUIREMENTS[name(profession).replace("Profession_", "")]
    required_of_jd[jd] = requirements
    for skill, rating in requirements:
        # Reification: the rating belongs to "this skill in this job description".
        requirement = res["SkillRequirement_" + name(jd).replace("JobDescription_", "") + "_" + skill]
        graph.add( (requirement, a, kgrain["SkillRequirement"]) )
        graph.add( (jd, kgrain["hasSkillRequirement"], requirement) )
        graph.add( (requirement, kgrain["requiresSkill"], res["Skill_" + skill]) )
        graph.add( (requirement, kgrain["hasImportanceRating"], integer(rating)) )


##### 5. Skills each CV mentions
# Rule: a CV mentions every skill its job description rates 5, 
# plus one skill no job asks for.
EXTRA_CV_SKILL = "LearningAgility"

mentions_of_cv = {}   # cv -> list of skill names

for session in pitchnode.subjects(a, kgrain["Session"]):
    cv = pitchnode.value(session, kgrain["usesCV"])
    jd = pitchnode.value(session, kgrain["usesJobDescription"])
    if cv is None or jd not in required_of_jd:
        continue
    if cv not in mentions_of_cv:
        mentions_of_cv[cv] = [EXTRA_CV_SKILL]
    for skill, rating in required_of_jd[jd]:
        if rating == 5 and skill not in mentions_of_cv[cv]:
            mentions_of_cv[cv].append(skill)

for cv in mentions_of_cv:
    for skill in mentions_of_cv[cv]:
        graph.add( (cv, kgrain["mentionsSkill"], res["Skill_" + skill]) )


##### 6. Follow-up questions
# Rule: a technical question gets one follow-up about edge cases; 
# a behavioral or HR question gets one follow-up per criterion of its rubric.
FOLLOW_UP_MINUTES = 3

for question in list(pitchnode.subjects(a, kgrain["Question"])):
    t = pitchnode.value(question, kgrain["hasInterviewType"])
    rubric = pitchnode.value(question, kgrain["usesRubric"])

    criteria = []
    if name(t) == "Technical":
        criteria.append(res["Criterion_edge_case_awareness"])
    else:
        for rubric_criterion in pitchnode.objects(rubric, kgrain["hasRubricCriterion"]):
            criteria.append(pitchnode.value(rubric_criterion, kgrain["hasCriterion"]))

    for criterion in criteria:
        key = name(criterion).replace("Criterion_", "")
        label = str(pitchnode.value(criterion, RDFS.label))
        follow_up = res[name(question) + "_FollowUp_" + key]
        graph.add( (question, kgrain["hasFollowUp"], follow_up) )
        graph.add( (follow_up, a, kgrain["Question"]) )
        graph.add( (follow_up, RDFS.label, Literal("Follow-up: can you say more about the " + label.lower() + " part of your answer?")) )
        graph.add( (follow_up, kgrain["asksAboutCriterion"], criterion) )
        graph.add( (follow_up, kgrain["hasExpectedMinutes"], decimal(FOLLOW_UP_MINUTES)) )
        # Same bank, type, rubric, skill and difficulty as the question it follows.
        for bank in pitchnode.subjects(kgrain["hasQuestion"], question):
            graph.add( (bank, kgrain["hasQuestion"], follow_up) )
        for p in ["hasInterviewType", "usesRubric", "hasMainSkill", "hasDifficultyLevel", "hasDifficultyScore", "hasBankPosition"]:
            value = pitchnode.value(question, kgrain[p])
            if value is not None:
                graph.add( (follow_up, kgrain[p], value) )


##### 7. Correctness labels for technical answers
# Rule: from the real "technical correctness" criterion score.
CORRECT_FROM = 0.7
PARTLY_CORRECT_FROM = 0.4

for answer in pitchnode.subjects(a, kgrain["Answer"]):
    for criterion_score in pitchnode.objects(answer, kgrain["hasCriterionScore"]):
        if pitchnode.value(criterion_score, kgrain["hasCriterion"]) != res["Criterion_technical_correctness"]:
            continue
        score = float(pitchnode.value(criterion_score, kgrain["hasScore"]))
        if score >= CORRECT_FROM:
            label = "Correct"
        elif score >= PARTLY_CORRECT_FROM:
            label = "PartlyCorrect"
        else:
            label = "Incorrect"
        graph.add( (answer, kgrain["hasCorrectnessLabel"], kgrain[label]) )


##### 8. Per session: scale, estimates, selection decisions, stop reason
# PitchNode asks its questions in a fixed order; it is not adaptive yet.
# So we replay each session and record what KGRAIN would store.
START_STANDARD_ERROR = 0.3
STANDARD_ERROR_SHRINK = 0.8     # each answer makes the estimate 20% more certain

for session in pitchnode.subjects(a, kgrain["Session"]):
    short_id = name(session).replace("Session_", "")
    t = name(pitchnode.value(session, kgrain["hasInterviewType"]))
    level = name(pitchnode.value(session, kgrain["hasChosenDifficultyLevel"]))
    cv = pitchnode.value(session, kgrain["usesCV"])
    graph.add( (session, kgrain["usesScaleSettings"], scale) )

    # The turns of this session, in order: turn number -> turn
    turn_of_number = {}
    for turn in pitchnode.subjects(kgrain["subEventOf"], session):
        turn_of_number[int(pitchnode.value(turn, kgrain["hasTurnNumber"]))] = turn
    numbers = sorted(turn_of_number)

    # Estimates (Technical only): current estimate of each skill -> (node, value, standard error)
    current = {}
    if t == "Technical":
        for n in numbers:
            question = pitchnode.value(turn_of_number[n], kgrain["asksQuestion"])
            skill = pitchnode.value(question, kgrain["hasMainSkill"])
            if skill is None or skill in current:
                continue
            # Starting estimate = base level of the chosen difficulty + CV raise if the CV mentions the skill.
            raise_ = 0.0
            if cv in mentions_of_cv and name(skill).replace("Skill_", "") in mentions_of_cv[cv]:
                raise_ = CV_RAISE
            value = min(BASE_LEVEL[level] + raise_, UPPER_CUT_POINT)
            estimate = res["SkillEstimate_" + short_id + "_" + name(skill).replace("Skill_", "") + "_0"]
            graph.add( (estimate, a, kgrain["StartingEstimate"]) )
            graph.add( (session, kgrain["hasSkillEstimate"], estimate) )
            graph.add( (estimate, kgrain["forSkill"], skill) )
            graph.add( (estimate, kgrain["hasValue"], decimal(value)) )
            graph.add( (estimate, kgrain["hasStandardError"], decimal(START_STANDARD_ERROR)) )
            graph.add( (estimate, kgrain["hasAppliedBaseLevel"], decimal(BASE_LEVEL[level])) )
            graph.add( (estimate, kgrain["hasAppliedCVRaise"], decimal(raise_)) )
            current[skill] = (estimate, value, START_STANDARD_ERROR)

    covered = []          # main skills asked so far
    minutes = 0.0
    previous_answer = None
    for n in numbers:
        turn = turn_of_number[n]
        question = pitchnode.value(turn, kgrain["asksQuestion"])
        skill = pitchnode.value(question, kgrain["hasMainSkill"])
        answer = pitchnode.value(turn, kgrain["hasAnswer"])

        # Selection decision. Turn 1: no opening question exists, so Opening is
        # skipped and NewSkill picks. Later turns: NewSkill if the skill is new,
        # otherwise Revisit.
        decision = res["SelectionDecision_" + short_id + "_" + str(n)]
        graph.add( (decision, a, kgrain["SelectionDecision"]) )
        graph.add( (turn, kgrain["hasSelectionDecision"], decision) )
        if n == numbers[0]:
            graph.add( (decision, kgrain["hasSkippedRule"], kgrain["Opening"]) )
        if skill in covered:
            graph.add( (decision, kgrain["usesRule"], kgrain["Revisit"]) )
        else:
            graph.add( (decision, kgrain["usesRule"], kgrain["NewSkill"]) )
        if previous_answer is not None:
            graph.add( (decision, kgrain["triggeredByAnswer"], previous_answer) )
        if skill in current:
            # the estimate the decision looking for
            graph.add( (decision, kgrain["used"], current[skill][0]) )

        # Update the estimate with this answer: new value = average of old value
        # and answer score, kept between the cut points.
        if skill in current and answer is not None:
            old_node, old_value, old_error = current[skill]
            score = float(pitchnode.value(answer, kgrain["hasScore"]))
            value = max(LOWER_CUT_POINT, min(UPPER_CUT_POINT, (old_value + score) / 2))
            error = old_error * STANDARD_ERROR_SHRINK
            estimate = res["SkillEstimate_" + short_id + "_" + name(skill).replace("Skill_", "") + "_" + str(n)]
            graph.add( (estimate, a, kgrain["SkillEstimate"]) )
            graph.add( (session, kgrain["hasSkillEstimate"], estimate) )
            graph.add( (estimate, kgrain["forSkill"], skill) )
            graph.add( (estimate, kgrain["hasValue"], decimal(value)) )
            graph.add( (estimate, kgrain["hasStandardError"], decimal(error)) )
            graph.add( (estimate, kgrain["replaces"], old_node) )
            graph.add( (estimate, kgrain["wasDerivedFrom"], answer) )
            current[skill] = (estimate, value, error)

        covered.append(skill)
        minutes = minutes + float(pitchnode.value(question, kgrain["hasExpectedMinutes"]))
        previous_answer = answer

    # Stop reason: time is up when the asked questions fill the session length.
    length = int(pitchnode.value(session, kgrain["hasLengthInMinutes"]))
    if minutes >= length:
        graph.add( (session, kgrain["hasStopReason"], kgrain["TimeUp"]) )


output_file = "data/synthetic.ttl"
temp = graph.serialize(format="turtle", encoding="utf-8", destination=output_file)
print(len(graph), "triples")