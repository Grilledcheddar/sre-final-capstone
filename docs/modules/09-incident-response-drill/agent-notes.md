# Agent Notes: Module 09 — Incident Response Drill

---

## How to Expand This Module

### Adding a Live Incident Simulation

The current module is document-based: learners reconstruct a past incident from static source files. A natural expansion is a live simulation track where learners receive a drip-fed `chat-transcript.md` — one message at a time, on a timer — and must write status updates and escalation messages in real time. This mirrors how real incidents unfold (information arrives incrementally; decisions must be made before the full picture is available) and is meaningfully different from the retrospective reconstruction exercise.

To implement this, create a `sim/` directory under `labs/09-incident-simulation/` with a script that reveals one transcript line every 90 seconds and prompts the learner to take an action (write a status update, make a severity call, decide whether to escalate). The simulation ends when the learner closes the incident. Their decisions and timestamps become the evidence artifact.

### Adding a Multi-Incident Scenario

SYN-INC-001 is a single-incident drill. Real SRE work involves concurrent incidents — a secondary alert fires while you are already managing the primary incident. An advanced expansion adds SYN-INC-004 (a separate, lower-severity alert during the SYN-INC-001 window) and asks learners to triage both simultaneously: decide which to handle personally, which to delegate, and how to communicate about both in parallel. This teaches prioritization under load, a skill not covered in the single-incident version.

### Adding a Retrospective Comparison

After learners complete the postmortem for SYN-INC-001, provide them with a "reference postmortem" written by a fictional senior SRE. Ask them to compare their postmortem to the reference on five dimensions: specificity of root cause, quality of action items, blamelessness, timeline accuracy, and detection analysis depth. This peer-review simulation builds the critical reading skill needed to review real postmortems and give useful feedback.

---

## Sample Data Requirements

The following files must be present in `labs/sample-data/` for this module to function as written. If any are missing, learners cannot complete the timeline reconstruction or cross-source verification steps.

**`incidents.csv`** — required columns:
- `incident_id`: string (e.g., `SYN-INC-001`)
- `service`: string (e.g., `SYN-SVC-002`)
- `start_time`: ISO 8601 timestamp (`2026-05-22T14:23:00Z`)
- `alert_time`: ISO 8601 timestamp (`2026-05-22T14:22:00Z`)
- `ack_time`: ISO 8601 timestamp (`2026-05-22T14:25:00Z`)
- `mitigation_time`: ISO 8601 timestamp (`2026-05-22T14:58:00Z`)
- `close_time`: ISO 8601 timestamp (`2026-05-22T15:10:00Z`)
- `severity`: string (`SEV-2`)
- `priority`: string (`P2`)
- `responders`: comma-separated string (`sre_oncall,platform_lead`)
- `root_cause_summary`: string
- `error_rate_peak`: float (`0.40`)

**`tickets.csv`** — required columns:
- `ticket_id`: string (e.g., `SYN-CHANGE-001`, `SYN-SUPPORT-001`)
- `type`: string (`change`, `support`, `incident`)
- `title`: string
- `created_time`: ISO 8601 timestamp
- `created_by`: string (e.g., `platform_lead`, `user_alpha`)
- `linked_incident`: string (e.g., `SYN-INC-001` or empty)
- `status`: string (`closed`, `open`)

**`chat-transcript.md`** — format requirements:
- Each message line: `[HH:MM UTC] username: message text`
- Must cover the full incident window from 14:22 to 15:12 UTC
- Must include `sre_oncall` and `platform_lead` messages at every key decision point
- `user_alpha` message at 14:26 must link to support ticket
- Rollback command (`kubectl rollout undo deployment/opsbridge-api`) must appear verbatim to support the timeline reconstruction

If `chat-transcript.md` uses a different timestamp format or omits key decision-point messages, learners will produce timelines with unresolvable gaps and incorrect MTTD calculations.

---

## What Not to Change

**SYN-INC-001 timestamps**: The timeline in `solution.md` (deployment at 14:15, alert at 14:22, ack at 14:25, root cause at 14:38, rollback at 14:41, baseline restored at 14:58, closed at 15:10) is referenced in Module 08's error budget calculation, Module 09's lesson and lab, and Module 12's evidence packet. Changing any of these timestamps requires updating all references across four modules.

**MTTD of 3 minutes**: This figure (14:22 alert to 14:25 ack) is used in the quiz, troubleshooting guide, and solution.md. If the alert or acknowledgment time changes, the MTTD changes and every reference must be updated.

**SEV-2 classification**: SYN-INC-001 is classified as SEV-2 throughout all module files. Changing this classification would require updating the challenge (which asks learners to defend it), the solution (which justifies it), the quiz (which asks about it), and the lesson (which uses the incident as a SEV-2 example).

**The 5 Whys chain**: The reference 5 Whys in `solution.md` ends at the systemic cause: "The deployment pipeline did not enforce required Kubernetes deployment fields." This specific endpoint is cross-referenced in the action items and the troubleshooting guide. If the causal chain is rewritten, the action items must also be updated to match.

**`opsbridge-api` version numbers**: v2.1.0 (the bad version), v2.0.9 (the rollback target in the lesson), and v2.1.1 (the fixed version) appear throughout. Note that the lesson uses v2.4.0/v2.4.1/v2.4.2 while the brief specifies v2.1.0/v2.1.1. Use the version numbering consistent with `incidents.csv` and `tickets.csv` as ground truth, and ensure the lesson, lab, and solution files all agree.

---

## Quality Checklist

- [ ] The reference timeline in `solution.md` is internally consistent with `incidents.csv` and `chat-transcript.md` timestamps.
- [ ] MTTD (3 minutes), total duration (47 minutes), and SLO budget consumed (18.8 minutes) are consistent across lesson, lab, solution, and quiz.
- [ ] The 5 Whys analysis in `solution.md` contains exactly 5 Why questions and ends at a systemic (not individual) cause.
- [ ] All three action items in `solution.md` have a named owner (`sre_oncall` or `platform_lead`), a specific due date (number of days), and a verifiable expected outcome.
- [ ] The quiz has exactly 10 numbered questions with a complete answer key.
- [ ] The troubleshooting guide has exactly 5 problems, each with Symptom, Likely Cause, Inspection Step, Fix, and Prevention sections.
- [ ] No real credentials, IP addresses, or non-synthetic hostnames appear in any file (only `opsbridge.example.test` and `api.opsbridge.example.test`).
- [ ] The postmortem format in `solution.md` matches the format specified in `lab.md` exactly.
- [ ] No individual is blamed in any file for the incident. All causal language points to systems and processes.
- [ ] The challenge file contains exactly four levels: Beginner, Intermediate, Advanced, and Stretch.
