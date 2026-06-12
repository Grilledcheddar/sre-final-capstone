# Module 12 Agent Notes: Final Evidence Packet

These notes are for curriculum maintainers, instructors, and automated tutoring agents. They describe how to extend this module, what to preserve, and what quality signals to monitor.

---

## How to Expand This Module

**Peer review exercise.** Add a structured exercise where learners exchange evidence packets with a partner and critique each other's work using a provided rubric. The rubric should score: completeness (all 18 artifacts present), specificity (data cited by name and number, not described vaguely), consistency (no contradictions between artifacts), and navigability (can the reviewer find any artifact in under 30 seconds?). This exercise develops the review skills that SREs use in postmortem reviews and audit preparation.

**Mock reliability quarterly review simulation.** Add a role-play exercise where one learner plays the platform_lead asking questions and another plays the SRE presenting the evidence packet. Provide a script of 10 realistic platform_lead questions ("What is our current SLO compliance?", "What broke last month and why?", "What are our top three security risks?"). The SRE must answer each question by pointing to a specific artifact. This simulates the real-world pressure of defending evidence in a meeting.

**Automated quality scan.** Extend `capstoneops.py` to scan artifact content for quality signals: presence of timestamps, presence of named actors from the synthetic persona set, presence of at least one table with data rows, and absence of unfilled template fields like "FILL_IN_DATE" or "INSERT_OWNER_HERE." Surface warnings (not errors) for weak signals so learners see specific improvement targets, not just pass/fail.

---

## What Not to Change

**The 18 required artifact list.** This list maps directly to the 13 modules of the capstone. Adding or removing artifacts would break the module-to-artifact traceability that makes the evidence packet coherent. If new modules are added to the curriculum, new artifact slots should be added, not substituted.

**The definition of "strong" vs "weak" evidence.** Strong evidence is specific, dated, attributed, and assumption-explicit. Weak evidence is vague, generic, or template-derived without analysis. These definitions align with real SRE quality standards for postmortems and audit documentation. Softening or changing them would reduce the professional value of the capstone.

**The validator command interface.** Learners reference `python tools/validate_capstone.py` and `python tools/capstoneops.py evidence-packet` in their lab notes. Changing these commands would break documented instructions across multiple modules. If the validator is refactored, maintain backward-compatible CLI aliases.

---

## Quality Checklist

When reviewing a learner's completed module 12 work, verify the following:

- [ ] All 18 artifact files are present in `labs/evidence/` subdirectories
- [ ] No artifact file contains only template headers or is empty
- [ ] The `FINAL_EVIDENCE_PACKET_TEMPLATE.md` evidence table is filled in with honest status and quality ratings (not all "complete/strong" without justification)
- [ ] The executive summary is the last artifact written (its content should reference findings from other completed artifacts)
- [ ] All artifacts include a date and a named owner from the synthetic persona set
- [ ] Assumptions are stated in artifacts that make non-obvious choices (window length, pricing approximations, criticality tier assignments)
- [ ] Both validators exit without errors

---

## Future Enhancement Ideas

**Scoring rubric with weighted criteria.** Develop a rubric that assigns point values to each quality criterion per artifact. For example: completeness (artifact exists, 1 point), content (real data present, 2 points), specificity (named actors and timestamps, 2 points), assumptions stated (1 point), reviewer named (1 point). Maximum score of 7 per artifact, 126 total. Publish rubric benchmarks: 90–126 is portfolio-ready; 60–89 is adequate for learning purposes; below 60 needs rework.

**Portfolio presentation deck template.** Add a slide deck template (or Markdown slide equivalent) for learners who want to present their capstone in a portfolio review or job interview. Slides: platform overview (1 slide), key findings (3 slides — one per domain: reliability, security, cost), incident response story (1 slide), what I would do next (1 slide). Keeps the presentation to 6–8 slides and forces prioritization.

**5-minute video walkthrough prompt.** Add an optional challenge asking learners to record a 5-minute screen-share walkthrough of their evidence packet, explaining one artifact from each of the three main domains (reliability, security, cost). Provide a talk-track template. This develops the verbal communication skills that the module 13 interview prep module covers, but in a lower-stakes format.
