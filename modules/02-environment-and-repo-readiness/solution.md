# Module 02 Solution — Environment and Repo Readiness

## Complete Answer

Module 02 produces four evidence documents. The correct answers are the actual outputs from your specific environment — there is no single correct version number or test count. What follows is the reasoning path, quality criteria, and annotated examples showing what the documents should look like at various quality levels.

---

## Reasoning Path

**Run every command before writing any document.**

The most common error is writing the environment verification before running all the checks. If a check fails mid-way and requires remediation, any documentation written before the failure may be incorrect. Run all checks first, record the raw outputs in a scratch document, then write the structured evidence files.

**Record the exact output, not a summary.**

"Tests passed" is not adequate. "12 passed in 0.43s" is adequate. The exact output can be used by a reviewer to cross-reference test suite versions and check for regressions. A summary cannot.

**Date and time every recorded output.**

Validator and test suite output should be dated and timed. The simplest approach is to prefix the output with a line like:

```
Run at: 2026-06-11 14:32:07 UTC
```

This is particularly important for the validator, which may be run multiple times if remediation steps are needed.

**Distinguish observed state from expected state.**

When recording git status, do not write "Working tree was clean." Write "git status output was: [exact output]." The distinction matters because "was clean" is your interpretation and could be wrong. The exact output is the fact.

---

## Annotated Example: environment-verification.md

```markdown
# Environment Verification — Module 02

Date: 2026-06-11
Author: sre_oncall

## Tool Versions

- Python: 3.11.7 (from `python3 --version`)
- pip: 23.3.1 (from `pip --version`)
- Git: 2.43.0 (from `git --version`)
- pytest: 7.4.3 (from `pip show pytest | grep Version`)
- pyyaml: 6.0.1

## Repository State

- HEAD commit hash: a3f91bc
- HEAD commit message: Initial scaffold: modules 00-13, sample data, templates
- Branch: main (confirmed from `git status` header)
- Working tree: Clean. `git status` showed: "nothing to commit, working tree clean"
  Exception: labs/evidence/ directory contents are untracked as expected.

## Directory Structure

Root:
docs  labs  modules  tests  tools

labs/:
evidence  sample-data  scenarios  templates

labs/sample-data/:
ansible-run-summary.json   container-images.csv   kubernetes-objects.yaml
change-records.md          dependencies.csv       services.csv
cloud-resources.csv        terraform-plan-summary.json

labs/templates/:
architecture-review-template.md  component-inventory-template.md
orientation-checklist.md         trust-boundary-template.md
user-journey-template.md

modules/:
00-capstone-orientation    04-cloud-infrastructure-review
01-system-architecture-review   05-container-and-kubernetes-review
02-environment-and-repo-readiness  06-configuration-and-automation-review
03-service-and-dependency-mapping  [and 7 more...]

tests/:
test_validator.py

tools/:
validator.py

## Issues Found

No issues found. All directories present. Working tree clean. All sample data files present.
```

**What makes this strong:** Every tool version is recorded with the exact command used to obtain it. Repository state uses exact git output, not paraphrase. Directory structure is actually listed, not summarized.

---

## Annotated Example: test-run-output.md

```markdown
# Test Run Output — Module 02

Run at: 2026-06-11 14:32:07 UTC
Command: python -m pytest tests/ -v

## Full Output

============================= test session starts ==============================
platform linux -- Python 3.11.7, pytest-7.4.3, pluggy-1.3.0
rootdir: /home/sre_oncall/repos/sre-final-capstone
collected 12 items

tests/test_validator.py::test_module_dirs_exist PASSED              [  8%]
tests/test_validator.py::test_sample_data_intact PASSED             [ 16%]
tests/test_validator.py::test_evidence_dir_writable PASSED          [ 25%]
tests/test_validator.py::test_validator_passes_clean_state PASSED   [ 33%]
tests/test_validator.py::test_templates_present PASSED              [ 41%]
tests/test_validator.py::test_no_placeholder_text_in_evidence PASSED [ 50%]
[... etc ...]

============================== 12 passed in 0.43s ==============================

## Summary

All 12 tests passed in 0.43 seconds. No failures, no warnings, no skipped tests.
The tests confirm: all module directories exist, sample data files are intact,
the evidence directory is writable, the validator logic is functional for the
current repository state, and templates are present. This represents a healthy
baseline environment.
```

---

## Common Wrong Approaches

**Wrong approach 1:** Writing `test-run-output.md` with only the summary line ("12 passed") and not the full pytest output. The full output is required because it shows which specific tests passed, which is the verifiable evidence.

**Wrong approach 2:** Recording `git status` as clean when you actually have modified files in `labs/evidence/` that are untracked. Untracked files in `labs/evidence/` are expected and normal — they should be noted but not treated as a problem. The difference between "clean" and "clean with expected untracked evidence files" is a meaningful distinction.

**Wrong approach 3:** Running the validator and recording "PASS" without recording the specific checks that passed. If the validator later adds or removes checks, a reviewer cannot determine which checks were passing at the time of your Module 02 run.

---

## Evidence References

Your `environment-verification.md` will be referenced by the Module 13 portfolio defense reviewer to establish your baseline environment. Discrepancies between your Module 02 environment and later behavior (for example, a test that was passing in Module 02 that now fails) are legitimate evidence topics.

---

## What a Strong Portfolio Answer Looks Like

Reviewer: "Walk me through your Module 02 environment verification."

Strong answer: "My Module 02 evidence is in `labs/evidence/02-environment-readiness/`. I ran all checks on [date] from a clean working tree at commit [hash]. I was running Python [version], Git [version], and pytest [version]. All 12 tests passed, the validator passed all checks, and the git diff on `labs/sample-data/` was clean. The one thing I noted was that I had to install `pyyaml` because it was not in my initial Python environment — that is recorded in the environment-verification.md under 'Issues Found.'"

That answer is specific, references a concrete file, and discloses a minor issue rather than omitting it. Disclosing resolved issues shows professional honesty, not weakness.
