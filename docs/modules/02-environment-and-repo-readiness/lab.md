# Module 02 Lab — Environment and Repo Readiness

## Goal

Verify your local environment is correctly configured, run the test suite and validator, confirm all sample data is present and unmodified, create your evidence directory for this module, and produce four structured evidence documents.

---

## Prerequisites

- Module 00 completed with all three evidence files saved.
- Git, Python 3.8+, and pip installed.
- The repository cloned (not downloaded as a zip).

---

## Synthetic Data Notice

No sample data files are modified in this lab. You will read file names and sizes from the `labs/sample-data/` directory only. All SYN-* identifiers in any files you encounter are synthetic.

---

## Step-by-Step Lab

### Step 1 — Create your evidence directory

```
mkdir labs/evidence/02-environment-readiness
```

### Step 2 — Verify Python version

Run:

```
python --version
```

If the output shows Python 2.x, run:

```
python3 --version
```

Record the output. If Python 3.8 or later is not available, consult the troubleshooting guide before continuing.

### Step 3 — Verify Git version

Run:

```
git --version
```

Record the output.

### Step 4 — Verify pip and dependencies

Run:

```
pip list
```

Scan the output for the following packages (or their Python 3 equivalents):
- `pytest`
- `pyyaml`
- `jsonschema` (if present)

If any are missing, install them:

```
pip install pytest pyyaml
```

Record which packages were already present and which (if any) you installed.

### Step 5 — Confirm repository structure

Run:

```
ls -1
```

from the repository root. Confirm the following directories are present: `docs`, `labs`, `modules`, `tests`, `tools`.

Then confirm the subdirectory structure:

```
ls labs/
ls labs/sample-data/
ls labs/templates/
ls modules/
ls tools/
ls tests/
```

Record the full output of each command.

### Step 6 — Check working tree status

Run:

```
git status
```

Expected output should show:

```
On branch main
nothing to commit, working tree clean
```

If you see modified files in the output and none of them are in `labs/evidence/`, investigate before continuing. An unexpected modification to a source file should be resolved using `git checkout <filename>` before proceeding.

If the working tree shows files in `labs/evidence/` as untracked, this is expected — your evidence files are intentionally not committed to the shared repository.

Record the full `git status` output.

### Step 7 — Capture HEAD commit information

Run:

```
git log --oneline -5
```

Record the five most recent commit hashes and messages. Note the HEAD commit.

### Step 8 — Run the full test suite

Run:

```
python -m pytest tests/ -v
```

Wait for all tests to complete. Do not interrupt the run.

Record the full output, including:
- Number of tests collected.
- Number passed, failed, skipped, and warned.
- Any error messages.

If all tests pass, continue to Step 9.

If tests fail:
- Read the failure output carefully.
- Identify whether the failure is in the test itself (a test bug) or in the code being tested (a validator or tool bug).
- Consult the troubleshooting guide for this module.
- Do not proceed past Step 8 until you understand why tests are failing, even if you cannot fix the underlying issue. Record your diagnosis.

### Step 9 — Run the validator

Run:

```
python tools/validator.py
```

Record the full output, including any warnings.

If the validator fails for reasons you understand (for example, an evidence directory from a previous module is missing), resolve the issue and re-run. If it fails for reasons you do not understand, record the failure output and your hypothesis about the cause in your evidence document.

### Step 10 — Inventory the sample data

Run:

```
ls -lh labs/sample-data/
```

(On Windows, use `dir labs\sample-data\` or `Get-ChildItem labs\sample-data\ | Select-Object Name, Length`.)

Record the full output, including file names and sizes.

Confirm you see at least the following files:
- `services.csv`
- `dependencies.csv`
- `cloud-resources.csv`
- `change-records.md`
- `kubernetes-objects.yaml`
- `container-images.csv`
- `terraform-plan-summary.json`
- `ansible-run-summary.json`

If any file is missing, note it in your evidence document and consult the troubleshooting guide.

### Step 11 — Verify sample data is unmodified

Run:

```
git diff labs/sample-data/
```

Expected output: no output (empty diff means no modifications).

If there is any output, it means a sample data file has been modified. Restore it using:

```
git checkout labs/sample-data/<filename>
```

Record whether the diff was clean or whether you had to restore any files.

### Step 12 — Write the environment-verification.md

Create `labs/evidence/02-environment-readiness/environment-verification.md`.

Write the following sections, filled in with your actual data:

```markdown
# Environment Verification — Module 02

Date: YYYY-MM-DD
Author: [name or handle]

## Tool Versions

- Python: [version]
- pip: [version from pip --version]
- Git: [version]
- pytest: [version from pip show pytest | grep Version]

## Repository State

- HEAD commit hash: [hash]
- HEAD commit message: [message]
- Branch: [branch name from git status]
- Working tree: [clean / dirty — explain if dirty]

## Directory Structure

[Paste ls output for root, labs/, labs/sample-data/, labs/templates/, modules/, tests/, tools/]

## Issues Found

[Any discrepancies, missing files, unexpected modifications — or "No issues found."]
```

### Step 13 — Write the remaining three evidence documents

Create each of the following from the data you recorded:

**`validator-output.md`** — Full validator output with date/time header.

**`sample-data-inventory.md`** — File listing from Step 10, plus a confirmation line: "All required files present: Yes/No. Git diff clean: Yes/No."

**`test-run-output.md`** — Full pytest output with date/time header and a one-paragraph summary of what the results mean.

### Step 14 — Final validation

Run:

```
python tools/validator.py --module 02
```

Confirm all four evidence files are detected.

---

## Evidence to Save

| File | Location | Required |
|---|---|---|
| `environment-verification.md` | `labs/evidence/02-environment-readiness/` | Yes |
| `validator-output.md` | `labs/evidence/02-environment-readiness/` | Yes |
| `sample-data-inventory.md` | `labs/evidence/02-environment-readiness/` | Yes |
| `test-run-output.md` | `labs/evidence/02-environment-readiness/` | Yes |

---

## Validation

A passing module 02 validator run confirms file presence. Strong evidence additionally includes:
- All tool versions explicitly stated.
- Full (not summarized) test output.
- Full (not summarized) validator output.
- Git diff result explicitly recorded.
- Any issues encountered noted with explanations.

---

## Cleanup

No cleanup required. All evidence is permanent.

---

## Production Translation

| Lab Step | Production Equivalent |
|---|---|
| Verify Python/Git versions | Confirm tooling versions match the team's standard; use a tool version lockfile if available |
| Run test suite | Run CI pipeline checks before beginning on-call shift handover |
| Run validator | Run pre-deployment health checks before applying changes |
| Inventory sample data | Confirm reference data (runbooks, config baselines) is present and unmodified before a change window |
| Git status and diff | Confirm working tree is clean before starting a deployment to avoid accidentally deploying uncommitted changes |
| Evidence documentation | Write the "state of the system" entry in your engineering journal at the start of an incident or change window |
