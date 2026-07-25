# Module 02 — Environment and Repo Readiness

## Learning Objectives

By the end of this module you will be able to:

1. Verify that a local development or operations repository is structurally sound and matches expected conventions.
2. Use Git safely in an evidence-production context without modifying source files or polluting shared history.
3. Create a personal evidence subfolder within a shared repository without conflicting with other learners or contributors.
4. Run a test suite and interpret test output, distinguishing passing tests, failing tests, skipped tests, and warnings.
5. Run a validation script and interpret its output, including partial failures.
6. Read synthetic sample data files without modifying them.
7. Save a structured first evidence document that records your environment and setup state.

---

## Plain-English Explanation

Before you can do SRE work on a system, you need to confirm that your working environment is set up correctly. "Environment and repo readiness" is the practice of verifying that:

- The repository you are working from is in a known-good state.
- Your local tooling is the right version and is correctly configured.
- You have the right access to the right directories.
- Tests pass and the system is in a state you would call "healthy baseline."

This is not glamorous work. It is the professional habit of confirming your instruments are calibrated before you start measuring. A doctor does not assume the blood pressure cuff is accurate — they check it. An SRE does not assume their local environment matches production — they verify it.

Skipping this step has real consequences. A learner who begins working from a broken or incorrectly configured environment will produce evidence that does not match the expected state. They will spend hours debugging what turns out to be a local configuration issue rather than a system issue. Worse, they may produce evidence that looks correct but is based on a misconfigured baseline — and they will not discover this until the portfolio defense.

---

## Why This Matters for SRE Work

In a real SRE environment:

- On-call engineers are often expected to be operable within 15 minutes of being paged — including having working tooling and repo access.
- Runbook execution assumes that your local environment can reach the systems described in the runbook.
- Change management relies on your ability to confirm that changes were applied from a known-good codebase.
- Post-incident reviews use Git history to reconstruct what was deployed when — which only works if Git discipline has been maintained throughout.

An SRE team that does not maintain "environment readiness" as a standard practice will accumulate technical debt in the form of engineers who are slower, less reliable, and more likely to introduce errors during high-stress operations. Environment and repo readiness is hygiene — and like all hygiene, it is easier to maintain than to recover.

---

## Capstone Context

The `sre-final-capstone` repository has the following structure:

```
sre-final-capstone/
├── docs/                    # Reference documentation
│   └── REFERENCE_ARCHITECTURE.md
├── labs/
│   ├── evidence/            # YOUR evidence goes here (writable)
│   ├── sample-data/         # Source data (READ ONLY)
│   ├── scenarios/           # Scenario descriptions
│   └── templates/           # Starting templates (copy, do not edit in place)
├── modules/                 # Lesson content (read only)
│   ├── 00-capstone-orientation/
│   ├── 01-system-architecture-review/
│   └── ... (13 total)
├── tests/                   # Test suite
│   └── test_validator.py
└── tools/
    └── validator.py
```

Key rules for this repository:

1. You may write to `labs/evidence/` only.
2. You must never write to `labs/sample-data/`, `modules/`, `docs/`, or `tools/`.
3. You should run, but not modify, the contents of `tests/`.
4. If you modify `labs/templates/`, do it by copying the template to your evidence directory first.

---

## Mental Model

Think of the repository as a laboratory. The lab has:

- **Equipment** (`tools/`, `tests/`) — instruments you use but do not modify.
- **Reference materials** (`docs/`, `modules/`) — books and diagrams you read but do not write in.
- **Sample specimens** (`labs/sample-data/`) — substances you analyze but do not consume or alter.
- **Your lab notebook** (`labs/evidence/`) — the one place where you record your own observations.

In a real laboratory, a scientist who scribbles notes in the reference book is contaminating a shared resource. A scientist who throws away a specimen is destroying reproducibility. The same logic applies here. Your evidence folder is the only place that is yours. Everything else is shared infrastructure.

Git adds another layer to this model. Every change to the repository is recorded with an author, a timestamp, and a description. If you accidentally modify a sample data file, the Git diff will show it. The validator checks the git diff of `labs/sample-data/` against the expected state and will fail if any sample data file has been modified.

---

## Beginner Example

**Verifying your Python version:**

The validator requires Python 3.8 or later. To check:

```
python --version
```

Expected output: `Python 3.8.x` or later.

If you get `Python 2.7.x`, your system's `python` command points to Python 2. Try `python3 --version`. If that also fails, Python 3 is not installed.

**Running the test suite:**

```
python -m pytest tests/ -v
```

Sample output (all passing):

```
collected 12 items

tests/test_validator.py::test_module_dirs_exist PASSED
tests/test_validator.py::test_sample_data_intact PASSED
tests/test_validator.py::test_evidence_dir_writable PASSED
...
12 passed in 0.43s
```

A passing test suite does not mean the system is configured for your specific environment — it means the repository's internal consistency checks pass.

---

## Operational Example

Before deploying a configuration change to the OpsBridge API gateway, the on-call SRE (`sre_oncall`) runs the following readiness checks from their local machine:

1. `git status` — confirms working tree is clean (no unexpected local modifications).
2. `git pull --ff-only` — confirms local is up-to-date with the main branch.
3. `python tools/validator.py` — confirms repository state is valid.
4. `python -m pytest tests/ -q` — confirms tests pass on the current commit.
5. Confirms they have access to the change management ticket (`SYN-CHANGE-001`) and it is in "Approved" status.

Only after all five checks pass does the SRE begin the deployment procedure. This is not paranoia. It is the professional habit of confirming that the instruments are calibrated before beginning a procedure that could affect production systems.

If any check fails, the SRE does not proceed. They investigate the failure, document it, and escalate if the deployment window is at risk.

---

## Common Mistakes

### Mistake 1: Assuming the environment is correct without verifying

"I've used Python before, it'll be fine." This is the most common mistake. Tool versions matter. The validator was written for Python 3.8+. A different Python version may produce different output or different errors. Always verify explicitly.

**Prevention:** The Module 00 checklist includes a step to record your Python and Git versions. Module 02 requires you to re-verify them and confirm nothing has changed.

### Mistake 2: Running git commands that modify history

`git rebase`, `git reset --hard`, `git commit --amend`, `git push --force` — these are all commands that modify git history. In a shared repository, history modification is destructive. In a personal evidence-collection context, it can cause the validator to misattribute changes.

**Prevention:** In this repository, the only git commands you should run are: `git status`, `git log`, `git diff`, `git checkout` (to restore modified source files), and `git pull --ff-only` (to update from upstream without rewriting local changes).

### Mistake 3: Writing evidence files directly in labs/templates/

Templates are starting points. Editing the template in place means you cannot restart a module cleanly, and a second learner working in the same environment will get your half-completed template instead of the original.

**Prevention:** Always copy templates to your evidence directory before editing. The lab steps make this explicit, but it is worth internalizing as a habit.

### Mistake 4: Ignoring test failures and proceeding anyway

If the test suite fails, something in the repository is in an unexpected state. Proceeding without investigating the failure means you are building evidence on top of an unknown foundation.

**Prevention:** Treat test failures the same way you would treat a failing health check in production — stop, investigate, resolve, then proceed.

### Mistake 5: Not confirming sample data is present before starting labs

If a sample data file is missing when you begin a lab, you will not notice until you are several steps in and the lab instruction refers to a file that does not exist. This is more disruptive than checking at the start.

**Prevention:** The Module 02 lab includes a step to list all files in `labs/sample-data/` and record them. Do this before starting any subsequent module.

---

## Evidence You Must Produce

For Module 02, produce the following in `labs/evidence/02-environment-readiness/`:

1. `environment-verification.md` — Detailed record of your local environment: all tool versions, repository state (HEAD hash, branch name, clean/dirty working tree), and test suite results (full output).
2. `validator-output.md` — Full output of the validator run for all modules (or at minimum the module-00 and module-01 checks), with date and time of run.
3. `sample-data-inventory.md` — A list of all files in `labs/sample-data/`, with their sizes (from `ls -lh` or equivalent), confirming they are present and unmodified.
4. `test-run-output.md` — Full output of `python -m pytest tests/ -v`, with date and time of run. If any tests fail, include your diagnosis and (if resolved) the resolution.

---

## Summary

Environment and repo readiness is the operational discipline of confirming your instruments are calibrated before you use them. In the context of the SRE Final Capstone, this means:

- Your Python and Git versions are verified.
- The repository is in a known-good state (validator passes, tests pass).
- Sample data is present and unmodified.
- Your evidence directory is writable.
- You understand which directories you may write to and which you must not touch.

This module produces evidence that is referenced by the Module 13 portfolio defense. A reviewer who notices your environment verification was never updated after Module 02 will ask why — and "I assumed it was still fine" is not an acceptable answer. Verify, record, date. Then proceed.
