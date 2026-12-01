# KGRAIN Axioms

![Integrated schema](../schema-diagram/Integrated.png)

## Session
![Session](../schema-diagram/Session.png)

### Axioms
* `Session SubClassOf hasStartTime exactly 1 xsd:dateTime` <br />
Every session has exactly one start time.
* `Session SubClassOf hasLengthInMinutes exactly 1 xsd:integer` <br />
Every session has exactly one length in minutes.
* `Session SubClassOf hasSessionID max 1 xsd:string` <br />
A session has at most one session ID (only sessions imported from another system have one).
* `Session SubClassOf providesAgentRole exactly 1 CandidateRole` <br />
Every session has exactly one candidate role.
* `Session SubClassOf usesJobDescription exactly 1 JobDescription` <br />
Every session is for exactly one job description.
* `Session SubClassOf usesCV only CV` <br />
Whatever a session uses as a CV is a CV.
* `Session SubClassOf usesCV max 1 CV` <br />
A session uses at most one CV; the CV is optional.
* `Session SubClassOf hasInterviewType exactly 1 InterviewType` <br />
Every session has exactly one interview type.
* `Session SubClassOf hasChosenDifficultyLevel exactly 1 DifficultyLevel` <br />
Every session is set to exactly one difficulty level.
* `Session SubClassOf usesScaleSettings exactly 1 ScaleSettings` <br />
Every session uses exactly one set of scale settings.
* `Session SubClassOf hasStopReason max 1 StopReason` <br />
A session has at most one stop reason; a running session has none.
* `CV SubClassOf mentionsSkill only Skill` <br />
Whatever a CV mentions as a skill is a skill.
* `InterviewType EquivalentTo {Technical, Behavioral, HR}` <br />
The only interview types are Technical, Behavioral and HR.
* `DifferentIndividuals: Technical, Behavioral, HR` <br />
The three interview types are different from each other.
* `DifficultyLevel EquivalentTo {Easy, Medium, Hard}` <br />
The only difficulty levels are Easy, Medium and Hard.
* `DifferentIndividuals: Easy, Medium, Hard` <br />
The three difficulty levels are different from each other.
* `StopReason EquivalentTo {TimeUp, NoAvailableQuestion, NoRuleCanPick}` <br />
The only stop reasons are TimeUp, NoAvailableQuestion and NoRuleCanPick.
* `DifferentIndividuals: TimeUp, NoAvailableQuestion, NoRuleCanPick` <br />
The three stop reasons are different from each other.

## Candidate
![Candidate](../schema-diagram/Candidate.png)

### Axioms
* `CandidateRole SubClassOf inverse (providesAgentRole) exactly 1 Session` <br />
Every candidate role belongs to exactly one session.
* `CandidateRole SubClassOf inverse (performsAgentRole) exactly 1 Person` <br />
Every candidate role is played by exactly one person.

Person has no axioms on purpose: a person does not have to be a candidate, and may play other roles (for example the agent who scores an answer).

## JobDescription
![JobDescription](../schema-diagram/JobDescription.png)

### Axioms
* `JobDescription SubClassOf hasSkillRequirement some SkillRequirement` <br />
Every job description requires at least one skill.
* `JobDescription SubClassOf forProfession exactly 1 Profession` <br />
Every job description is for exactly one profession.
* `SkillRequirement SubClassOf inverse (hasSkillRequirement) exactly 1 JobDescription` <br />
Every skill requirement belongs to exactly one job description.
* `SkillRequirement SubClassOf requiresSkill exactly 1 Skill` <br />
Every skill requirement is about exactly one skill.
* `SkillRequirement SubClassOf hasImportanceRating exactly 1 xsd:integer` <br />
Every skill requirement has exactly one importance rating from 1 to 5.
* `hasSkillRequirement o requiresSkill SubPropertyOf hasRequiredSkill` <br />
If a job description has a skill requirement that requires a skill, the job description has that required skill (the shortcut in the diagram).
* `Profession SubClassOf belongsToField some Field` <br />
Every profession belongs to at least one field.
* `Profession SubClassOf belongsToField only Field` <br />
Whatever a profession belongs to is a field.

## Skill
![Skill](../schema-diagram/Skill.png)

### Axioms
* `Skill SubClassOf hasSkillType exactly 1 SkillType` <br />
Every skill is either field-specific or general.
* `Skill SubClassOf belongsToField only Field` <br />
Whatever a skill belongs to is a field.
* `Skill and (hasSkillType value FieldSpecific) SubClassOf belongsToField some Field` <br />
Every field-specific skill belongs to at least one field. General skills, such as communication, need not belong to any field.
* `Skill SubClassOf hasSubskill only Skill` <br />
A subskill is a skill.
* `Skill SubClassOf hasPrerequisite only Skill` <br />
A prerequisite is a skill.
* `Skill SubClassOf alignedWith only esco:Skill` <br />
A skill is aligned only with ESCO skills.
* `Transitive: hasSubskill` <br />
A subskill of a subskill is also a subskill.
* `Irreflexive: hasPrerequisite` <br />
A skill is not its own prerequisite.
* `Asymmetric: hasPrerequisite` <br />
If A is a prerequisite of B, B is not a prerequisite of A. `hasPrerequisite` is not transitive, so only direct prerequisites are stored.
* `SkillType EquivalentTo {FieldSpecific, General}` <br />
The only skill types are FieldSpecific and General.
* `DifferentIndividuals: FieldSpecific, General` <br />
The two skill types are different.

## QuestionBank
![QuestionBank](../schema-diagram/QuestionBank.png)

### Axioms
* `QuestionBank SubClassOf hasQuestion only Question` <br />
Everything in the question bank is a question.
* `Question SubClassOf inverse (hasQuestion) some QuestionBank` <br />
Every question is in the question bank.
* `Question SubClassOf hasBankPosition exactly 1 xsd:integer` <br />
Every question has exactly one position in the bank.
* `Question SubClassOf hasExpectedMinutes exactly 1 xsd:decimal[> 0]` <br />
Every question has exactly one expected time, greater than zero.
* `Question SubClassOf hasFollowUp only Question` <br />
A follow-up is a question.
* `Question SubClassOf asksAboutCriterion only Criterion` <br />
A question asks only about criteria.
* `Irreflexive: hasFollowUp` <br />
A question is not its own follow-up.
* `OpeningQuestion SubClassOf Question` <br />
Every opening question is a question.
* `OpeningQuestion SubClassOf testsSkill max 0 Skill` <br />
An opening question tests no skill.
* `OpeningQuestion SubClassOf hasInterviewType max 0 InterviewType` <br />
An opening question has no interview type.
* `Question and (not OpeningQuestion) SubClassOf testsSkill some Skill` <br />
Every other question tests at least one skill.
* `Question and (not OpeningQuestion) SubClassOf hasMainSkill exactly 1 Skill` <br />
Every other question has exactly one main skill.
* `hasMainSkill SubPropertyOf testsSkill` <br />
A question's main skill is one of the skills it tests.
* `Question and (not OpeningQuestion) SubClassOf hasInterviewType exactly 1 InterviewType` <br />
Every other question has exactly one interview type.
* `Question and (not OpeningQuestion) SubClassOf hasDifficultyLevel exactly 1 DifficultyLevel` <br />
Every other question has exactly one difficulty level.
* `Question and (not OpeningQuestion) SubClassOf usesRubric exactly 1 Rubric` <br />
Every other question is scored with exactly one rubric.
* `Question and (hasInterviewType value Technical) SubClassOf hasDifficultyScore exactly 1 xsd:decimal` <br />
Every technical question has exactly one difficulty score.

## Rubric
![Rubric](../schema-diagram/Rubric.png)

### Axioms
* `Rubric SubClassOf hasRubricCriterion some RubricCriterion` <br />
Every rubric has at least one criterion.
* `Rubric SubClassOf hasLowScoreThreshold exactly 1 xsd:decimal` <br />
Every rubric has exactly one low-score threshold between 0 and 1.
* `RubricCriterion SubClassOf inverse (hasRubricCriterion) exactly 1 Rubric` <br />
Every rubric criterion belongs to exactly one rubric.
* `RubricCriterion SubClassOf hasCriterion exactly 1 Criterion` <br />
Every rubric criterion is about exactly one criterion.
* `RubricCriterion SubClassOf hasWeight exactly 1 xsd:decimal` <br />
Every rubric criterion has exactly one weight between 0 and 1.
* `hasRubricCriterion o hasCriterion SubPropertyOf includesCriterion` <br />
If a rubric has a rubric criterion about a criterion, the rubric includes that criterion (the shortcut in the diagram).

## Turn
![Turn](../schema-diagram/Turn.png)

### Axioms
* `Turn SubClassOf subEventOf exactly 1 Session` <br />
Every turn is part of exactly one session.
* `Turn SubClassOf asksQuestion exactly 1 Question` <br />
Every turn asks exactly one question.
* `Turn SubClassOf hasTurnNumber exactly 1 xsd:integer` <br />
Every turn has exactly one turn number, starting from 1.
* `Turn SubClassOf hasAnswer max 1 Answer` <br />
A turn has at most one answer; the last turn may be unanswered if time runs out.
* `Turn SubClassOf hasNext only Turn` <br />
The turn after a turn is a turn.
* `Turn SubClassOf hasSelectionDecision exactly 1 SelectionDecision` <br />
Every turn has exactly one selection decision that explains why its question was asked.
* `Functional: hasNext` <br />
Every item has at most one next item.
* `InverseFunctional: hasNext` <br />
Every item has at most one previous item.
* `Irreflexive: hasNext` <br />
An item does not come after itself.
* `Asymmetric: hasNext` <br />
If B comes after A, A does not come after B.
* `Answer SubClassOf inverse (hasAnswer) exactly 1 Turn` <br />
Every answer belongs to exactly one turn.
* `Answer SubClassOf hasScore exactly 1 xsd:decimal` <br />
Every answer has exactly one overall score between 0 and 1.
* `Answer SubClassOf hasBand exactly 1 Band` <br />
Every answer has exactly one band.
* `Answer SubClassOf hasCorrectnessLabel max 1 CorrectnessLabel` <br />
An answer has at most one correctness label.
* `Answer SubClassOf hasCriterionScore some CriterionScore` <br />
Every answer is scored on at least one criterion.
* `Answer SubClassOf attributedTo some Agent` <br />
Every answer's score comes from some agent (a person or a model).
* `CriterionScore SubClassOf inverse (hasCriterionScore) exactly 1 Answer` <br />
Every criterion score belongs to exactly one answer.
* `CriterionScore SubClassOf hasCriterion exactly 1 Criterion` <br />
Every criterion score is for exactly one criterion.
* `CriterionScore SubClassOf hasScore exactly 1 xsd:decimal` <br />
Every criterion score has exactly one score between 0 and 1.
* `Band EquivalentTo {Weak, Acceptable, Strong}` <br />
The only bands are Weak, Acceptable and Strong.
* `DifferentIndividuals: Weak, Acceptable, Strong` <br />
The three bands are different from each other.
* `CorrectnessLabel EquivalentTo {Correct, PartlyCorrect, Incorrect}` <br />
The only correctness labels are Correct, PartlyCorrect and Incorrect.
* `DifferentIndividuals: Correct, PartlyCorrect, Incorrect` <br />
The three correctness labels are different from each other.

## SkillEstimate
![SkillEstimate](../schema-diagram/SkillEstimate.png)

### Axioms
* `SkillEstimate SubClassOf inverse (hasSkillEstimate) exactly 1 Session` <br />
Every skill estimate belongs to exactly one session.
* `SkillEstimate SubClassOf forSkill exactly 1 Skill` <br />
Every skill estimate is for exactly one skill.
* `SkillEstimate SubClassOf hasValue exactly 1 xsd:decimal` <br />
Every skill estimate has exactly one value.
* `SkillEstimate SubClassOf hasStandardError exactly 1 xsd:decimal` <br />
Every skill estimate has exactly one standard error, never negative.
* `SkillEstimate SubClassOf wasDerivedFrom only Answer` <br />
A skill estimate is derived only from answers.
* `SkillEstimate SubClassOf replaces only SkillEstimate` <br />
A skill estimate replaces only another skill estimate.
* `SkillEstimate and (not StartingEstimate) SubClassOf wasDerivedFrom exactly 1 Answer` <br />
Every updated estimate comes from exactly one answer.
* `SkillEstimate and (not StartingEstimate) SubClassOf replaces exactly 1 SkillEstimate` <br />
Every updated estimate replaces exactly one earlier estimate.
* `StartingEstimate SubClassOf SkillEstimate` <br />
A starting estimate is a skill estimate.
* `StartingEstimate SubClassOf wasDerivedFrom max 0 Answer` <br />
A starting estimate comes from no answer.
* `StartingEstimate SubClassOf replaces max 0 SkillEstimate` <br />
A starting estimate replaces nothing.
* `StartingEstimate SubClassOf hasAppliedBaseLevel exactly 1 xsd:decimal` <br />
A starting estimate records the base level it used.
* `StartingEstimate SubClassOf hasAppliedCVRaise exactly 1 xsd:decimal` <br />
A starting estimate records the CV raise it used (0 if the CV does not mention the skill).
* `Functional: replaces`, `InverseFunctional: replaces`, `Irreflexive: replaces`, `Asymmetric: replaces` <br />
The estimates for a skill form a single chain from old to new.
* `ScaleSettings SubClassOf hasCVRaise exactly 1 xsd:decimal[>= 0]` <br />
The scale settings have exactly one CV raise, never negative.
* `ScaleSettings SubClassOf hasLowerCutPoint exactly 1 xsd:decimal` <br />
The scale settings have exactly one lower cut point.
* `ScaleSettings SubClassOf hasUpperCutPoint exactly 1 xsd:decimal` <br />
The scale settings have exactly one upper cut point.
* `DifficultyLevel SubClassOf hasBaseLevel exactly 1 xsd:decimal` <br />
Every difficulty level has exactly one base level.

## SelectionRule
![SelectionRule](../schema-diagram/SelectionRule.png)

### Axioms
* `RulePosition SubClassOf inverse (hasRulePosition) exactly 1 InterviewType` <br />
Every rule position belongs to exactly one interview type.
* `RulePosition SubClassOf usesRule exactly 1 SelectionRule` <br />
Every rule position holds exactly one rule.
* `RulePosition SubClassOf hasPosition exactly 1 xsd:integer` <br />
Every rule position has exactly one position number, starting from 1.
* `RulePosition SubClassOf hasNext only RulePosition` <br />
The slot after a rule position is a rule position.
* `RulePosition and (not LastRulePosition) SubClassOf hasNext exactly 1 RulePosition` <br />
Every rule position except the last has exactly one next position.
* `FirstRulePosition SubClassOf RulePosition` <br />
The first rule position is a rule position.
* `FirstRulePosition SubClassOf inverse (hasNext) max 0 RulePosition` <br />
Nothing comes before the first rule position.
* `FirstRulePosition SubClassOf usesRule value Opening` <br />
The first rule is always Opening.
* `LastRulePosition SubClassOf RulePosition` <br />
The last rule position is a rule position.
* `LastRulePosition SubClassOf hasNext max 0 RulePosition` <br />
Nothing comes after the last rule position.
* `InterviewType SubClassOf hasRulePosition only RulePosition` <br />
An interview type's rule slots are rule positions.
* `InterviewType SubClassOf hasRulePosition exactly 1 FirstRulePosition` <br />
Every interview type has exactly one first rule position.
* `InterviewType SubClassOf hasWeakThreshold exactly 1 xsd:decimal` <br />
Every interview type has exactly one weak threshold between 0 and 1.
* `InterviewType SubClassOf hasStrongThreshold exactly 1 xsd:decimal` <br />
Every interview type has exactly one strong threshold between 0 and 1.
* `SelectionRule SubClassOf triggeredByBand only Band` <br />
A rule is triggered only by bands; some rules, such as Opening and NewSkill, depend on no band.
* `SelectionRule EquivalentTo {Opening, EasierQuestion, PrerequisiteCheck, FollowUp, HarderQuestion, CriterionFollowUp, NewSkill, Revisit}` <br />
These are the only selection rules.
* `DifferentIndividuals: Opening, EasierQuestion, PrerequisiteCheck, FollowUp, HarderQuestion, CriterionFollowUp, NewSkill, Revisit` <br />
The eight rules are different from each other.

## SelectionDecision
![SelectionDecision](../schema-diagram/SelectionDecision.png)

### Axioms
* `SelectionDecision SubClassOf inverse (hasSelectionDecision) exactly 1 Turn` <br />
Every selection decision belongs to exactly one turn.
* `SelectionDecision SubClassOf usesRule exactly 1 SelectionRule` <br />
Every selection decision used exactly one rule.
* `SelectionDecision SubClassOf hasSkippedRule only SelectionRule` <br />
Everything a decision skipped is a rule.
* `SelectionDecision SubClassOf triggeredByAnswer max 1 Answer` <br />
A decision is triggered by at most one answer; the decision for turn 1 has none.
* `triggeredByAnswer SubPropertyOf used` <br />
The answer that triggered a decision is one of the inputs it used (Provenance pattern).
* `SelectionDecision SubClassOf used only (Answer or SkillEstimate)` <br />
A decision uses only answers and skill estimates as inputs. The range includes Answer because `triggeredByAnswer` is a sub-property of `used`.

## Disjointness
* `DisjointClasses: Answer, Band, CV, CandidateRole, CorrectnessLabel, Criterion, CriterionScore, DifficultyLevel, Field, InterviewType, JobDescription, Person, Profession, Question, QuestionBank, Rubric, RubricCriterion, RulePosition, ScaleSettings, SelectionDecision, SelectionRule, Session, Skill, SkillEstimate, SkillRequirement, SkillType, StopReason, Turn` <br />
Nothing belongs to two of these classes; for example, nothing is both a Session and a CV. `Agent` and `esco:Skill` are left out on purpose: a person can be the agent who scores an answer, and we make no claims about ESCO's classes.
