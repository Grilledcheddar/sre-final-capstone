# Module 00 Troubleshooting — Capstone Orientation

Each entry describes a realistic problem a learner might encounter during the Module 00 lab, what it looks like, why it happens, how to diagnose it, and how to fix it.

---

## Issue 1 — Validator fails with "ModuleNotFoundError"

**Symptom:**

Running `python tools/validator.py` produces output like:

```
Traceback (most recent call last):
  File "tools/validator.py", line 4, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
```

**Likely Cause:**

The Python environment you are using does not have the required dependencies installed. The validator requires certain Python packages that are not part of the standard library.

**Inspection Step:**

Run `python --version` and confirm you are using Python 3.8 or later. Then run `pip list` and check whether the missing package appears in the output.

**Fix:**

Install the missing package:

```
pip install pyyaml
```

If you are working in a virtual environment, make sure the virtual environment is activated before running both `pip install` and `python tools/validator.py`. Running `pip install` in a global Python context and then activating a virtual environment will not make the package available inside the virtual environment.

**Prevention Note:**

Check whether the repository has a `requirements.txt` file. If it does, run `pip install -r requirements.txt` once before attempting to run any tool in the repository.

---

## Issue 2 — Validator fails with "Sample data integrity check failed"

**Symptom:**

The validator outputs something like:

```
Checking sample data integrity...
FAIL: labs/sample-data/services.csv does not match expected checksum.
Expected: 9a3b1f... Got: d72e0c...
```

**Likely Cause:**

A file in `labs/sample-data/` has been modified. This can happen accidentally if you opened a file in an editor that automatically saves on close, or if you ran a command that wrote to the file.

**Inspection Step:**

Run `git diff labs/sample-data/` to see what has changed. The diff output will show exactly which lines were modified.

**Fix:**

Restore the original file using Git:

```
git checkout labs/sample-data/<filename>
```

Replace `<filename>` with the specific file that was modified. If multiple files were modified:

```
git checkout labs/sample-data/
```

Run the validator again to confirm the checksum passes.

**Prevention Note:**

Open sample data files in a read-only mode if your editor supports it, or view them using a command like `cat` or a viewer rather than a full editor. Never run a command that writes to `labs/sample-data/` unless the lab explicitly instructs you to (which it will never do).

---

## Issue 3 — Evidence directory is not writable

**Symptom:**

Attempting to create a file in `labs/evidence/` produces a permission error:

```
mkdir: cannot create directory 'labs/evidence/00-orientation': Permission denied
```

**Likely Cause:**

The repository was cloned by a different user account, or the `labs/evidence/` directory was created with restrictive permissions.

**Inspection Step:**

Run `ls -la labs/` (on Linux/macOS) or `Get-Acl labs\evidence` (on Windows) to see the current owner and permissions on the `labs/evidence/` directory.

**Fix:**

On Linux/macOS, change the ownership or permissions:

```
chmod u+w labs/evidence
```

Or, if the directory is owned by a different user, run:

```
sudo chown $(whoami) labs/evidence
```

On Windows, right-click the `labs\evidence` folder, choose Properties, go to the Security tab, and confirm your user account has Write permission.

**Prevention Note:**

After cloning a repository, verify that you have write access to the directories you are expected to write to before beginning any lab. This is analogous to confirming write access to a log directory or a deployment directory before starting a deployment process.

---

## Issue 4 — Git is not initialized or HEAD commit hash is unavailable

**Symptom:**

Running `git log --oneline -1` produces:

```
fatal: not a git repository (or any of the parent directories): .git
```

**Likely Cause:**

You either downloaded the repository as a zip archive instead of cloning it with Git, or you are running the command from outside the repository root directory.

**Inspection Step:**

Run `ls -a` (Linux/macOS) or `dir /a` (Windows) in your current directory and look for a `.git` folder. If it is absent, you are either in the wrong directory or the repository was not cloned.

**Fix:**

If you are in the wrong directory, navigate to the repository root. If the repository was downloaded as a zip, delete it and clone it properly:

```
git clone <repository-url>
cd sre-final-capstone
git log --oneline -1
```

If cloning is not available (for example, in an air-gapped environment), initialize git manually:

```
git init
git add .
git commit -m "Initial import from zip"
```

Then re-run the validator to confirm the state is correct.

**Prevention Note:**

Always clone repositories rather than downloading zips. Cloning preserves the git history, which is used by the validator and by several labs that check change history. A repository without git history is not fully usable for this capstone.

---

## Issue 5 — Orientation checklist template is missing

**Symptom:**

Running `ls labs/templates/` does not show `orientation-checklist.md`, and attempting to copy it fails:

```
cp: labs/templates/orientation-checklist.md: No such file or directory
```

**Likely Cause:**

The template file was either not included in the repository scaffold or was accidentally deleted.

**Inspection Step:**

Run `git log --all -- labs/templates/orientation-checklist.md` to check whether the file ever existed in the repository. If it appears in the log, it was deleted. If it does not appear, it was never added.

**Fix:**

If the file was deleted, restore it:

```
git checkout HEAD -- labs/templates/orientation-checklist.md
```

If the file never existed (perhaps you are working from an early version of the scaffold), create a minimal version manually in `labs/templates/orientation-checklist.md` with the following content:

```markdown
# Orientation Checklist

- [ ] Read the Module 00 lesson
- [ ] Confirmed repository directory structure
- [ ] Ran the validator and noted output
- [ ] Created labs/evidence/00-orientation/ directory
- [ ] Created environment-notes.md with all fields filled
- [ ] Completed and filed orientation-checklist.md
- [ ] Created first-evidence-entry.md in own words
- [ ] Verified labs/sample-data/ is accessible and unmodified
- [ ] Confirmed all three required evidence files are present
```

Note in your evidence that you created the template manually and state the date.

**Prevention Note:**

If you discover that a template or source file is missing, always check git history before recreating it. Recreating a file from memory risks introducing discrepancies from the intended version. Also report the missing file to the capstone maintainer so it can be restored in the source repository.
