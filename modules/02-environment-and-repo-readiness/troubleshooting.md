# Module 02 Troubleshooting — Environment and Repo Readiness

---

## Issue 1 — pytest is not found

**Symptom:**

Running `python -m pytest tests/ -v` produces:

```
/usr/bin/python: No module named pytest
```

Or:

```
'pytest' is not recognized as an internal or external command
```

**Likely Cause:**

pytest is not installed in the Python environment currently active in your terminal. This is particularly common when using virtual environments where pytest was installed in the system environment but not in the active virtual environment, or vice versa.

**Inspection Step:**

Run `pip list` and look for `pytest` in the output. Run `which python` (Linux/macOS) or `where python` (Windows) to confirm which Python executable is being used. Check if a virtual environment is active by looking at your terminal prompt — an active virtual environment usually shows its name in parentheses.

**Fix:**

Install pytest in the currently active Python environment:

```
pip install pytest
```

If you are using a virtual environment and pytest should be installed there, activate the environment first:

```
source venv/bin/activate     # Linux/macOS
venv\Scripts\activate        # Windows
pip install pytest
```

**Prevention Note:**

If the repository includes a `requirements.txt` file, run `pip install -r requirements.txt` once after cloning. This installs all required packages in one step.

---

## Issue 2 — git diff shows unexpected modifications to labs/sample-data/ after cloning

**Symptom:**

On a fresh clone, `git diff labs/sample-data/` shows changes, or `git status` shows files in `labs/sample-data/` as modified, even though you have not touched them.

**Likely Cause:**

This is most commonly caused by Git line-ending configuration (`core.autocrlf`). On Windows, Git may convert LF line endings to CRLF when checking out files, and then show them as "modified" because they no longer match the stored LF versions. On other systems, the opposite can happen.

**Inspection Step:**

Run:
```
git config core.autocrlf
```

If this returns `true` (Windows) or `input` (Linux/macOS) and the sample data files were committed with the opposite line endings, Git will show them as modified.

**Fix:**

Add a `.gitattributes` file to the repository root specifying the expected line endings for each file type (if the repository does not already have one). Alternatively, configure your local Git to not convert line endings:

```
git config core.autocrlf false
```

Then restore the files:

```
git checkout labs/sample-data/
```

Re-run `git diff labs/sample-data/` to confirm the diff is now clean.

**Prevention Note:**

Repositories that are expected to work across Windows and Linux/macOS should include a `.gitattributes` file specifying `* text=auto` or per-extension rules. If you are the first learner to encounter this issue, report it to the capstone maintainer so the `.gitattributes` file can be added.

---

## Issue 3 — The validator fails with "Evidence directory not found"

**Symptom:**

```
Checking Module 02 evidence...
FAIL: labs/evidence/02-environment-readiness not found
```

**Likely Cause:**

You did not create the evidence directory before running the validator. The validator checks for the presence of module-specific evidence directories.

**Inspection Step:**

Run `ls labs/evidence/` and confirm the `02-environment-readiness` directory is present.

**Fix:**

Create the directory:

```
mkdir labs/evidence/02-environment-readiness
```

If the `labs/evidence/` parent directory itself does not exist:

```
mkdir -p labs/evidence/02-environment-readiness
```

Re-run the validator.

**Prevention Note:**

Creating the evidence directory is Step 1 of every module lab. Before running the validator at the end of any module, confirm the evidence directory exists and contains the expected files.

---

## Issue 4 — Python version is 3.7 or earlier

**Symptom:**

`python --version` returns `Python 3.7.x` or earlier. The validator fails with a syntax error or an import error referencing features not available in Python 3.7.

**Likely Cause:**

The system Python is an older version that does not support syntax features used in the validator or tests (for example, f-strings with `=`, walrus operator, or specific library features).

**Inspection Step:**

Run `python3 --version` to check if a newer version is available under the `python3` command. On some systems, `python` points to an old version and `python3` points to a newer one.

**Fix:**

If `python3` points to 3.8 or later, use `python3` instead of `python` throughout the capstone. For example:

```
python3 tools/validator.py
python3 -m pytest tests/ -v
```

If neither `python` nor `python3` is 3.8 or later, you must install a newer Python version. On Linux/macOS, use your system package manager (brew, apt, dnf). On Windows, download the installer from python.org.

**Prevention Note:**

Check your Python version as the very first step of Module 00. If it is below 3.8, resolve it before doing anything else. Discovering this issue in Module 04 is much more disruptive than discovering it in Module 00.

---

## Issue 5 — Tests fail with "FileNotFoundError" for a sample data file

**Symptom:**

```
FAILED tests/test_validator.py::test_sample_data_intact - FileNotFoundError:
[Errno 2] No such file or directory: 'labs/sample-data/services.csv'
```

**Likely Cause:**

A sample data file is missing from the repository. This can happen if the repository was cloned incompletely (for example, a network interruption during clone), if the file was accidentally deleted, or if the file was never committed to the repository.

**Inspection Step:**

Run `ls labs/sample-data/` and compare the output to the expected file list in the Module 02 lab (Step 10). Identify which file(s) are missing.

Run `git log --all -- labs/sample-data/<filename>` for the missing file. If it appears in the log, it was deleted. If it does not appear, it was never committed.

**Fix:**

If the file appears in git history (it was deleted):

```
git checkout HEAD -- labs/sample-data/<filename>
```

If the file never existed (a scaffold omission):

Report the missing file to the capstone maintainer. In the interim, note the missing file in your `sample-data-inventory.md` and mark that test as known-failing due to a scaffold issue. Do not proceed with any module that depends on the missing file until the file is restored.

**Prevention Note:**

Run `ls labs/sample-data/` as an explicit step at the beginning of Module 02, before running any tests. If any file is missing, resolve it before attempting to run tests that depend on it.
