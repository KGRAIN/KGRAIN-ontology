# Validation
Add these prefixes for evry query before running it in Fuseki:
```
PREFIX kgrain: <https://kgrain.github.io/ontology#>
PREFIX kg-res: <https://kgrain.github.io/resource/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
```

## CQ 1: Session setup
**Competency Question:** "What interview type, difficulty level and length was `Session_ab24ff9f` set up with?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?type ?level ?minutes WHERE {
  kg-res:Session_ab24ff9f kgrain:hasInterviewType ?type ;
      kgrain:hasChosenDifficultyLevel ?level ;
      kgrain:hasLengthInMinutes ?minutes .
}
```

**Results:**
| type | level | minutes |
| :----: | :----: | :----: |
| kgrain:Technical | kgrain:Hard | 30 |

## CQ 2: Candidate
**Competency Question:** "Who is the candidate in `Session_ab24ff9f`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?person WHERE {
  kg-res:Session_ab24ff9f kgrain:providesAgentRole ?role .
  ?person kgrain:performsAgentRole ?role .
}
```

**Results:**
| person |
| :----: |
| kg-res:Person_030286bd |

## CQ 3: Job description and CV
**Competency Question:** "Which job description and CV does `Session_ab24ff9f` use?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?jobDescription ?title ?cv WHERE {
  kg-res:Session_ab24ff9f kgrain:usesJobDescription ?jobDescription .
  ?jobDescription rdfs:label ?title .
  OPTIONAL { kg-res:Session_ab24ff9f kgrain:usesCV ?cv . }
}
```

**Results:**
| jobDescription | title | cv |
| :----: | :----: | :----: |
| kg-res:JobDescription_5a93cbc3 | AI Full Stack Developer (PitchNode) | kg-res:CV_3c5638b8 |

## CQ 4: Skills a session's JD asks for
**Competency Question:** "Which skills does the job description in `Session_ed3e17a8` ask for, and how important is each one?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?rating WHERE {
  kg-res:Session_ed3e17a8 kgrain:usesJobDescription ?jd .
  ?jd kgrain:hasSkillRequirement ?req .
  ?req kgrain:requiresSkill ?skill ; kgrain:hasImportanceRating ?rating .
} ORDER BY DESC(?rating) ?skill
```

**Results:**
| skill | rating |
| :----: | :----: |
| kg-res:Skill_RESTAPIs | 5 |
| kg-res:Skill_SystemDesign | 5 |
| kg-res:Skill_AsynchronousProgramming | 4 |
| kg-res:Skill_Databases | 4 |
| kg-res:Skill_ProblemSolving | 4 |
| kg-res:Skill_Communication | 3 |
| kg-res:Skill_RealTimeCommunication | 3 |
| kg-res:Skill_SoftwareTesting | 3 |
| kg-res:Skill_Teamwork | 3 |

 
## CQ 5: Types with estimates
**Competency Question:** "Which interview types use estimated skill levels?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT DISTINCT ?type WHERE {
  ?session kgrain:hasInterviewType ?type ; kgrain:hasSkillEstimate ?estimate .
}
```

**Results:**
| type |
| :----: |
| kgrain:Technical |
 
## CQ 6: Base level of a difficulty
**Competency Question:** "What base level does difficulty level `Medium` set?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?baseLevel WHERE {
  kgrain:Medium kgrain:hasBaseLevel ?baseLevel .
}
```
 
**Results:**
| baseLevel |
| :----: |
| 0.5 |


## CQ 7: Profession of a JD
**Competency Question:** "Which profession is `JobDescription` for?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?profession WHERE {
  kg-res:JobDescription_5a93cbc3 kgrain:forProfession ?profession .
}
```

**Results:**
| profession |
| :----: |
| kg-res:Profession_SoftwareDeveloper |


## CQ 8: Fields of a profession
**Competency Question:** "Which fields is `Profession` associated with?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?field WHERE {
  kg-res:Profession_SoftwareDeveloper kgrain:belongsToField ?field .
}
```

**Results:**
| field |
| :----: |
| kg-res:Field_Computing |

## CQ 9: Most important skills of a JD
**Competency Question:** "Which skills does `JobDescription_5a93cbc3` rate as most important, and what are their ratings?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?rating WHERE {
  kg-res:JobDescription_5a93cbc3 kgrain:hasSkillRequirement ?req .
  ?req kgrain:requiresSkill ?skill ; kgrain:hasImportanceRating ?rating .
  FILTER NOT EXISTS {
    kg-res:JobDescription_5a93cbc3 kgrain:hasSkillRequirement ?other .
    ?other kgrain:hasImportanceRating ?higher .
    FILTER(?higher > ?rating)
  }
}
```
 
**Results:**
| skill | rating |
| :----: | :----: |
| kg-res:Skill_RESTAPIs | 5 |
| kg-res:Skill_SystemDesign | 5 |

 
## CQ 10: Importance of a skill
**Competency Question:** "How important is `Skill` in `JobDescription`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?rating WHERE {
  kg-res:JobDescription_5a93cbc3 kgrain:hasSkillRequirement ?req .
  ?req kgrain:requiresSkill kg-res:Skill_Databases ; kgrain:hasImportanceRating ?rating .
}
```
 
**Results:**
| rating |
| :----: |
| 4 |

 
## CQ 11: Required skills in the CV
**Competency Question:** "Which skills required by the job description in `Session` are mentioned in the CV used in `Session`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill WHERE {
  kg-res:Session_ed3e17a8 kgrain:usesJobDescription ?jd ; kgrain:usesCV ?cv .
  ?jd kgrain:hasSkillRequirement/kgrain:requiresSkill ?skill .
  ?cv kgrain:mentionsSkill ?skill .
}
```
 
**Results:**
| skill |
| :----: |
| kg-res:Skill_RESTAPIs |
| kg-res:Skill_SystemDesign |
 
## CQ 11: Skills a CV mentions
**Competency Question:** "Which skills does `CV_67fcd7fd` mention?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill WHERE {
  kg-res:CV_67fcd7fd kgrain:mentionsSkill ?skill .
}
```
 
**Results:**
| skill |
| :----: |
| kg-res:Skill_LearningAgility |
| kg-res:Skill_RESTAPIs |
| kg-res:Skill_SystemDesign |

 
## CQ 12: Required skills with no question
**Competency Question:** "Which skills required by the job description in `Session_ed3e17a8` have no question of the chosen interview type in the question bank?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill WHERE {
  kg-res:Session_ed3e17a8 kgrain:usesJobDescription ?jd ; kgrain:hasInterviewType ?type .
  ?jd kgrain:hasSkillRequirement/kgrain:requiresSkill ?skill .
  FILTER NOT EXISTS {
    ?bank kgrain:hasQuestion ?q .
    ?q kgrain:hasInterviewType ?type ; kgrain:testsSkill|kgrain:hasMainSkill ?skill .
  }
}
```
 
**Results:**
| skill |
| :----: |
| kg-res:Skill_Communication |
| kg-res:Skill_ProblemSolving |
| kg-res:Skill_Teamwork |

 
## CQ 13: Direct prerequisites
**Competency Question:** "Which skills must be learned directly before `Skill_SystemDesign`?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?prerequisite WHERE {
  kg-res:Skill_SystemDesign kgrain:hasPrerequisite ?prerequisite .
}
```
 
**Results:**
| prerequisite |
| :----: |
| kg-res:Skill_Databases |
| kg-res:Skill_RESTAPIs |

 
## CQ 14: All prerequisites
**Competency Question:** "Which skills must be learned before `Skill_SystemDesign`, directly or indirectly?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT DISTINCT ?prerequisite WHERE {
  kg-res:Skill_SystemDesign kgrain:hasPrerequisite+ ?prerequisite .
}
```
 
**Results:**
| prerequisite |
| :----: |
| kg-res:Skill_Databases |
| kg-res:Skill_RESTAPIs |
| kg-res:Skill_AsynchronousProgramming |

## CQ 15: Skills that need a skill
**Competency Question:** "Which skills have `Skill_Databases` as a direct prerequisite?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?skill WHERE {
  ?skill kgrain:hasPrerequisite kg-res:Skill_Databases .
}
```
 
**Results:**
| skill |
| :----: |
| kg-res:Skill_SystemDesign |
| kg-res:Skill_DataEngineering |

 
## CQ 16: Direct subskills
**Competency Question:** "Which subskills directly make up `Skill_SystemDesign`?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?subskill WHERE {
  kg-res:Skill_SystemDesign kgrain:hasSubskill ?subskill .
}
```
 
**Results:**
| subskill |
| :----: |
| kg-res:Skill_PerformanceOptimization |
| kg-res:Skill_Security |

 

## CQ 17: Skill type
**Competency Question:** "Is `Skill_Databases` field-specific or general?"

**Bridged Datasets:** PitchNode, ESCO

**SPARQL Query:**
```
SELECT ?skillType ?escoLabel WHERE {
  kg-res:Skill_Databases kgrain:hasSkillType ?skillType .
  OPTIONAL { kg-res:Skill_Databases kgrain:alignedWith ?esco . ?esco rdfs:label ?escoLabel . }
}
```

**Results:**
| skillType | escoLabel |
| :----: | :----: |
| kgrain:FieldSpecific | database management systems |

## CQ 18: Field of a skill
**Competency Question:** "Which field does the field-specific skill `Skill_CADDesign` belong to?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?field WHERE {
  kg-res:Skill_CADDesign kgrain:hasSkillType kgrain:FieldSpecific ;
                         kgrain:belongsToField ?field .
}
```
 
**Results:**
| field |
| :----: |
| kg-res:Field_Engineering |
 

## CQ 19: Skills a question tests
**Competency Question:** "Which skills does `Question_5e428d9c` test, and which one is its main skill?"

**Bridged Datasets:** PitchNode, ESCO

**SPARQL Query:**
```
SELECT DISTINCT ?skill ?isMainSkill ?escoSkill ?escoLabel WHERE {
  kg-res:Question_5e428d9c kgrain:testsSkill|kgrain:hasMainSkill ?skill .
  BIND(EXISTS { kg-res:Question_5e428d9c kgrain:hasMainSkill ?skill } AS ?isMainSkill)
  OPTIONAL { ?skill kgrain:alignedWith ?escoSkill . ?escoSkill rdfs:label ?escoLabel . }
}
```

**Results:**
| skill | isMainSkill | escoSkill | escoLabel |
| :----: | :----: | :----: | :----: |
| kg-res:Skill_SystemDesign | true | http://data.europa.eu/esco/skill/fae27053-8924-4bfd-b565-c9fe502044c9 | system design |


## CQ 20: Interview type of a question
**Competency Question:** "Which interview type is `Question_5e428d9c` for?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?type WHERE {
  kg-res:Question_5e428d9c kgrain:hasInterviewType ?type .
}
```

**Results:**
| type |
| :----: |
| kgrain:Technical |


## CQ 21: Difficulty score
**Competency Question:** "What is the difficulty score of `Question_5e428d9c`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?score WHERE {
  kg-res:Question_5e428d9c kgrain:hasDifficultyScore ?score .
}
```

**Results:**
| score |
| :----: |
| 0.7 |


## CQ 22: Difficulty level
**Competency Question:** "What difficulty level does `Question_5e428d9c` have?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?level WHERE {
  kg-res:Question_5e428d9c kgrain:hasDifficultyLevel ?level .
}
```

**Results:**
| level |
| :----: |
| kgrain:Hard |


## CQ 23: Expected minutes
**Competency Question:** "How many minutes is `Question_5e428d9c` expected to take?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?minutes WHERE {
  kg-res:Question_5e428d9c kgrain:hasExpectedMinutes ?minutes .
}
```

**Results:**
| minutes |
| :----: |
| 6.0 |


## CQ 24: Rubric of a question
**Competency Question:** "Which rubric is used to score answers to `Question_5e428d9c`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?rubric WHERE {
  kg-res:Question_5e428d9c kgrain:usesRubric ?rubric .
}
```

**Results:**
| rubric |
| :----: |
| kg-res:Rubric_Technical |


## CQ 25: Questions by skill and level
**Competency Question:** "Which questions test `Skill_DataEngineering` at difficulty level `Medium`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?question ?prompt WHERE {
  ?question kgrain:testsSkill|kgrain:hasMainSkill kg-res:Skill_DataEngineering ;
            kgrain:hasDifficultyLevel kgrain:Medium ;
            rdfs:label ?prompt .
}
```

**Results:**
| question | prompt |
| :----: | :----: |
| kg-res:Question_851e5cf7 | Suppose your team needs to provision a new analytics data warehouse for a reporting workload that requires ... |
| kg-res:Question_85ef1a33 | Describe the key design considerations you would apply when building a near‑real‑time Kafka‑to‑S3 ingestion... |
| kg-res:Question_d62c028d | You reduced Snowflake transformation runtime by using incremental dbt materializations and clustering keys.... |
| kg-res:Question_e4e30ffc | You implemented automated data‑quality checks with Great Expectations and dbt tests. How would you structur... |
| kg-res:Question_fc05f898 | In your Real‑Time Urban Mobility Lakehouse project you used Apache Iceberg for ACID‑compliant tables. What ... |

## CQ 26: Hardest technical question on a skill
**Competency Question:** "Which technical question on `Skill_RealTimeCommunication` has the highest difficulty score?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?question ?score WHERE {
  ?question kgrain:testsSkill|kgrain:hasMainSkill kg-res:Skill_RealTimeCommunication ;
            kgrain:hasInterviewType kgrain:Technical ;
            kgrain:hasDifficultyScore ?score .
  FILTER NOT EXISTS {
    ?other kgrain:testsSkill|kgrain:hasMainSkill kg-res:Skill_RealTimeCommunication ;
           kgrain:hasInterviewType kgrain:Technical ;
           kgrain:hasDifficultyScore ?higher .
    FILTER(?higher > ?score)
  }
}
```

**Results:**
| question | score |
| :----: | :----: |
| kg-res:Question_e3a54555 | 0.7 |

## CQ 27: Follow-ups of a question
**Competency Question:** "Which follow-up questions belong to `Question_1f3f5d53`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?followUp ?prompt WHERE {
  kg-res:Question_1f3f5d53 kgrain:hasFollowUp ?followUp .
  ?followUp rdfs:label ?prompt .
}
```
 
**Results:**
| followUp | prompt |
| :----: | :----: |
| kg-res:Question_1f3f5d53_FollowUp_edge_case_awareness | Follow-up: can you say more about the edge case awareness part of your answer? |

 
## CQ 28: Criterion of a follow-up
**Competency Question:** "Which rubric criterion does `Question_1f3f5d53_FollowUp_edge_case_awareness` ask about?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?criterion WHERE {
  kg-res:Question_1f3f5d53_FollowUp_edge_case_awareness kgrain:asksAboutCriterion ?criterion .
}
```
 
**Results:**
| criterion |
| :----: |
| kg-res:Criterion_edge_case_awareness |


## CQ 29: Heaviest criteria in a rubric
**Competency Question:** "Which criterion or criteria have the highest weight in `Rubric_Technical`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?criterion ?weight WHERE {
  kg-res:Rubric_Technical kgrain:hasRubricCriterion ?rc .
  ?rc kgrain:hasCriterion ?criterion ; kgrain:hasWeight ?weight .
  FILTER NOT EXISTS {
    kg-res:Rubric_Technical kgrain:hasRubricCriterion ?other .
    ?other kgrain:hasWeight ?heavier .
    FILTER(?heavier > ?weight)
  }
}
```

**Results:**
| criterion | weight |
| :----: | :----: |
| kg-res:Criterion_approach_reasoning | 0.2 |
| kg-res:Criterion_communication | 0.2 |
| kg-res:Criterion_edge_case_awareness | 0.2 |
| kg-res:Criterion_problem_understanding | 0.2 |
| kg-res:Criterion_technical_correctness | 0.2 |

## CQ 30: Weight of a criterion
**Competency Question:** "What is the weight of `Criterion_communication` in `Rubric_Technical`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?weight WHERE {
  kg-res:Rubric_Technical kgrain:hasRubricCriterion ?rc .
  ?rc kgrain:hasCriterion kg-res:Criterion_communication ;
      kgrain:hasWeight ?weight .
}
```

**Results:**
| weight |
| :----: |
| 0.2 |

## CQ 31: Opening questions
**Competency Question:** "Which questions in the question bank are opening questions?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?question WHERE {
  ?question a kgrain:OpeningQuestion .
}
```

**Results:**
| question |
| :----: |
| (no results) |

## CQ 32: Question at turn n
**Competency Question:** "Which question was asked at turn 2 of `Session_ab24ff9f`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?question ?prompt WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ;
        kgrain:hasTurnNumber 2 ;
        kgrain:asksQuestion ?question .
  ?question rdfs:label ?prompt .
}
```

**Results:**
| question | prompt |
| :----: | :----: |
| kg-res:Question_17217603 | You previously reduced time‑to‑first‑token by 38 % using semantic prompt caching in Redis and parallel vect... |

## CQ 33: Questions answered
**Competency Question:** "How many questions have been answered in `Session_ab24ff9f`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT (COUNT(?answer) AS ?answered) WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ;
        kgrain:hasAnswer ?answer .
}
```

**Results:**
| answered |
| :----: |
| 5 |

## CQ 34: Score at turn n
**Competency Question:** "What score did the answer at turn 2 of `Session_ab24ff9f` get?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?answer ?score WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ;
        kgrain:hasTurnNumber 2 ;
        kgrain:hasAnswer ?answer .
  ?answer kgrain:hasScore ?score .
}
```

**Results:**
| answer | score |
| :----: | :----: |
| kg-res:Answer_80ba25f2 | 0.81 |

## CQ 35: Correctness at turn n
**Competency Question:** "Was the answer at turn 3 of `Session_ed3e17a8` marked correct, partly correct or incorrect?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?label WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:hasTurnNumber 3 ; kgrain:hasAnswer ?answer .
  ?answer kgrain:hasCorrectnessLabel ?label .
}
```
 
**Results:**
| label |
| :----: |
| kgrain:Incorrect |


## CQ 36: Lowest criterion at turn n
**Competency Question:** "On which rubric criterion or criteria did the answer at turn 2 of `Session_ab24ff9f` score lowest, and what were the scores?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?criterion ?score WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasTurnNumber 2 ; kgrain:hasAnswer ?answer .
  ?answer kgrain:hasCriterionScore ?cs .
  ?cs kgrain:hasCriterion ?criterion ; kgrain:hasScore ?score .
  FILTER NOT EXISTS {
    ?answer kgrain:hasCriterionScore ?other .
    ?other kgrain:hasScore ?lower .
    FILTER(?lower < ?score)
  }
}
```

**Results:**
| criterion | score |
| :----: | :----: |
| kg-res:Criterion_edge_case_awareness | 0.7 |

## CQ 37: Criterion score at turn n
**Competency Question:** "What score did the answer at turn 2 of `Session_ab24ff9f` get on `Criterion_technical_correctness`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?score WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasTurnNumber 2 ; kgrain:hasAnswer ?answer .
  ?answer kgrain:hasCriterionScore ?cs .
  ?cs kgrain:hasCriterion kg-res:Criterion_technical_correctness ;
      kgrain:hasScore ?score .
}
```

**Results:**
| score |
| :----: |
| 0.85 |

## CQ 38: Required skills not covered yet
**Competency Question:** "Which testable required skills has `Session_ed3e17a8` not covered yet, from highest to lowest importance rating?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?rating WHERE {
  kg-res:Session_ed3e17a8 kgrain:usesJobDescription ?jd ; kgrain:hasInterviewType ?type .
  ?jd kgrain:hasSkillRequirement ?req .
  ?req kgrain:requiresSkill ?skill ; kgrain:hasImportanceRating ?rating .
  FILTER EXISTS { ?q kgrain:hasInterviewType ?type ; kgrain:testsSkill|kgrain:hasMainSkill ?skill . }
  FILTER NOT EXISTS { ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:asksQuestion/(kgrain:testsSkill|kgrain:hasMainSkill) ?skill . }
} ORDER BY DESC(?rating)
```
 
**Results:**
| skill | rating |
| :----: | :----: |
| kg-res:Skill_SystemDesign | 5 |
| kg-res:Skill_AsynchronousProgramming | 4 |
| kg-res:Skill_SoftwareTesting | 3 |

 
## CQ 39: Minutes passed
**Competency Question:** "How many minutes have passed in `Session_ed3e17a8` so far?"
 
**Bridged Datasets:** PitchNode
 
**SPARQL Query:**
```
SELECT (SUM(?minutes) AS ?minutesPassed) WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:asksQuestion ?q .
  ?q kgrain:hasExpectedMinutes ?minutes .
}
```
 
**Results:**
| minutesPassed |
| :----: |
| 24.0 |

 
## CQ 40: Minutes left
**Competency Question:** "How many minutes are left in `Session_ed3e17a8`?"
 
**Bridged Datasets:** PitchNode
 
**SPARQL Query:**
```
SELECT ?left WHERE {
  {
    SELECT ?left WHERE {
      { SELECT (SUM(?askedMinutes) AS ?passed) WHERE {
          ?askedTurn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:asksQuestion ?askedQ .
          ?askedQ kgrain:hasExpectedMinutes ?askedMinutes .
      } }
      kg-res:Session_ed3e17a8 kgrain:hasLengthInMinutes ?length .
      BIND(IF(?length - ?passed > 0, ?length - ?passed, 0) AS ?left)
    }
  }
}
```
 
**Results:**
| left |
| :----: |
| 6.0 |

 

## CQ 41: Band of the latest answer
**Competency Question:** "Was the latest answer in `Session_ab24ff9f` weak, acceptable or strong?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?turnNumber ?band WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasTurnNumber ?turnNumber ; kgrain:hasAnswer ?answer .
  ?answer kgrain:hasBand ?band .
  FILTER NOT EXISTS {
    ?later kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasTurnNumber ?n ; kgrain:hasAnswer ?a .
    FILTER(?n > ?turnNumber)
  }
}
```

**Results:**
| turnNumber | band |
| :----: | :----: |
| 5 | kgrain:Strong |

## CQ 42: Band thresholds
**Competency Question:** "What are the weak and strong score thresholds for `Technical`?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?weak ?strong WHERE {
  kgrain:Technical kgrain:hasWeakThreshold ?weak ;
                   kgrain:hasStrongThreshold ?strong .
}
```

**Results:**
| weak | strong |
| :----: | :----: |
| 0.4 | 0.7 |

## CQ 43: First rule after a band
**Competency Question:** "For `Technical`, which rule comes first after an answer in `Weak`?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?rule ?position WHERE {
  kgrain:Technical kgrain:hasRulePosition ?rp .
  ?rp kgrain:usesRule ?rule ; kgrain:hasPosition ?position .
  ?rule kgrain:triggeredByBand kgrain:Weak .
  FILTER NOT EXISTS {
    kgrain:Technical kgrain:hasRulePosition ?earlier .
    ?earlier kgrain:usesRule ?other ; kgrain:hasPosition ?p .
    ?other kgrain:triggeredByBand kgrain:Weak .
    FILTER(?p < ?position)
  }
}
```
 
**Results:**
| rule | position |
| :----: | :----: |
| kgrain:EasierQuestion | 2 |

 
## CQ 44: Rule after a low criterion score
**Competency Question:** "For `Behavioral`, which rule applies after an answer with a low criterion score?"
 
**Bridged Datasets:** Synthetic
 
 **SPARQL Query:**
```
SELECT ?rule ?position WHERE {
  kgrain:Behavioral kgrain:hasRulePosition ?rp .
  ?rp kgrain:usesRule ?rule ; kgrain:hasPosition ?position .
  FILTER(?rule = kgrain:CriterionFollowUp)
}
```
 
**Results:**
| rule | position |
| :----: | :----: |
| kgrain:CriterionFollowUp | 2 |

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 45: Rules of a type, in order
**Competency Question:** "Which rules does `Technical` use, in order?"
 
**Bridged Datasets:** Synthetic
 
 **SPARQL Query:**
```
SELECT ?position ?rule WHERE {
  kgrain:Technical kgrain:hasRulePosition ?rp .
  ?rp kgrain:usesRule ?rule ; kgrain:hasPosition ?position .
} ORDER BY ?position
```
 
**Results:**
| position | rule |
| :----: | :----: |
| 1 | kgrain:Opening |
| 2 | kgrain:EasierQuestion |
| 3 | kgrain:PrerequisiteCheck |
| 4 | kgrain:FollowUp |
| 5 | kgrain:HarderQuestion |
| 6 | kgrain:NewSkill |
| 7 | kgrain:Revisit |

 
## CQ 46: Next question
**Competency Question:** "If `Session_ed3e17a8` is not over, which question comes next, and which rule picked it?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT ?question ?rule ?position WHERE {

  BIND(kg-res:Session_ed3e17a8 AS ?session)
  ?session kgrain:hasInterviewType ?type ;
           kgrain:hasLengthInMinutes ?length .
  ?lastTurn kgrain:subEventOf ?session ;
            kgrain:asksQuestion ?lastQ ;
            kgrain:hasAnswer ?lastAnswer .
  FILTER NOT EXISTS { ?lastTurn kgrain:hasNext ?anyTurn . }


  { SELECT (SUM(?m) AS ?used) WHERE {
      ?t kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:asksQuestion ?q .
      ?q kgrain:hasExpectedMinutes ?m .
  } }


  {
    BIND(kgrain:EasierQuestion AS ?rule)
    ?lastAnswer kgrain:hasBand kgrain:Weak .
    ?lastQ kgrain:hasMainSkill ?skill ; kgrain:hasDifficultyScore ?lastScore .
    ?question kgrain:hasMainSkill ?skill ; kgrain:hasDifficultyScore ?score .
    FILTER(?score < ?lastScore)
  } UNION {
    BIND(kgrain:PrerequisiteCheck AS ?rule)
    ?lastAnswer kgrain:hasBand kgrain:Weak .
    ?lastQ kgrain:hasMainSkill/kgrain:hasPrerequisite ?skill .
    ?question kgrain:hasMainSkill ?skill .
    FILTER NOT EXISTS { ?t1 kgrain:subEventOf ?session ; kgrain:asksQuestion/kgrain:hasMainSkill ?skill . }
  } UNION {
    BIND(kgrain:FollowUp AS ?rule)
    ?lastAnswer kgrain:hasBand kgrain:Strong .
    ?lastQ kgrain:hasFollowUp ?question .
  } UNION {
    BIND(kgrain:HarderQuestion AS ?rule)
    ?lastAnswer kgrain:hasBand kgrain:Strong .
    ?lastQ kgrain:hasMainSkill ?skill ; kgrain:hasDifficultyScore ?lastScore .
    ?question kgrain:hasMainSkill ?skill ; kgrain:hasDifficultyScore ?score .
    FILTER(?score > ?lastScore)
  } UNION {
    BIND(kgrain:CriterionFollowUp AS ?rule)
    ?lastAnswer kgrain:hasCriterionScore ?cs .
    ?cs kgrain:hasCriterion ?criterion ; kgrain:hasScore ?critScore .
    ?lastQ kgrain:usesRubric/kgrain:hasLowScoreThreshold ?low ;
           kgrain:hasFollowUp ?question .
    ?question kgrain:asksAboutCriterion ?criterion .
    FILTER(?critScore < ?low)
  } UNION {
    BIND(kgrain:NewSkill AS ?rule)
    ?session kgrain:usesJobDescription/kgrain:hasSkillRequirement/kgrain:requiresSkill ?skill .
    ?question kgrain:hasMainSkill ?skill .
    FILTER NOT EXISTS { ?t2 kgrain:subEventOf ?session ; kgrain:asksQuestion/kgrain:hasMainSkill ?skill . }
  } UNION {
    BIND(kgrain:Revisit AS ?rule)
    ?session kgrain:usesJobDescription/kgrain:hasSkillRequirement/kgrain:requiresSkill ?skill .
    ?question kgrain:hasMainSkill ?skill .
  }


  ?question kgrain:hasInterviewType ?type ;
            kgrain:hasExpectedMinutes ?minutes .
  FILTER NOT EXISTS { ?t3 kgrain:subEventOf ?session ; kgrain:asksQuestion ?question . }
  FILTER(?minutes <= ?length - ?used)


  ?type kgrain:hasRulePosition ?rp .
  ?rp kgrain:usesRule ?rule ;
      kgrain:hasPosition ?position .
}
ORDER BY ?position ?question
LIMIT 1
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 47: Questions too long for the time left
**Competency Question:** "Which unasked questions of the chosen interview type in `Session` are expected to take longer than the minutes left?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 48: Easier question after a weak answer
**Competency Question:** "After a weak answer to the technical question `Question`, which available technical questions on the same skill have a lower difficulty score and are closest in score to `Question`? (session `Session`)"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 49: Prerequisites to check
**Competency Question:** "After a weak answer on `Skill_RealTimeCommunication`, which direct prerequisites of it are not covered yet in `Session` and have an available question?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 50: Prerequisites with no question
**Competency Question:** "After a weak answer on `Skill`, which direct prerequisites of it are not covered yet in `Session` but have no available question?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 51: Easiest available question on a skill
**Competency Question:** "Which available technical question on `Skill` has the lowest difficulty score? (session `Session`)"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 52: Harder question after a strong answer
**Competency Question:** "After a strong answer to the technical question `Question`, which available technical questions on the same skill have a higher difficulty score and are closest in score to it? (session `Session`)"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 53: Follow-ups about a weak criterion
**Competency Question:** "After a low score on `Criterion` in the answer to `Question`, which available follow-ups of it ask about that criterion? (`Session`)"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 54: Skills to revisit
**Competency Question:** "Which testable required skills that still have an available question have the fewest answered questions in `Session`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 55: Should the session stop
**Competency Question:** "Should `Session` stop because time is up, no available questions are left, or no rule can pick an available question?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 56: Starting level
**Competency Question:** "What is the starting level for `Skill_RESTAPIs` in `Session_ed3e17a8`, and how is it made up?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?startingLevel ?baseLevel ?cvRaise WHERE {
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?estimate .
  ?estimate a kgrain:StartingEstimate ; kgrain:forSkill kg-res:Skill_RESTAPIs ;
            kgrain:hasValue ?startingLevel ; kgrain:hasAppliedBaseLevel ?baseLevel ; kgrain:hasAppliedCVRaise ?cvRaise .
}
```
 
**Results:**
| startingLevel | baseLevel | cvRaise |
| :----: | :----: | :----: |
| 0.6 | 0.5 | 0.1 |

 
## CQ 57: CV raise
**Competency Question:** "How much is added to the base level for a skill mentioned in the CV? (in `Session_ed3e17a8`)"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT ?cvRaise WHERE {
  kg-res:Session_ed3e17a8 kgrain:usesScaleSettings ?settings .
  ?settings kgrain:hasCVRaise ?cvRaise .
}
```
 
**Results:**
| cvRaise |
| :----: |
| 0.1 |
 
## CQ 58: Current estimate
**Competency Question:** "What is the current estimated skill level for `Skill_RESTAPIs` in `Session_ed3e17a8`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?estimate ?level WHERE {
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?estimate .
  ?estimate kgrain:forSkill kg-res:Skill_RESTAPIs .
  FILTER NOT EXISTS { kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?newer . ?newer kgrain:replaces ?estimate . }
  ?estimate kgrain:hasValue ?level .
}
```
 
**Results:**
| estimate | level |
| :----: | :----: |
| kg-res:SkillEstimate_ed3e17a8_RESTAPIs_1 | 0.675 |

 
## CQ 59: Estimate before the latest update
**Competency Question:** "What was the estimated skill level for `Skill_RESTAPIs` in `Session_ed3e17a8` before its latest update?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?previous ?level WHERE {
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?current .
  ?current kgrain:forSkill kg-res:Skill_RESTAPIs .
  FILTER NOT EXISTS { kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?newer . ?newer kgrain:replaces ?current . }
  ?current kgrain:replaces ?previous .
  ?previous kgrain:hasValue ?level .
}
```
 
**Results:**
| previous | level |
| :----: | :----: |
| kg-res:SkillEstimate_ed3e17a8_RESTAPIs_0 | 0.6 |

 
## CQ 60: Answer behind the latest update
**Competency Question:** "Which answer caused the latest update to the estimate for `Skill_RESTAPIs` in `Session_ed3e17a8`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?answer WHERE {
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?current .
  ?current kgrain:forSkill kg-res:Skill_RESTAPIs .
  FILTER NOT EXISTS { kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?newer . ?newer kgrain:replaces ?current . }
  ?current kgrain:wasDerivedFrom ?answer .
}
```
 
**Results:**
| answer |
| :----: |
| kg-res:Answer_ae5e92d8 |

 
## CQ 61: Standard error
**Competency Question:** "What is the standard error of the current estimate for `Skill_RESTAPIs` in `Session_ed3e17a8`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?standardError WHERE {
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?current .
  ?current kgrain:forSkill kg-res:Skill_RESTAPIs .
  FILTER NOT EXISTS { kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?newer . ?newer kgrain:replaces ?current . }
  ?current kgrain:hasStandardError ?standardError .
}
```
 
**Results:**
| standardError |
| :----: |
| 0.24 |

 
## CQ 62: Question matching the estimate
**Competency Question:** "Which available technical question on `Skill` best matches the candidate's current estimated level in `Session`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |

 
## CQ 63: Skills above their start
**Competency Question:** "Which assessed skills in `Session_ed3e17a8` now have an estimate above their starting level?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?startingLevel ?currentLevel WHERE {
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?start .
  ?start a kgrain:StartingEstimate ; kgrain:forSkill ?skill ; kgrain:hasValue ?startingLevel .
  kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?current .
  ?current kgrain:forSkill ?skill .
  FILTER NOT EXISTS { kg-res:Session_ed3e17a8 kgrain:hasSkillEstimate ?newer . ?newer kgrain:replaces ?current . }
  ?current kgrain:hasValue ?currentLevel .
  FILTER(?currentLevel > ?startingLevel)
}
```
 
**Results:**
| skill | startingLevel | currentLevel |
| :----: | :----: | :----: |
| kg-res:Skill_Databases | 0.5 | 0.615 |
| kg-res:Skill_DevOps | 0.5 | 0.603 |
| kg-res:Skill_RESTAPIs | 0.6 | 0.675 |
 
## CQ 64: Skills updated by an answer
**Competency Question:** "Which skills had their estimates updated by the answer at turn 2 of `Session_ed3e17a8`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?newLevel WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:hasTurnNumber 2 ; kgrain:hasAnswer ?answer .
  ?estimate kgrain:wasDerivedFrom ?answer ; kgrain:forSkill ?skill ; kgrain:hasValue ?newLevel .
}
```
 
**Results:**
| skill | newLevel |
| :----: | :----: |
| kg-res:Skill_Databases | 0.615 |

 
## CQ 65: Why a question was asked
**Competency Question:** "Which rule picked the question at turn 3 of `Session_ed3e17a8`, and what made that rule apply?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?rule ?previousAnswer ?previousBand WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:hasTurnNumber 3 ; kgrain:hasSelectionDecision ?decision .
  ?decision kgrain:usesRule ?rule .
  OPTIONAL { ?decision kgrain:triggeredByAnswer ?previousAnswer . ?previousAnswer kgrain:hasBand ?previousBand . }
}
```
 
**Results:**
| rule | previousAnswer | previousBand |
| :----: | :----: | :----: |
| kgrain:NewSkill | kg-res:Answer_917eb8c9 | kgrain:Strong |

 
## CQ 66: Rules skipped
**Competency Question:** "Which rules ranked above the one that picked the question at turn 1 of `Session_ed3e17a8` applied but had no available question?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skippedRule WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:hasTurnNumber 1 ; kgrain:hasSelectionDecision ?decision .
  ?decision kgrain:hasSkippedRule ?skippedRule .
}
```
 
**Results:**
| skippedRule |
| :----: |
| kgrain:Opening |

 
## CQ 67: Estimates when a question was picked
**Competency Question:** "When the question at turn 3 of `Session_ed3e17a8` was picked, what was the estimated level of each skill it tests?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?level WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:hasTurnNumber 3 ; kgrain:hasSelectionDecision ?decision .
  ?decision kgrain:used ?estimate .
  ?estimate kgrain:forSkill ?skill ; kgrain:hasValue ?level .
}
```
 
**Results:**
| skill | level |
| :----: | :----: |
| kg-res:Skill_RealTimeCommunication | 0.5 |

 
## CQ 68: Weakest covered required skills
**Competency Question:** "Of the required skills covered in `Session`, which have the lowest current estimated level?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
 **SPARQL Query:**
```
SELECT * WHERE {
	?s ?p ?o .
}
```

**Results:**
| Header |
| :----: |
| Result |



## CQ 69: Weakest criterion in a session
**Competency Question:** "Across all answers in `Session_ab24ff9f`, which rubric criterion has the lowest average score?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?criterion ?average ?answers WHERE {
  {
    SELECT ?criterion (AVG(?s) AS ?average) (COUNT(?cs) AS ?answers) WHERE {
      ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasAnswer ?answer .
      ?answer kgrain:hasCriterionScore ?cs .
      ?cs kgrain:hasCriterion ?criterion ; kgrain:hasScore ?s .
    } GROUP BY ?criterion
  }
  {
    SELECT (MIN(?avg) AS ?lowest) WHERE {
      {
        SELECT ?c (AVG(?x) AS ?avg) WHERE {
          ?t kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasAnswer ?a .
          ?a kgrain:hasCriterionScore ?y .
          ?y kgrain:hasCriterion ?c ; kgrain:hasScore ?x .
        } GROUP BY ?c
      }
    }
  }
  FILTER(?average = ?lowest)
}
```

**Results:**
| criterion | average | answers |
| :----: | :----: | :----: |
| kg-res:Criterion_edge_case_awareness | 0.69 | 5 |

## CQ 70: Skills required in several fields
**Competency Question:** "When the question at turn 3 of `Session_ed3e17a8` was picked, what was the estimated level of each skill it tests?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?skill ?level WHERE {
  ?turn kgrain:subEventOf kg-res:Session_ed3e17a8 ; kgrain:hasTurnNumber 3 ; kgrain:hasSelectionDecision ?decision .
  ?decision kgrain:used ?estimate .
  ?estimate kgrain:forSkill ?skill ; kgrain:hasValue ?level .
}
```
 
**Results:**
| skill | level |
| :----: | :----: |
| kg-res:Skill_RealTimeCommunication | 0.5 |

 
## CQ 71: Professions needing a skill
**Competency Question:** "Which professions have at least one job description that requires `Skill_Teamwork`?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT DISTINCT ?profession WHERE {
  ?jd kgrain:hasSkillRequirement/kgrain:requiresSkill kg-res:Skill_Teamwork ;
      kgrain:forProfession ?profession .
}
```
 
**Results:**
| profession |
| :----: |
| kg-res:Profession_DevOpsEngineer |
| kg-res:Profession_SoftwareDeveloper |
| kg-res:Profession_DataEngineer |
| kg-res:Profession_CADDesigner |
| kg-res:Profession_CivilEngineer |

 
## CQ 72: Rubrics across fields
**Competency Question:** "Which rubrics are used by questions from more than one field?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?rubric (COUNT(DISTINCT ?field) AS ?fields) WHERE {
  ?question kgrain:usesRubric ?rubric ; kgrain:testsSkill|kgrain:hasMainSkill ?skill .
  ?skill kgrain:belongsToField ?field .
} GROUP BY ?rubric HAVING (COUNT(DISTINCT ?field) > 1)
```
 
**Results:**
| rubric | fields |
| :----: | :----: |
| kg-res:Rubric_Technical | 2 ||


## CQ 73: Only general skills
**Competency Question:** "Does `Question_bcd38c50` test only general skills?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
ASK {
  kg-res:Question_bcd38c50 kgrain:testsSkill|kgrain:hasMainSkill ?any .
  FILTER NOT EXISTS {
    kg-res:Question_bcd38c50 kgrain:testsSkill|kgrain:hasMainSkill ?skill .
    ?skill kgrain:hasSkillType ?type .
    FILTER(?type != kgrain:General)
  }
}
```

**Results:**
| answer |
| :----: |
| yes |

## CQ 74: Overall score = weighted criterion scores
**Competency Question:** "Does every answer in `Session_ab24ff9f` have an overall score equal to the weighted sum of its criterion scores (within 0.01)?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?answer ?overall ?weightedSum ?matches WHERE {
  {
    SELECT ?answer ?overall (SUM(?w * ?s) AS ?weightedSum) WHERE {
      ?turn kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:asksQuestion ?q ; kgrain:hasAnswer ?answer .
      ?q kgrain:usesRubric ?rubric .
      ?answer kgrain:hasScore ?overall ; kgrain:hasCriterionScore ?cs .
      ?cs kgrain:hasCriterion ?c ; kgrain:hasScore ?s .
      ?rubric kgrain:hasRubricCriterion ?rc .
      ?rc kgrain:hasCriterion ?c ; kgrain:hasWeight ?w .
    } GROUP BY ?answer ?overall
  }
  BIND(ABS(?overall - ?weightedSum) <= 0.01 AS ?matches)
} ORDER BY ?answer
```

**Results:**
| answer | overall | weightedSum | matches |
| :----: | :----: | :----: | :----: |
| kg-res:Answer_02b74154 | 0.83 | 0.830 | true |
| kg-res:Answer_4a460560 | 0.79 | 0.790 | true |
| kg-res:Answer_4fd861e9 | 0.7 | 0.700 | true |
| kg-res:Answer_80ba25f2 | 0.81 | 0.810 | true |
| kg-res:Answer_f2f21a2e | 0.736 | 0.736 | true |

## CQ 75: Rubric weights
**Competency Question:** "Does `Rubric_Technical` have at least one criterion, with weights that add up to 1?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT (COUNT(?rc) AS ?criteria) (SUM(?w) AS ?totalWeight) ((COUNT(?rc) > 0 && ABS(SUM(?w) - 1) < 0.001) AS ?ok) WHERE {
  kg-res:Rubric_Technical kgrain:hasRubricCriterion ?rc .
  ?rc kgrain:hasWeight ?w .
}
```

**Results:**
| criteria | totalWeight | ok |
| :----: | :----: | :----: |
| 5 | 1.0 | true |

## CQ 76: Labels that disagree with bands
**Competency Question:** "Which technical answers are marked correct but scored weak, or marked incorrect but scored strong?"
 
**Bridged Datasets:** PitchNode, Synthetic
 
**SPARQL Query:**
```
SELECT ?answer ?label ?band WHERE {
  ?answer kgrain:hasCorrectnessLabel ?label ; kgrain:hasBand ?band .
  FILTER( (?label = kgrain:Correct && ?band = kgrain:Weak) || (?label = kgrain:Incorrect && ?band = kgrain:Strong) )
}
```
 
**Results:**
| answer | label | band |
| :----: | :----: | :----: |
| (no results) |  |  |


## CQ 77: Turn numbering
**Competency Question:** "Are the turns in `Session_ab24ff9f` numbered 1, 2, 3 and so on, in the order the questions were asked, with no repeats or gaps?"

**Bridged Datasets:** PitchNode

**SPARQL Query:**
```
SELECT ?turns ?first ?last ?distinct ?badLinks ((?first = 1 && ?last = ?turns && ?distinct = ?turns && ?badLinks = 0) AS ?ok) WHERE {
  {
    SELECT (COUNT(?t) AS ?turns) (MIN(?n) AS ?first) (MAX(?n) AS ?last) (COUNT(DISTINCT ?n) AS ?distinct) WHERE {
      ?t kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasTurnNumber ?n .
    }
  }
  {
    SELECT (COUNT(?t1) AS ?badLinks) WHERE {
      ?t1 kgrain:subEventOf kg-res:Session_ab24ff9f ; kgrain:hasTurnNumber ?n1 ; kgrain:hasNext ?t2 .
      ?t2 kgrain:hasTurnNumber ?n2 .
      FILTER(?n2 != ?n1 + 1)
    }
  }
}
```

**Results:**
| turns | first | last | distinct | badLinks | ok |
| :----: | :----: | :----: | :----: | :----: | :----: |
| 5 | 1 | 5 | 5 | 0 | true |

## CQ 78: Circular prerequisites
**Competency Question:** "Which skills are their own prerequisite, directly or through a chain?"
 
**Bridged Datasets:** Synthetic
 
**SPARQL Query:**
```
SELECT DISTINCT ?skill WHERE {
  ?skill kgrain:hasPrerequisite+ ?skill .
}
```
 
**Results:**
| skill |
| :----: |
| (no results) |