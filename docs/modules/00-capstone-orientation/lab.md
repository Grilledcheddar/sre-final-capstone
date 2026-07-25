# Module 00 Lab — Capstone Orientation Lab

## Goal

Set up your working environment, verify the repository is healthy, create your personal evidence folder, and produce your first three evidence documents. By the end of this lab you will have confirmed that your environment is ready and established the evidence-saving habits the rest of the capstone depends on.

---

## Prerequisites

- Git installed and accessible from the command line.
- A text editor capable of editing Markdown files.
- The `sre-final-capstone` repository cloned to your local machine.
- Read access to the `labs/sample-data/` directory.
- Write access to the `labs/evidence/` directory.

---

## Synthetic Data Notice

This lab does not use any sample data files from `labs/sample-data/`. It operates entirely on the repository structure itself. No credentials, cloud account IDs, or real system identifiers appear anywhere in this lab. All identifiers (SYN-SVC-*, SYN-INC-*, SYN-CHANGE-*, SYN-RISK-*) are synthetic and exist only within this capstone scenario.

---

## Step-by-Step Lab

### Step 1 — Confirm repository structure

Open a terminal and navigate to the root of the `sre-final-capstone` repository.

Run the following command to list the top-level structure:

```
ls -1
```

Expected output (order may vary):

```
docs
labs
modules
tests
tools
```

If any of these directories is missing, stop and consult the troubleshooting guide before continuing.

Record the exact output in your `environment-notes.md` (you will create that file in Step 4).

### Step 2 — Capture the current commit hash

Run:

```
git log --oneline -1
```

This gives you the short commit hash and commit message for the HEAD commit. Copy this output. You will include it in your `environment-notes.md`.

Example output (yours will differ):

```
a3f91bc Initial scaffold: modules 00-13, sample data, templates
```

### Step 3 — Run the validator

The validator lives in `tools/`. Run it from the repository root:

```
python tools/validator.py
```

If the validator exits with `ALL CHECKS PASSED`, proceed to Step 4.

If the validator reports failures, read each failure message carefully. Most failures at this stage indicate a missing directory or a Python version mismatch. Consult the troubleshooting guide for this module.

Record the validator output — including any warnings — in your `environment-notes.md`.

### Step 4 — Create your evidence folder for Module 00

Inside `labs/evidence/`, create a subdirectory named `00-orientation`:

```
mkdir labs/evidence/00-orientation
```

All evidence files for this module go inside that directory. Do not put evidence files anywhere else.

### Step 5 — Create environment-notes.md

Inside `labs/evidence/00-orientation/`, create the file `environment-notes.md`.

Write the following sections:

```markdown
# Environment Notes — Module 00

Date created: YYYY-MM-DD
Last updated: YYYY-MM-DD

## Local Environment

- Operating system:
- Python version:
- Git version:
- Text editor:

## Repository State

- Repository path:
- HEAD commit hash:
- HEAD commit message:

## Validator Output

Paste the full validator output here.

## Issues Encountered

List any issues you encountered during setup, and how you resolved them.
If no issues were encountered, write: "No issues encountered."
```

Fill in every field. Do not leave any field blank or write "N/A" without an explanation.

### Step 6 — Complete the orientation checklist

Locate the orientation checklist template at `labs/templates/orientation-checklist.md`.

Copy it into your evidence folder:

```
cp labs/templates/orientation-checklist.md labs/evidence/00-orientation/orientation-checklist.md
```

Open `labs/evidence/00-orientation/orientation-checklist.md` in your text editor.

Work through each item on the checklist. For each item:

- Change `[ ]` to `[x]` when you have completed it.
- If an item is blocked, change `[ ]` to `[!]` and add a note below the item explaining why it is blocked and what you tried.

Do not mark an item complete unless you have actually done it.

### Step 7 — Write your first evidence log entry

Create the file `labs/evidence/00-orientation/first-evidence-entry.md`.

Write the following:

```markdown
# First Evidence Log Entry

Module: 00-capstone-orientation
Date: YYYY-MM-DD
Author: [your name or handle]

## What I Did

Describe in your own words what you did in this lab session. Minimum three sentences.
Do not copy from the lesson or lab instructions. Write what you actually did,
what you found, and what you are uncertain about.

## What I Learned

Describe one concept from the lesson that was new to you, or that you understood
differently after reading it. Minimum two sentences.

## Outstanding Questions

List any questions you have after completing this lab. If you have no questions,
write at least one thing you want to verify or investigate in a later module.
```

Fill in every section. The reviewer will read this entry and use it to calibrate whether you engaged with the material or skimmed it.

### Step 8 — Verify your evidence folder

Run the following command to confirm the three files exist:

```
ls labs/evidence/00-orientation/
```

Expected output:

```
environment-notes.md
first-evidence-entry.md
orientation-checklist.md
```

If any file is missing, create it before continuing.

### Step 9 — Confirm sample data is accessible and untouched

Run:

```
ls labs/sample-data/
```

You should see several files including `services.csv`, `dependencies.csv`, and others. Do not open any of them in a write-capable editor. This step is only to confirm they are present.

Record the list of sample data files in your `environment-notes.md` under a new heading: `## Sample Data Files Present`.

---

## Evidence to Save

| File | Location | Required |
|---|---|---|
| `environment-notes.md` | `labs/evidence/00-orientation/` | Yes |
| `orientation-checklist.md` | `labs/evidence/00-orientation/` | Yes |
| `first-evidence-entry.md` | `labs/evidence/00-orientation/` | Yes |

---

## Validation

After completing all steps, run the validator again:

```
python tools/validator.py --module 00
```

The validator checks:

1. That `labs/evidence/00-orientation/` exists.
2. That the three required files exist inside it.
3. That none of the files in `labs/sample-data/` have been modified since the last known-good state.

A passing validator run does not guarantee your evidence is high quality. It only confirms the files exist and the sample data is intact.

---

## Cleanup

There is no cleanup required for this lab. Your evidence folder is permanent and will be referenced by later modules.

Do not delete any files from `labs/evidence/00-orientation/` after this lab. If you need to correct something, edit the file and note the correction with a date.

---

## Production Translation

In a real SRE onboarding, the equivalent of this lab would be:

1. **Repository confirmation** → Confirming you have access to the runbook repository, the infrastructure-as-code repository, and the incident management system.
2. **Validator run** → Running a smoke test or canary check to confirm your local tooling can talk to the systems you are responsible for.
3. **Evidence folder** → Creating your personal engineering journal or onboarding notes document, which you will maintain throughout your tenure.
4. **First evidence entry** → Writing your first runbook annotation, architecture question, or gap finding after your first system walkthrough.

The habit of capturing evidence at the start of every piece of work is not bureaucratic overhead. It is the foundation of credible on-call response, accurate post-mortems, and defensible change management.
