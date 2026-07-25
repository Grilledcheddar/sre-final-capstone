# Module 02 Agent Notes — Environment and Repo Readiness

---

## How to Expand This Module

### Adding new required tools

If the capstone adds a new tooling dependency (for example, a linting tool or a diagram generator), add it to:
1. The tool verification steps in `lab.md` (Step 4).
2. The environment-verification template in `lab.md` (Step 12).
3. The troubleshooting entry for missing packages (Issue 1).
4. The `requirements.txt` in the repository root (if present).

### Adding new sample data files

When a new file is added to `labs/sample-data/`:
1. Update the expected file list in `lab.md` Step 10.
2. Update the solution annotated example for `sample-data-inventory.md`.
3. Confirm the new file does not accidentally contain real credentials or system identifiers.
4. Update the validator to include the new file in its integrity check.

### Adding cross-platform notes

The current lab uses `ls -lh` for file listing, which does not work on Windows without Git Bash or WSL. If expanding platform coverage, add explicit Windows equivalents for each command that differs between platforms.

---

## What Not to Change

### The "no commit to main" rule

The lab explicitly discourages learners from committing evidence files to the repository. This rule protects other learners from seeing each other's work mid-capstone. Do not add lab steps that involve `git add` or `git commit` for evidence files.

### The sample data integrity check

The validator's check on `labs/sample-data/` is a cornerstone of the entire capstone's reproducibility guarantee. If this check is weakened or removed, learners who accidentally modify sample data will not be detected.

### The distinction between evidence/ and other directories

The writable/read-only distinction is fundamental to the capstone design. Blurring it (for example, by telling learners they can also write to `labs/templates/`) would undermine the shared-environment guarantee.

---

## Quality Checklist

- [ ] Lesson covers all seven learning objectives.
- [ ] Mental model (laboratory analogy) is consistent throughout.
- [ ] Lab has at least 14 numbered steps.
- [ ] Lab includes both Linux/macOS and Windows-compatible command notes where commands differ.
- [ ] Lab has a Production Translation table.
- [ ] Solution includes annotated examples for at least two of the four required evidence files.
- [ ] Quiz has 12 questions with full answer key explanations.
- [ ] Troubleshooting has 5 entries with all five components each.
- [ ] No real credentials, paths, or system identifiers appear anywhere.

---

## Future Enhancement Ideas

### Idea 1 — Automated environment check on first run

A setup script (`tools/setup.py`) that runs all environment checks from the lab in one pass, prints a color-coded report, and writes the output to a dated file in `labs/evidence/02-environment-readiness/` automatically. This would reduce friction for learners who are not yet comfortable with command-line operations.

### Idea 2 — Cross-platform test matrix

Add explicit notes for learners on macOS, Windows (CMD), Windows (PowerShell), and Windows (WSL). The current instructions assume a Unix-like shell. A table showing command equivalents across platforms would reduce support burden.

### Idea 3 — Git pre-commit hook

A pre-commit hook that prevents accidental commits to `labs/sample-data/` or `modules/`. This is a guardrail that enforces the rule technically rather than relying on discipline alone.

### Idea 4 — Environment snapshot comparison

An enhancement where learners run the environment check at the start and end of the capstone, then produce a diff showing what changed. This demonstrates drift awareness — a key SRE skill — and makes for a strong portfolio artifact.
