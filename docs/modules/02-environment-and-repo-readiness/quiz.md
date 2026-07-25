# Module 02 Quiz — Environment and Repo Readiness

Save answers in `labs/evidence/02-environment-readiness/quiz-answers.md`.

---

## Questions

**1.** (Multiple choice) You run `git status` and see the following output:

```
On branch main
Changes not staged for commit:
  modified:   labs/sample-data/services.csv

Untracked files:
  labs/evidence/02-environment-readiness/environment-verification.md
```

What is the correct response?

A. Both items are expected and you can proceed.
B. The modified sample data file must be restored before proceeding; the untracked evidence file is expected.
C. The untracked evidence file must be committed before proceeding; the modified sample data is expected.
D. Both items are problems that must be resolved before proceeding.

**2.** (Multiple choice) The test suite exits with the message `3 failed, 9 passed`. What is the correct action?

A. Proceed — 9 out of 12 is a passing score.
B. Re-run the tests with `--ignore-glob=*failing*` to skip the failing tests.
C. Read the failure output, diagnose each failure, attempt remediation, and re-run. Document everything.
D. Reset the repository with `git reset --hard HEAD` and re-run.

**3.** (Multiple choice) Which of the following commands is safe to run in this capstone repository?

A. `git commit -am "save my progress"`
B. `git reset --hard HEAD`
C. `git diff labs/sample-data/`
D. `git push --force origin main`

**4.** (Short answer) Explain why recording the exact pytest output (rather than a summary) matters for the evidence quality of your test-run-output.md.

**5.** (Short answer) The Module 02 lab instructs you to run `git diff labs/sample-data/` and record the result. Why does it use `git diff` specifically on `labs/sample-data/` rather than on the whole repository?

**6.** (Short answer) You run `pip install pytest` inside a virtual environment, then deactivate the virtual environment, and then run `python -m pytest tests/ -v`. The command fails with "no module named pytest." Explain what happened and how to fix it.

**7.** (Scenario) You are setting up the capstone environment on a new laptop. After cloning the repository and running `python -m pytest tests/ -v`, two tests fail: `test_sample_data_intact` and `test_evidence_dir_writable`. What are the most likely causes of each failure, and what steps would you take to diagnose and fix them?

**8.** (Scenario) A colleague says: "I skipped Module 02 because I already know my environment is set up correctly — I just did a fresh install last week." Evaluate this reasoning from an SRE discipline perspective.

**9.** (Evidence interpretation) A learner's `validator-output.md` contains only the following text: "The validator passed." Rate this as evidence on a scale of 1-5 and explain what is missing.

**10.** (Multiple choice) Which of the following best describes the purpose of the `labs/templates/` directory?

A. It stores completed example evidence documents that learners can copy directly into their evidence folder.
B. It stores starting-point documents that learners copy to their evidence directory, then fill in, without modifying the originals.
C. It stores the validator configuration files that define what counts as valid evidence.
D. It stores the sample data files that labs use as input for exercises.

**11.** (Decision justification) You are midway through Module 04 when you realize that `labs/sample-data/cloud-resources.csv` has been modified — you can see it in `git diff`. You do not remember modifying it, but the diff shows one line changed. Describe exactly what you would do, what you would record in your evidence, and how you would prevent this from happening again.

**12.** (Short answer) What is the difference between the validator passing and the tests passing? Could one pass while the other fails? Give an example of each scenario.

---

## Answer Key

**1. B**

Explanation: Modified files in `labs/sample-data/` are always a problem and must be restored. Untracked files in `labs/evidence/` are expected — the evidence directory is intentionally not tracked by git.

**2. C**

Explanation: Test failures must be diagnosed and resolved, or at minimum understood, before proceeding. Option A is wrong because test failures indicate a problem. Option B bypasses failures rather than addressing them. Option D (hard reset) may destroy evidence files in `labs/evidence/` since they are untracked — a dangerous action.

**3. C**

Explanation: `git diff labs/sample-data/` is a read-only operation that shows what has changed. Options A, B, and D all modify repository state in ways that could be harmful. Option A commits evidence files into the shared repository (unintended). Option B hard-resets the working tree, potentially deleting untracked evidence files. Option D force-pushes to main, which is destructive for any shared repository.

**4.** The exact output shows which specific tests passed or failed, the test runner version, the platform, and the timing. A summary ("tests passed") cannot be used to verify which checks were run, whether warnings were suppressed, or whether the test count changed between runs. If a future module run shows a regression (a test that was passing now fails), the exact historical output is needed to confirm which tests were passing at baseline.

**5.** The validator specifically checks the integrity of sample data files. Running `git diff` only on `labs/sample-data/` focuses the check on the directory that must remain unmodified. Running `git diff` on the whole repository would mix in expected changes (evidence files may be staged or modified) with unexpected ones (sample data changes), making it harder to spot the problem.

**6.** What happened: `pip install` inside a virtual environment installs packages only within that environment. When you deactivate the environment, your shell's `python` command points to the system Python, which does not have pytest installed. Fix: reactivate the virtual environment (`source venv/bin/activate` on Linux/macOS, `venv\Scripts\activate` on Windows) and then run pytest. Alternatively, install pytest in the system Python environment: `pip install pytest` outside any virtual environment.

**7.** `test_sample_data_intact`: Most likely cause — the sample data files were not cloned correctly (perhaps the repository was downloaded as a zip rather than cloned), or the files have different line endings than expected. Diagnosis: run `git diff labs/sample-data/` and `git status`. Fix: `git checkout labs/sample-data/` to restore all sample data to the committed state. If the repository was downloaded as a zip, re-clone with git.

`test_evidence_dir_writable`: Most likely cause — the `labs/evidence/` directory either does not exist or was created with permissions that do not allow the current user to write to it. Diagnosis: `ls -la labs/` to check permissions. Fix: `chmod u+w labs/evidence` or recreate the directory with proper permissions.

**8.** This reasoning is flawed from an SRE discipline perspective. "It worked last week" is a claim, not evidence. Between last week and today, package updates could have changed behavior, system Python could have been upgraded, the repository could have been updated with new tests that now fail, or the evidence directory could have been deleted. A fresh install last week eliminates hardware problems but does not eliminate configuration drift. The purpose of the Module 02 verification is to produce a dated, specific, traceable record of the environment state — not to confirm what you believe to be true.

**9.** Rating: 1 out of 5. Missing: the actual validator output (all check names and results), the date and time of the run, the command used to run the validator, the repository state at the time of the run, and any warnings generated. "The validator passed" is a claim, not evidence.

**10. B**

Explanation: Templates are starting-point documents that learners must copy before editing. Editing the original template in place corrupts the shared resource. They are not completed examples (A), not validator config (C), and not sample data (D).

**11.** Steps: First, run `git diff labs/sample-data/cloud-resources.csv` to see exactly what changed. Record the diff output in your evidence document. Restore the file: `git checkout labs/sample-data/cloud-resources.csv`. Re-run the validator to confirm it passes. Document in your evidence: date of discovery, what was changed (from the diff), that it was restored, and the post-restoration validator result.

Prevention: Before starting each lab, run `git diff labs/sample-data/` as the first step. Only open sample data files with read-only intent. If your editor has a "read-only mode," enable it when opening sample data files.

**12.** The validator checks that evidence files exist in the right directories and that sample data is unmodified. The test suite runs unit tests on the validator logic itself. They can fail independently:

- Tests pass, validator fails: The validator is correctly implemented (tests verify the logic), but the current repository state does not pass the validation rules (for example, an evidence file is missing).
- Validator passes, tests fail: A test was written for a case that the current validator does not handle correctly, even though the current repository state happens to be valid. This might indicate a test bug or a regression in validator logic that would only manifest in edge cases.
