# Agent Notes: Module 07 — Observability Review

These notes are for instructional designers, course maintainers, and automated agents that may extend or modify this module.

---

## How to Expand This Module

### Adding More Signal Types
The current module covers logs, metrics, and traces. A natural expansion is to add a fourth signal type: events (structured change events such as deployments, configuration changes, and scaling operations). Events add context to metric anomalies and are increasingly treated as a distinct observability pillar. If added, update the coverage matrix columns and the gap analysis framework.

### Adding Real Sample Data
The lab currently instructs learners to read synthetic data from `labs/sample-data/`. The sample data files (`logs.jsonl`, `metrics.csv`, `alerts.json`) need to be created and seeded with intentional gaps:
- `logs.jsonl`: Include structured log entries for SYN-SVC-001 through SYN-SVC-005, SYN-SVC-008. Omit SYN-SVC-006 entirely. Include some entries from SYN-SVC-007 with inconsistent format (some JSON, some plain text). This creates the Absent and Partial findings.
- `metrics.csv`: Include infrastructure metrics for all services but application-level metrics only for SYN-SVC-002, SYN-SVC-003, SYN-SVC-008. This creates the Partial findings for other services.
- `alerts.json`: Include 10–15 alerts. Include at least two with no owner, two with no runbook URL, one with condition `error_count > 0`, and one on CPU only. Include zero alerts for SYN-SVC-005 and SYN-SVC-006.

### Adding a Scoring Rubric
If this module is used in an assessed course, add a rubric to this directory at `rubric.md`. Suggested rubric dimensions: completeness of coverage matrix (all 8 services, no blanks), accuracy of gap identification (at least 3 gaps found), quality of alert analysis (finding condition quality issues, not just field presence), clarity of recommendations (specific, prioritized, with rationale), document professionalism (readable by non-technical stakeholder).

### Adding a Peer Review Exercise
After learners produce their `observability-review.md`, add a peer review step where learners exchange documents and evaluate each other against the Validation checklist in the lab. This builds critical reading skills and exposure to different approaches.

---

## What Not to Change

- **Service identifiers**: SYN-SVC-001 through SYN-SVC-008 are used across all modules. Do not change them or add new services without updating the dependency map (Module 03) and the final evidence packet template (Module 12).
- **Synthetic user identifiers**: `sre_oncall`, `platform_lead`, `security_reviewer`, `user_alpha`, `user_beta` are consistent across all modules. Do not introduce new user identifiers without reviewing all modules for consistency.
- **The evidence artifact name**: The file `observability-review.md` is referenced by name in Module 12's Final Evidence Packet. Renaming it will break the evidence checklist.
- **The four golden signals framing**: The lesson references latency, traffic, errors, and saturation as the four golden signals. This is a widely established framework. Do not replace it with a different framework without updating the quiz and solution files.
- **The distinction between symptom-based and cause-based alerting**: This is a core concept threaded through the lesson, lab, challenges, and quiz. It should be preserved in any revision.

---

## Quality Checklist

Before publishing or updating this module, verify:

- [ ] All eight services appear in every coverage matrix example (lesson, lab, solution).
- [ ] The sample data files referenced in the lab (`logs.jsonl`, `metrics.csv`, `alerts.json`) exist in `labs/sample-data/` with appropriate synthetic content.
- [ ] The evidence artifact name (`observability-review.md`) matches the reference in Module 12.
- [ ] All quiz questions have corresponding answer key entries with explanations.
- [ ] No real credentials, real hostnames (outside of `*.opsbridge.example.test`), or real cloud account IDs appear anywhere in the module.
- [ ] All challenge solutions are present and internally consistent with the lesson content.
- [ ] The troubleshooting guide covers mistakes that are likely based on the lab design (not hypothetical mistakes unrelated to the lab steps).
- [ ] The lesson.md is at least 300 lines.
- [ ] The lab.md is at least 150 lines.
- [ ] The quiz.md has at least 10 numbered questions with an answer key.

---

## Future Enhancement Ideas

1. **Observability-as-code exercise**: Add a stretch component where learners write alert rules in a common declarative format (e.g., YAML-style alert rule syntax) rather than just describing them in prose. This bridges conceptual understanding to practical implementation.

2. **Alert history analysis**: Add a synthetic `alert-history.csv` file with 30 days of alert firing data, including timestamps, resolution times, and whether the on-call took action. This enables the noise ratio calculation in the Advanced Challenge to be grounded in real data rather than hypothetical numbers.

3. **Dashboard screenshot interpretation**: Add synthetic dashboard screenshots (SVG or PNG mockups) showing intentionally bad dashboards (vanity metrics, missing p99 panels, wrong time ranges). Ask learners to critique the dashboard from the image. This adds a visual/practical dimension.

4. **Runbook quality review**: Add a `runbooks/` directory with synthetic runbook documents of varying quality. Ask learners to evaluate them as part of the observability review — completing the loop from alert to runbook to resolution.

5. **SLO integration**: Add a brief section connecting observability signals to SLO measurement. This foreshadows Module 08 and shows learners that metrics are the raw material from which SLIs are calculated. Avoid duplicating Module 08 content — keep this to one or two connecting sentences.

6. **Multi-environment gap comparison**: Extend the lab to compare observability coverage between a synthetic "production" environment and a synthetic "staging" environment. Staging often has weaker instrumentation, and identifying this gap is a real-world SRE task.
