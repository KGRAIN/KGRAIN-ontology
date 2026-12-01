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
"esco": Namespace("http://data.europa.eu/esco/model#"),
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


##### Reading the ESCO export
esco_skill_of_label = {}
with open("data/raw/esco/skills_en.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        esco_skill_of_label[row["preferredLabel"]] = row


##### Our skills -> ESCO skills
# Our choice: for each KGRAIN skill (the names used in pitchnode.py), the ESCO
# skill with the closest meaning, written exactly as ESCO's preferredLabel.
# None = ESCO has no skill close enough, so we do not link it.
ESCO_LABEL_OF_SKILL = {
    # field-specific (technical questions)
    "SystemDesign": "system design",
    "CADDesign": "use CAD software",
    "CivilEngineering": "civil engineering",
    "Security": "implement ICT security policies",
    "SoftwareTesting": "develop automated software tests",
    "DataEngineering": "data engineering",
    "DevOps": "DevOps",
    "RealTimeCommunication": "real-time computing",
    "AsynchronousProgramming": None,
    "RESTAPIs": "web services",
    "Databases": "database management systems",
    "Monitoring": "monitor system performance",
    "PerformanceOptimization": "ICT performance analysis methods",
    # general (behavioral and HR questions)
    "CareerPlanning": "manage personal professional development",
    "ProblemSolving": "solve problems",
    "Teamwork": "work in teams",
    "Communication": "use communication techniques",
    "Accountability": "accept own accountability",
    "Responsibility": "assume responsibility",
    "TimeManagement": "manage time",
    "Planning": "plan",
    "Ownership": "show commitment",
    "Initiative": "show initiative",
    "AnalyticalThinking": "think analytically",
    "LearningAgility": "demonstrate willingness to learn",
}

for skill in ESCO_LABEL_OF_SKILL:
    label = ESCO_LABEL_OF_SKILL[skill]
    if label is None:
        continue

    # A typo in the label would silently link nothing. So we check that the label is actually in ESCO's data.
    if label not in esco_skill_of_label:
        print("Not found in ESCO ->", skill, ":", label)
        continue

    row = esco_skill_of_label[label]
    skill_node = pfs["kg-res"]["Skill_" + skill]
    esco_skill = URIRef(row["conceptUri"])   # ESCO's own URI, so it matches ESCO's data

    # a Skill is alignedWith only esco:Skill.
    graph.add( (skill_node, pfs["kgrain"]["alignedWith"], esco_skill) )
    graph.add( (esco_skill, a, pfs["esco"]["Skill"]) )
    graph.add( (esco_skill, pfs["rdfs"]["label"], Literal(row["preferredLabel"], lang="en")) )

    # ESCO's own description of the skill.
    graph.add( (esco_skill, pfs["rdfs"]["comment"], Literal(row["description"], lang="en")) )


output_file = "data/esco.ttl"
temp = graph.serialize(format="turtle", encoding="utf-8", destination=output_file)
print(len(graph), "triples")