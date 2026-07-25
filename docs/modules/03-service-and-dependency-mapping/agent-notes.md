# Module 03 Agent Notes — Service and Dependency Mapping

These notes are for maintainers, instructors, and future contributors who need to update, extend, or quality-check this module. They are not part of the learner-facing content.

---

## How to Expand This Module

### Adding new services to the OpsBridge scenario

If you add a new service (SYN-SVC-009 or later) to `labs/sample-data/services.csv`, you must:
1. Add the corresponding rows to `labs/sample-data/dependencies.csv` reflecting that service's upstream and downstream relationships.
2. Update the shared failure domain count in `solution.md` if the new service creates a new high-blast-radius node.
3. Update the blast radius analysis examples in `solution.md` to reflect the new dependency graph.
4. Update the quiz (question 1's answer choices, question 3, and question 10's answer) if the new service changes the answer to any existing question.
5. Update `lesson.md` tier table if the new service's tier classification adds nuance to the tier definitions.

### Adding a new user journey

If you add a fourth user journey to the scenario, add it to:
1. `lesson.md` Capstone Context section (user journey table)
2. `lab.md` Step 3 (journey trace instructions)
3. `solution.md` Reasoning Path (correct journey trace)
4. `quiz.md` if a question references user journeys

Keep journey names consistent with the `user_journey` field in `services.csv`. The four fields used there are: `user-login`, `dashboard-load`, `alert-to-ticket`, and `observability`.

### Adding a new dependency type

The current dependency types are: `synchronous`, `async`, `data`, and `external`. If you add a new type, update:
1. The type definitions table in `lesson.md`
2. The notes in `lab.md` Step 2 where dependency types are introduced
3. The blast radius distinction in `troubleshooting.md` Problem 4 (which currently distinguishes only sync vs. async)

### Updating the validation tool output

If `tools/capstoneops.py dependencies` output changes (e.g., due to changes in the CSV data), update the lab's Step 8 with the new expected output. Learners compare the tool output to their manual analysis in their evidence documents; if the expected output changes, the comparison becomes misleading.

---

## What Not to Change

### The shared failure domain identities

The three shared failure domains — opsbridge-db (3 dependents), opsbridge-api (2 dependents), and log-ingestion (3 async dependents) — are the core learning targets of this module. The quiz, solution, and troubleshooting files all reference these specific services. Changing which service has the most dependents would require updating quiz questions 3 and 10, solution reasoning path steps 2 and 3, and all five troubleshooting entries.

### The sync vs. async distinction for log-ingestion

The intentional design of this module is that log-ingestion has the same raw dependent count as opsbridge-db (three each), but produces only degradation rather than hard failure because all its dependencies are async. This asymmetry is the key teaching point for Troubleshooting Problem 4 and quiz question 7. Do not change log-ingestion's dependency types from async to synchronous without revising the entire module's conclusions.

### The degraded status of SYN-SVC-004

`services.csv` shows SYN-SVC-004 (log-ingestion) with status `degraded`. This is the only degraded service and it is referenced in quiz question 6 and troubleshooting entries. It also connects to Module 07 (observability) and Module 09 (incident response), where log-ingestion's degradation is part of the scenario backstory for SYN-INC-001.

### The service IDs SYN-SVC-001 through SYN-SVC-008

These identifiers are used across all modules. Renaming or renumbering them in the CSV files would break all cross-module references. Do not change service IDs.

---

## Quality Checklist

Before publishing any update to this module, verify:

- [ ] `lab.md` has at least 8 numbered steps and a Production Translation section.
- [ ] `lab.md` Step 3 traces all three user journeys: user-login, dashboard-load, and alert-to-ticket.
- [ ] `lab.md` Step 4 correctly identifies all three shared failure domains.
- [ ] `challenge.md` has all four challenge levels (beginner, intermediate, advanced, stretch) with minimum acceptable answer criteria.
- [ ] `solution.md` names specific service IDs and dependency types from the actual CSV data — no generic descriptions.
- [ ] `solution.md` Reasoning Path counts match `services.csv` (3 tier-1, 4 tier-2, 1 tier-3; 5 owned by platform_lead, 3 by sre_oncall).
- [ ] `solution.md` dependency counts match `dependencies.csv` (12 rows; 6 sync, 6 async).
- [ ] `quiz.md` has exactly 10 numbered questions with a complete answer key.
- [ ] `quiz.md` answer key explains the reasoning behind each answer, not just the letter.
- [ ] `troubleshooting.md` has exactly 5 problems, each with Symptom, Likely Cause, Inspection Step, Fix, and Prevention.
- [ ] No real credentials, cloud account IDs, or real service endpoints appear anywhere.
- [ ] No TODO, TBD, placeholder, or lorem ipsum text appears anywhere.
- [ ] All SYN-* identifiers match those in the CSV source files.
- [ ] `lesson.md` has not been modified (it is the only pre-existing file in this module).

---

## Future Enhancement Ideas

### Idea 1 — Auto-generate the dependency map as a diagram

A future version of `tools/capstoneops.py` could output a Mermaid.js or Graphviz DOT file representing the dependency graph from `dependencies.csv`. Learners could compare their hand-drawn map to the generated diagram. This would add a visual verification step without requiring specialized graphing tools.

### Idea 2 — Introduce a circular dependency as a stretch finding

Adding a circular dependency to `dependencies.csv` (for example, between two lower-tier services) would create a stretch investigation task for advanced learners. The lesson already mentions circular dependencies as a risk; a concrete example in the data would make the warning tangible. The circular dependency should involve only tier-3 services to avoid breaking other modules' answers.

### Idea 3 — Add a fourth user journey: operator-reporting

Adding an `operator-reporting` journey that traces through reporting-pipeline → opsbridge-db → log-ingestion would give the tier-3 service (SYN-SVC-008) more coverage in the user journey analysis. Currently, reporting-pipeline appears in blast radius analysis but not in the user journey traces in a named journey, which makes it feel peripheral.

### Idea 4 — Cross-reference to Module 09 (Incident Response Drill)

Module 09 uses SYN-INC-001, which involves a cascading failure starting from a misconfigured API rollout. A future version of this module could explicitly note that the blast radius analysis produced here will be referenced in Module 09 for impact scoping. Adding a forward reference in the lab's Cleanup section or the lesson's Capstone Context would connect the modules more explicitly.

### Idea 5 — Ownership gap scenario

Currently all eight services have an owner assigned in `services.csv`. Adding one service with `owner` set to an empty string or `unassigned` would create a concrete ownership gap for learners to find and document. This gap finding connects to the lesson's Common Mistakes section about undocumented ownership. The missing-owner service should be a tier-2 or tier-3 service to keep the blast radius implications manageable.
