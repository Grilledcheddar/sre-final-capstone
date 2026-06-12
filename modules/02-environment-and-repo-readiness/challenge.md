# Module 02 Challenges — Environment and Repo Readiness

---

## Beginner Challenge

**Title:** Write a personal environment readiness runbook

A runbook is a step-by-step procedure document. Write a personal runbook for the process of verifying that your SRE capstone environment is ready to use after a computer restart or a several-day break from the repository.

Save it as `labs/evidence/02-environment-readiness/personal-readiness-runbook.md`.

Your runbook must include:
1. A trigger: when should this runbook be executed?
2. At least eight numbered steps in the correct order.
3. For each step, the command to run and the expected output.
4. A "pass" and "fail" criterion for each step.
5. Escalation: what to do if a step fails and cannot be resolved.

**Minimum acceptable answer:** All five components present. Steps cover Python, Git, repository structure, validator, and test suite. Fail criteria are specific ("test output shows FAILED" not "something goes wrong").

---

## Intermediate Challenge

**Title:** Simulate and diagnose a dirty working tree

**Setup (do this carefully — you will undo it):**

Open `labs/sample-data/services.csv` in a text editor. Add a space to the end of the first data line. Save the file. Do not commit the change.

Now:
1. Run `git status` and record the output.
2. Run `git diff labs/sample-data/services.csv` and record the output.
3. Run the validator and record the output.
4. Run the test suite and record the output.
5. Restore the file: `git checkout labs/sample-data/services.csv`.
6. Re-run the validator and test suite to confirm they pass.

Write up your findings in `labs/evidence/02-environment-readiness/dirty-tree-simulation.md`, documenting:
- What each tool showed during the dirty state.
- Which tools detected the modification and which did not.
- How the restoration was performed.
- What this exercise demonstrates about the value of each check.

**Minimum acceptable answer:** All six simulation steps documented with actual output. Clear analysis of which tools detect the modification. Lesson learned section that goes beyond "don't modify sample data."

---

## Advanced Challenge

**Title:** Write a repository health check script

Write a shell script or Python script that automates the environment readiness checks from the lab. The script should:

1. Check the Python version and fail with an informative message if it is below 3.8.
2. Check that required packages (pytest, pyyaml) are installed.
3. Run `git status` and fail if any files outside `labs/evidence/` are modified.
4. Run `git diff labs/sample-data/` and fail if the diff is non-empty.
5. Run the validator and fail if it does not exit with code 0.
6. Run pytest and fail if any tests fail.
7. Print a final summary: READY or NOT READY with a list of any failures.

Save the script as `labs/evidence/02-environment-readiness/health-check.sh` (or `.py` if you write it in Python).

Run it and paste the output into a separate file: `labs/evidence/02-environment-readiness/health-check-output.md`.

**Minimum acceptable answer:** Script runs without syntax errors. All six checks are implemented. READY/NOT READY output is generated. Output file contains actual run results.

---

## Stretch Challenge

**Title:** Document the capstone repository as if onboarding a new contributor

Write a technical onboarding guide for the `sre-final-capstone` repository aimed at a new learner who is familiar with Python and Git but has never worked with this repository before. The guide should cover:

1. How to clone the repository and verify the initial state.
2. The directory structure and what each directory is for.
3. What the learner may and may not write to.
4. How to run the validator and tests, and how to interpret the output.
5. How to structure their evidence folder.
6. Common mistakes and how to avoid them (at least five, different from the ones in the lesson).
7. How to get help when stuck (in the context of the capstone: which module files to consult).

Save as `labs/evidence/02-environment-readiness/contributor-onboarding-guide.md`.

**Minimum acceptable answer:** Guide is usable by someone with no prior exposure to this repository. All seven sections present. Common mistakes are specific to this repository, not generic Git or Python advice. The guide would pass your own evidence review protocol (from the Module 00 stretch challenge, if completed).
