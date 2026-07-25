# Module 01 Agent Notes — System Architecture Review

---

## How to Expand This Module

### Adding new services to the OpsBridge scenario

If the capstone scenario is expanded to include additional synthetic services (SYN-SVC-009 and beyond), update:
1. The service table in `lesson.md` under Capstone Context.
2. The component inventory step in `lab.md` to list the new service IDs.
3. The solution annotated example rows to include the new services.
4. `docs/REFERENCE_ARCHITECTURE.md` (the primary source).
5. Corresponding sample data files in `labs/sample-data/` (services.csv, dependencies.csv).

Always update the source of truth (`REFERENCE_ARCHITECTURE.md`) first, then propagate changes to module files.

### Adding new user journeys

User journeys can be added to the Intermediate or Advanced challenge levels without changing the base lab. If adding a journey to the base lab, add it to the user journey template in `labs/templates/` and add the corresponding trace to the solution's annotated example section.

### Adding a diagramming tool exercise

An optional enhancement would be to have learners produce a visual diagram (using a text-based diagramming language like Mermaid) of the architecture rather than only writing prose. This would require adding a Mermaid diagram to the solution and confirming that the learner's text editor or rendering environment supports Mermaid.

---

## What Not to Change

### The trust boundary count

Three trust boundaries is the correct count for the current OpsBridge architecture. Adding or removing boundaries without updating the reference architecture, all three quiz questions that reference boundaries, and the solution's annotated example would create inconsistency.

### The tier definitions

Tier 1/2/3 definitions are used consistently across Modules 01, 03, 04, 08, and 09. Changing the definitions in this module's lesson without propagating the change will confuse learners who cross-reference modules.

### Component IDs

SYN-SVC-001 through SYN-SVC-008 are referenced in sample data files, the reference architecture, Module 09 (incident response), and the final portfolio template. Do not renumber them.

---

## Quality Checklist

- [ ] Lesson covers all seven learning objectives with specific OpsBridge examples.
- [ ] All eight services plus five infrastructure components are listed in the Capstone Context table.
- [ ] The mental model analogy (city) is consistent throughout the lesson.
- [ ] Lab has exactly nine numbered steps.
- [ ] Lab includes a Production Translation table.
- [ ] Solution includes annotated examples for the component inventory, user journey, trust boundary, and failure domain.
- [ ] Quiz has 12 questions (10 required + 2 added).
- [ ] All quiz answer key entries explain the reasoning, not just the correct letter.
- [ ] Troubleshooting has exactly 5 entries with all five components each.
- [ ] No real hostnames, IPs, credentials, or cloud account IDs appear anywhere.

---

## Future Enhancement Ideas

### Idea 1 — Automated architecture diff tool

A script that compares the learner's component inventory against the ground truth in `labs/sample-data/services.csv` and reports missing or misclassified components. This would give earlier feedback than the portfolio defense.

### Idea 2 — Mermaid diagram generation exercise

Add an optional lab step where learners produce a Mermaid sequence diagram for one of the user journeys. This builds a practical skill (diagramming) and produces a visual artifact that is easier to review than prose.

### Idea 3 — Architecture drift simulation

A scenario variant where the reference architecture document is intentionally slightly out of date (one service has been added, one dependency has changed) and learners must find the discrepancies by reading both the reference architecture and a secondary source (deployment config, service mesh config). This simulates the real-world experience of working with partially stale documentation.

### Idea 4 — Stakeholder-facing summary exercise

Add a challenge where the learner must convert their technical architecture review into a one-page non-technical summary for a fictional VP stakeholder. This builds the communication skill of translating technical risk into business language.
