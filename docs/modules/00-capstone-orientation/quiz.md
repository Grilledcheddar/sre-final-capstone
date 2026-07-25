# Module 00 Quiz — Capstone Orientation

Answer all questions in writing. For multiple-choice questions, write the letter of your answer and a one-sentence justification. For short-answer and scenario questions, write at least two complete sentences.

Save your answers in `labs/evidence/00-orientation/quiz-answers.md`.

---

## Questions

**1.** (Multiple choice) Which of the following best describes the purpose of the evidence folder in this capstone?

A. To store copies of the sample data files for offline reference.
B. To accumulate a traceable record of work done, findings made, and decisions justified.
C. To provide a backup of the module instruction files in case the source is deleted.
D. To demonstrate that you have opened and read each file in the repository.

**2.** (Multiple choice) A learner finishes the Module 03 lab, confirms the expected output in their terminal, and moves on to Module 04. They do not save any output files. What is the most accurate description of their situation?

A. They completed Module 03 successfully because the validator will confirm they ran the commands.
B. They have partial credit for Module 03 because they demonstrated technical capability even without evidence.
C. They have not completed Module 03 in any meaningful sense because they have no record of what they found.
D. They should go back and recreate their answers from memory before starting Module 04.

**3.** (Multiple choice) Which of the following is the correct behavior when working with files in `labs/sample-data/`?

A. Edit the files freely as part of the lab process — they are designed to be modified.
B. Read from the files but never write to them; copy relevant excerpts into your evidence documents.
C. Delete files from `labs/sample-data/` after you have processed them to keep the directory clean.
D. Ignore the files entirely and work only from the templates in `labs/templates/`.

**4.** (Multiple choice) The synthetic service identifier `SYN-SVC-003` refers to:

A. A real service running at opsbridge.example.test that you can query directly.
B. A placeholder that you should replace with a real service name from your own infrastructure.
C. A fictional service identifier used only within the capstone scenario, safe to reference in evidence documents.
D. A service identifier used in the validator script to check your file structure.

**5.** (Short answer) Explain in your own words the difference between a "claim" and "evidence" as those terms are used in the lesson. Give an example of each.

**6.** (Short answer) A learner writes the following in their evidence document: "I reviewed the service inventory and everything looks fine." Identify at least two specific problems with this as an evidence statement, and rewrite it to meet the standard described in the lesson.

**7.** (Short answer) Why does the lesson recommend running the validator before writing evidence documents, rather than after?

**8.** (Scenario) You are partway through Module 06 and you realize you accidentally edited `labs/sample-data/terraform-plan-summary.json` to add a comment. The validator now fails with a sample data integrity error. Describe exactly what you should do, step by step, to resolve this situation without losing any evidence you have already produced.

**9.** (Scenario) A colleague tells you they finished the capstone in record time by reading the solution files first and then copying the required evidence structure from those solutions. They argue this is efficient because the solutions show exactly what is expected. Evaluate this approach from an SRE learning and portfolio defense standpoint. Is there anything technically wrong with it? Is there anything practically wrong with it?

**10.** (Evidence interpretation) Read the following evidence entry and rate it on a scale of 1 (very weak) to 5 (very strong). Justify your rating with at least three specific observations.

```
# Evidence Entry
Module 3 done. Found services. Saved template.
```

**11.** (Decision justification) The lesson says "A claim without evidence is not a finding. It is a feeling." In a real production SRE environment — not the capstone — describe a situation where this principle would apply and what could go wrong if it were ignored.

**12.** (Multiple choice) Which of the following is the correct way to handle a checklist item that is blocked because a prerequisite tool is not installed on your machine?

A. Mark it complete and note that it would have passed if the tool were installed.
B. Skip it and move to the next item without noting it anywhere.
C. Mark it blocked with a `[!]` marker and write an explanation of what is blocked and what you tried.
D. Stop the entire lab and do not proceed until the tool is installed.

---

## Answer Key

**1. B**

Explanation: The evidence folder is a traceable record, not a backup or a demonstration of file access. Option A describes sample-data, not evidence. Options C and D are incorrect because the purpose is to document work done, not to protect source files.

**2. C**

Explanation: The lesson is explicit that performing a lab step without saving evidence is not completing the module. Option A is incorrect because the validator checks file presence, not command execution history. Option B is incorrect because partial credit requires at least some evidence. Option D is a reasonable remediation but does not describe their current situation accurately.

**3. B**

Explanation: The lesson states that `labs/sample-data/` is read-only reference material. The validator checks sample data integrity. Modifying, deleting, or ignoring the files all violate the lab guidelines.

**4. C**

Explanation: All SYN-* identifiers are explicitly described in the lesson as synthetic and fictional. They are safe to reference in evidence documents precisely because they are not real service identifiers.

**5.** Strong answers will include:

- A claim is an assertion without supporting evidence: "I reviewed the architecture."
- Evidence is a specific, traceable artifact: a completed template with named components, dated, filed in a specific location.
- The distinction is that evidence can be examined independently by someone who was not present when the work was done.

**6.** Problems with the original statement:

1. "Everything looks fine" is not a finding — it does not name what was examined or what would constitute "not fine."
2. There is no date, no specific service IDs, no named artifacts.
3. The phrase "I reviewed" does not specify what was reviewed or how.

Rewritten: "On [date], I reviewed the service inventory in `labs/sample-data/services.csv`. I found eight services (SYN-SVC-001 through SYN-SVC-008). SYN-SVC-006 was flagged as Tier 1 but had no listed backup owner, which I recorded as a finding in my service inventory template."

**7.** Strong answers will note that writing evidence of a broken state as if it were a passing state creates a false record. The validator confirms the environment is in the expected state. Evidence written after a passing validator run can be trusted to reflect a correct starting point.

**8.** Step-by-step resolution:

1. Do not make any further changes to `labs/sample-data/`.
2. Use `git checkout labs/sample-data/terraform-plan-summary.json` to restore the file to its last committed state.
3. Run the validator again and confirm it passes.
4. Note the incident in your evidence document for Module 06 under a heading like "Issues Encountered," including what happened and how it was resolved.
5. Continue the lab from where you left off.

**9.** Technically: there may be nothing that prevents it from producing files that satisfy the validator's structural checks. Practically: the portfolio defense will ask specific questions about methodology, findings, and decision rationale that cannot be answered by someone who copied solutions without doing the work. Additionally, the solutions describe what strong evidence looks like, not what that learner's specific environment produced. Dates, version numbers, and specific findings will be wrong or missing.

**10.** Rating: 1 out of 5.

Problems:
1. No date.
2. No module number, author, or context.
3. "Found services" is a vague claim, not a finding.
4. "Saved template" does not indicate what was filled in.
5. Three words are used where three paragraphs are expected.

**11.** Strong answers will describe a scenario such as: a team believes a database is replicated to a secondary region based on memory of a past configuration. An incident causes a primary failure. When the team attempts failover, they discover the replication was disabled six months ago and no one documented the change. The claim ("we have replication") was held as fact without evidence (a replication status report, a tested failover runbook, a monitoring alert for replication lag). The consequence is extended downtime.

**12. C**

Explanation: The lab instructions specify `[!]` for blocked items with an explanation. Option A creates a false record. Option B loses the information about the blockage. Option D may be unnecessarily disruptive if the item is not on the critical path.
