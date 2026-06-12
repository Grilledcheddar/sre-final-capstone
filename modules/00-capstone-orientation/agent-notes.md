# Module 00 Agent Notes — Capstone Orientation

These notes are for maintainers, instructors, and future contributors who need to update, extend, or quality-check this module. They are not part of the learner-facing content.

---

## How to Expand This Module

### Adding a new checklist item to the orientation checklist

The orientation checklist template lives at `labs/templates/orientation-checklist.md`. Add new items at the end of the list to avoid breaking any learner progress tracking that depends on line numbers. If the validator checks for specific checklist items by text match, update `tools/validator.py` to include the new item text.

### Adding a new required evidence file for Module 00

If you add a required evidence file:
1. Add the filename to the `Evidence to Save` table in `lab.md`.
2. Add the filename to the `Evidence You Must Produce` section in `lesson.md`.
3. Add a validator check in `tools/validator.py` under the Module 00 section.
4. Add the creation steps to `lab.md` as a new numbered step.
5. Update `solution.md` to include an annotated example of the new file.

### Adding new quiz questions

Questions should be added at the end of the numbered list in `quiz.md`, and the answer key should be extended correspondingly. Do not renumber existing questions — existing learner answer documents may reference questions by number.

### Adding a new challenge level

If the capstone is extended to include a fifth challenge level (for example, "expert"), add it to `challenge.md` after the stretch challenge and add a corresponding note in the `lesson.md` Evidence section.

---

## What Not to Change

### The capstone scenario identifiers

The synthetic identifiers (SYN-SVC-001 through SYN-SVC-008, SYN-INC-001, SYN-CHANGE-001, SYN-RISK-001) and the synthetic user handles (user_alpha, user_beta, sre_oncall, platform_lead, security_reviewer) are used consistently across all 14 modules. Changing them in one module without changing them in all modules creates inconsistency that confuses learners.

### The directory structure expectations

The lab hard-codes the expected directory structure (`labs/evidence/`, `labs/sample-data/`, `labs/templates/`, `modules/`, `tools/`). Changing these paths requires updating every module's lab, the validator, and the templates directory. Coordinate any structural changes across the entire repository.

### The evidence quality standard

The distinction between claims and evidence, the requirement for specific language, and the prohibition on placeholder text are load-bearing for the portfolio defense rubric. Do not soften these requirements without also updating the portfolio defense rubric in Module 13.

---

## Quality Checklist

Before publishing any update to this module, verify:

- [ ] `lesson.md` is at least 300 lines and covers all nine sections listed in the heading structure.
- [ ] `lab.md` has at least nine numbered steps and a Production Translation section.
- [ ] `challenge.md` has all four challenge levels with clear minimum acceptable answer criteria.
- [ ] `solution.md` includes an annotated example for each required evidence file.
- [ ] `quiz.md` has exactly 12 questions (10 required minimum plus 2 added here) with an answer key that explains each answer, not just states it.
- [ ] `troubleshooting.md` has at least 5 entries, each with all five components (symptom, cause, inspection, fix, prevention).
- [ ] No real credentials, cloud account IDs, or real service endpoints appear anywhere.
- [ ] No TODO, TBD, placeholder, or lorem ipsum text appears anywhere.
- [ ] All SYN-* identifiers are used consistently with the capstone scenario definition.
- [ ] The Production Translation section in `lab.md` maps every lab step to a real-world SRE equivalent.

---

## Future Enhancement Ideas

### Idea 1 — Interactive validator feedback

The current validator reports pass/fail with minimal guidance. A future version could include specific remediation suggestions for each failure type, linked to the relevant troubleshooting entry.

### Idea 2 — Evidence quality rubric tool

A script that scans a learner's evidence file and flags common quality issues (no date, vague language patterns like "seems fine" or "looks good", files under a minimum word count) would reduce reviewer workload and give learners earlier feedback.

### Idea 3 — Video walkthrough companion

A short video walkthrough of the orientation lab would help learners who find the written instructions ambiguous. The video should use the same synthetic data and scenario, not any real infrastructure.

### Idea 4 — Cohort comparison artifact

In a group-learning context, sharing anonymized orientation checklist completion rates across a cohort at the end of Week 1 helps instructors identify learners who are blocked early. This requires a lightweight reporting mechanism that does not expose individual learner evidence files.

### Idea 5 — Expanded scenario backstory

The OpsBridge scenario currently has minimal backstory. Adding a fictional incident history (past incidents that shaped the current architecture), a fictional organizational chart (who owns what), and a fictional change freeze calendar would make later modules (especially 09 and 13) feel more realistic and connected.
