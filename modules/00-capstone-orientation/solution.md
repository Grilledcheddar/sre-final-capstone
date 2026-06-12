# Module 00 Solution — Capstone Orientation

## Complete Answer

The Module 00 lab has no single correct answer in the way a math problem does. The correct answer is a set of three evidence files that meet the quality standard described in the lesson. What follows is the reasoning path a strong learner should have taken, an annotated example of each file, and notes on what distinguishes strong evidence from weak evidence.

---

## Reasoning Path

**Step 1: Read before doing.**

A common mistake is to start the lab without reading the lesson. The lesson establishes vocabulary (evidence, synthetic data, trust boundary, etc.) that the lab steps assume. If you skipped the lesson, go back and read it now.

**Step 2: Confirm structure first, write evidence second.**

Many learners open their text editor before confirming that the repository structure is healthy. This leads to evidence documents that record a broken state as if it were a passing state. Always run the validator before writing evidence. If the validator fails, resolve the failure and re-run it. Only then write the result.

**Step 3: Write in your own words.**

The evidence files must describe what you did and what you found, not what the instructions said you would do. A reviewer can tell the difference between "I ran the validator and it reported X" and "The lab says to run the validator."

**Step 4: Be specific about dates and versions.**

Dates and version numbers are not bureaucratic filler. They allow a reviewer to determine whether your environment matches the environment the capstone was designed for. A Python version discrepancy can explain why the validator behaves differently for you than for another learner.

---

## Annotated Example: environment-notes.md

The following is an example of a strong `environment-notes.md`. Your file will have different values, but the structure and level of detail should be similar.

```markdown
# Environment Notes — Module 00

Date created: 2026-06-11
Last updated: 2026-06-11

## Local Environment

- Operating system: Ubuntu 22.04.4 LTS (or macOS 14.3, or Windows 10 22H2 — whatever is accurate)
- Python version: 3.11.7
- Git version: 2.43.0
- Text editor: VS Code 1.89.1

## Repository State

- Repository path: /home/sre_oncall/repos/sre-final-capstone
- HEAD commit hash: a3f91bc
- HEAD commit message: Initial scaffold: modules 00-13, sample data, templates

## Validator Output

Running validator...
Checking module directories... OK
Checking sample data integrity... OK
Checking evidence directory write permissions... OK
ALL CHECKS PASSED

## Issues Encountered

No issues encountered.

## Sample Data Files Present

ansible-run-summary.json
change-records.md
cloud-resources.csv
container-images.csv
dependencies.csv
kubernetes-objects.yaml
services.csv
terraform-plan-summary.json
```

**What makes this strong:**

- Every field has a real value.
- The validator output is pasted verbatim, not summarized.
- The sample data file list is derived from actually running `ls labs/sample-data/`, not from memory.

**What weak versions look like:**

- "Python version: recent" — not acceptable.
- "Validator output: passed" — a summary, not the actual output.
- "Issues: none" without the word "encountered" — ambiguous.

---

## Annotated Example: first-evidence-entry.md

```markdown
# First Evidence Log Entry

Module: 00-capstone-orientation
Date: 2026-06-11
Author: sre_oncall

## What I Did

I read the lesson for Module 00, then followed all nine steps of the lab.
I confirmed the repository structure, captured the HEAD commit hash,
ran the validator (which passed), and created the evidence folder for this module.
I wrote environment-notes.md with my actual tool versions, then completed
the orientation checklist. The step that took the longest was reading the lesson
carefully enough to understand why evidence quality matters — I had initially
assumed it was just about saving files, but the lesson reframed it as about
producing traceable, specific, dated records that a reviewer can trust.

## What I Learned

The distinction between a claim and evidence was new to me in this specific framing.
I have saved notes before, but I had not thought about the difference between
writing what the instructions said I would find versus writing what I actually found.
This reframing will change how I write my engineering notes going forward.

## Outstanding Questions

I want to understand what the portfolio defense actually looks like — specifically,
what kinds of questions the reviewer will ask. I also want to know whether
I should keep all my evidence in Markdown or whether the reviewer expects
other formats for certain modules.
```

**What makes this strong:**

- Written in first person, past tense, describing specific actions.
- "What I Learned" contains a genuine insight, not a rephrasing of the lesson.
- "Outstanding Questions" contains real questions that show engagement with the material.

---

## Evidence References

Strong Module 00 evidence will reference:

- The specific validator command run and its output.
- The HEAD commit hash captured during the lab.
- The actual list of files found in `labs/sample-data/`.
- Your own honest self-assessment in the first evidence entry.

---

## Common Wrong Approaches

**Wrong approach 1: Copying the lesson text into evidence files.**

The lesson describes concepts. Evidence documents describe what you did and what you found. These are different things. Copying lesson text into an evidence file creates a document that is long but contains no evidence.

**Wrong approach 2: Creating evidence files with placeholder text.**

Some learners create the required files but leave them with minimal or placeholder content, intending to fill them in later. This rarely works. Later modules build on the assumption that Module 00 evidence is complete. Fill in the files during the lab session.

**Wrong approach 3: Running the validator once and assuming it will always pass.**

The validator checks the state of the repository at the moment it runs. If you later modify a sample data file accidentally, the validator will fail — but you will not know unless you run it again. The practice of re-running the validator at the end of each module is a good habit to build.

---

## What a Strong Portfolio Answer Looks Like

In the final portfolio defense, the reviewer may ask:

"Walk me through your Module 00 evidence."

A strong answer:

"My Module 00 evidence is in `labs/evidence/00-orientation/`. It contains three files. The `environment-notes.md` records my local setup: [specific OS and tool versions], the HEAD commit hash [specific hash], and the validator output, which passed all checks. The `orientation-checklist.md` shows all items completed on [date]. The `first-evidence-entry.md` is my first log entry, where I noted that the most important thing I took from the lesson was [specific insight]. I also completed the intermediate challenge, which produced a gap analysis showing that my weakest area going into the capstone is [specific topic], which I addressed by spending extra time on Module [N]."

A weak answer:

"I completed the orientation module. I set up my environment and saved some files."

The difference is not effort — it is specificity and traceability.
