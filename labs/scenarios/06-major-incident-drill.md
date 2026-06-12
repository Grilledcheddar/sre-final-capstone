# Scenario 06 — Major Incident Drill (Full Reconstruction)

**Scenario ID:** SYN-SCEN-006  
**Incident Reference:** SYN-INC-001  
**Estimated Time:** 90–120 minutes  
**Difficulty:** Advanced  
**Role Context:** You are the incident commander. SYN-INC-001 has been resolved. You are now responsible for the full incident documentation: timeline, status updates, and postmortem.

---

## Background

SYN-INC-001 (opsbridge-api rollout failure, 2026-05-14) has been resolved. The rollback completed at 04:09 UTC and the service returned to baseline error rates by 04:14 UTC. The incident lasted approximately 43 minutes from first customer impact to resolution.

This scenario asks you to reconstruct the incident in full and produce all three mandatory incident artifacts: a complete timeline, three status updates (initial, progress, and resolution), and a blameless postmortem. You must use only the evidence provided — do not invent details not present in the artifacts.

This exercise tests your ability to reconstruct what happened, communicate it during the incident as it evolves, and analyze it afterward in a way that leads to systemic improvement without assigning blame.

---

## Current State (Post-Incident)

- **Incident ID:** SYN-INC-001  
- **Title:** opsbridge-api 503 Spike Following v2.1.0 Deployment  
- **Severity:** SEV-2 (as classified by the first responder at 03:52 UTC)  
- **Detected:** 2026-05-14 03:47 UTC (user complaint)  
- **Acknowledged:** 2026-05-14 03:52 UTC (on-call SRE)  
- **Mitigated:** 2026-05-14 04:09 UTC (rollback completed)  
- **Resolved:** 2026-05-14 04:14 UTC (error rate at baseline)  
- **Incident commander:** on-call SRE  
- **Contributing engineers:** platform_lead, secondary_sre  
- **Postmortem due date:** 2026-05-21 (7 days post-resolution)  

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|---|---|---|
| Chat Transcript | `data/chat-transcript.md` | Incident Slack channel log, 03:31–04:30 UTC |
| Application Logs | `data/logs.jsonl` | Structured logs from opsbridge-api, 03:25–04:20 UTC |
| Metrics | `data/metrics.csv` | Full metrics time-series for incident window |
| Alerts Config | `data/alerts.json` | Alert rules active during incident |
| Incidents Log | `data/incidents.csv` | SYN-INC-001 header row with metadata |
| Kubernetes Objects | `data/k8s-objects.yaml` | Cluster state captured at 03:55 UTC |
| Tickets | `data/tickets.csv` | Linked change request SYN-CR-007 (the deployment) |

---

## Learner Task

1. Read all provided evidence. Build a complete picture of what happened from deployment start to incident resolution.
2. Produce a complete **Incident Timeline** using `labs/templates/INCIDENT_TIMELINE_TEMPLATE.md`. Every significant event must have a timestamp, actor, and source citation.
3. Write three **Status Updates** using `labs/templates/STATUS_UPDATE_TEMPLATE.md`:
   - **INITIAL update:** written as if at 03:52 UTC (acknowledgment)
   - **PROGRESS update:** written as if at 04:05 UTC (rollback in progress)
   - **RESOLUTION update:** written as if at 04:20 UTC (resolved)
4. Write a complete **Blameless Postmortem** using `labs/templates/POSTMORTEM_TEMPLATE.md`. The postmortem must include a 5 Whys analysis, contributing factors, what went well, what went wrong, and a table of action items with owners and due dates.
5. Evaluate whether the SEV-2 classification was correct. State your conclusion in the postmortem summary.

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Incident Timeline | `evidence/06-incident-timeline.md` | `INCIDENT_TIMELINE_TEMPLATE.md` |
| Status Updates (3) | `evidence/06-status-updates.md` | `STATUS_UPDATE_TEMPLATE.md` |
| Blameless Postmortem | `evidence/06-postmortem.md` | `POSTMORTEM_TEMPLATE.md` |

All three files must be complete. The postmortem action items table must have at least 4 rows, each with a real owner, due date, and clear action.

---

## Decision Required

**Was the severity correctly classified as SEV-2?**

State your conclusion in the postmortem summary section. Your answer must include:
- The criteria used to evaluate severity (from the severity definition policy)
- The actual customer impact during SYN-INC-001
- Whether SEV-2 was the correct classification or whether SEV-1 or SEV-3 would have been more appropriate
- The consequence of the classification (e.g., did SEV-2 trigger the right escalation path?)

---

## Hints

1. The incident timeline should be a factual record, not an analysis. Save your analysis for the postmortem. The timeline records what happened; the postmortem explains why.
2. Status updates are written for different audiences: the INITIAL update goes to stakeholders who want to know "is something wrong and who is working on it?"; the PROGRESS update tells them "what are you doing?"; the RESOLUTION update closes the loop with impact and next steps.
3. In a blameless postmortem, the 5 Whys should trace the cause chain to a systemic level — not stop at "the readiness probe was missing." Ask: why was it missing? Why wasn't it caught in review? Why wasn't there a policy requiring it?
4. "What went well" is not a formality. Identify real things that worked: the rollback executed cleanly, the secondary SRE joined quickly, the chat transcript shows clear communication. These are genuine strengths.
5. Action items must be specific and owned. "Improve our deployment process" is not an action item. "Add a CI lint rule that blocks deployments missing a readinessProbe on tier-1 services, owned by platform_lead, due 2026-06-07" is an action item.
6. For the severity question: SEV-2 typically means significant user impact, partial service degradation, with a responsible team actively working the issue. SEV-1 is reserved for complete service outage or major data loss. SEV-3 is minor impact with a known workaround. Apply the definition to the actual impact.

---

## Expected Reasoning Path

**Timeline construction:**
1. Anchor on the deployment event: `kubectl apply` at 03:31 UTC (from chat-transcript.md).
2. Track pod rollout: new pods created 03:31–03:38 UTC (from logs.jsonl pod start messages).
3. First error in logs: 03:32 UTC (from logs.jsonl, pod ID `api-7d9f-xxxx`).
4. Error rate climb: 03:32–03:45 UTC (from metrics.csv, 5xx rate column).
5. User complaint: 03:47 UTC (from chat-transcript.md, message from `user_charlie`).
6. On-call acknowledged: 03:52 UTC (from incidents.csv, acknowledged_at field).
7. Rollback initiated: 04:02 UTC (from chat-transcript.md, on_call_sre message).
8. Rollback completed: 04:09 UTC (from logs.jsonl, old pod replica set active).
9. Error rate at baseline: 04:14 UTC (from metrics.csv, 5xx rate < 0.5%).

**5 Whys:**
- Why did 40% of API requests return 503? Because traffic was routed to pods that were not ready to serve.
- Why were pods marked as ready before they were ready to serve? Because there was no readiness probe in the v2.1.0 deployment manifest.
- Why was the readiness probe missing from v2.1.0? Because it was accidentally removed during a manifest refactor in the v2.1.0 release branch.
- Why wasn't the removal caught before deployment? Because there was no CI check requiring readiness probes on production deployments, and the code reviewer did not notice the omission.
- Why was there no CI check? Because no policy existed requiring readiness probes, and the team had not yet standardized on a deployment manifest linting tool.

**Severity evaluation:**
- Impact: 40% of API requests failing for approximately 22 minutes (03:32–03:54, when partial recovery began as old pods continued serving some traffic). The executive dashboard was degraded. On-call alerting was delayed.
- SEV-2 criteria met: significant user impact, active response team, no complete outage (old pods served ~60% of traffic throughout).
- SEV-1 would require complete outage or data loss. Not met.
- SEV-3 would require minor/limited impact. 40% error rate for 22 minutes is not minor.
- Conclusion: SEV-2 was the correct classification.

---

## Solution Reference

**Action items (minimum required):**

| Action | Owner | Due Date | Status |
|---|---|---|---|
| Add CI lint rule: block deployment if no readinessProbe on tier-1 services | platform_lead | 2026-06-07 | Open |
| Lower alert-006 threshold to 5% / 2 min; add deployment-event notification | secondary_sre | 2026-06-07 | Open |
| Add readinessProbe to all existing tier-1 deployment manifests and PR-review them | platform_lead | 2026-06-14 | Open |
| Escalate SYN-TICK-022 (log-ingestion capacity) to resolve remaining budget risk | on_call_sre | 2026-06-03 | Open |
| Update deployment runbook to include readiness probe verification step | secondary_sre | 2026-06-14 | Open |

---

## Common Mistakes

- **Writing the timeline as an analysis.** The timeline records events. Causation and analysis belong in the postmortem.
- **Writing status updates in past tense as if summarizing after the fact.** Each status update should be written as if sent at the timestamp stated — present tense for current state, future tense for next steps.
- **Stopping the 5 Whys at the immediate cause.** "The readiness probe was missing" is Why #1, not the root cause. The root cause is the absence of a policy or automated check.
- **Making action items vague.** "Fix the deployment process" has no owner, no timeline, and no measurable completion criterion.
- **Not evaluating the severity question.** Skipping the severity review in the postmortem is one of the most common omissions.
- **Inventing evidence not in the artifacts.** The timeline must cite sources. If an event is not in the evidence, it should not appear in the timeline.

---

## Portfolio Artifact Produced

Completing this scenario produces three evidence files that demonstrate:
- Ability to reconstruct an incident timeline from multiple evidence sources
- Professional incident communication across the incident lifecycle (initial, progress, resolution)
- Blameless postmortem authorship with systemic root cause analysis
- Action item ownership and follow-through mindset

These artifacts are the most visible and interview-ready evidence in the entire capstone. They demonstrate the full incident management lifecycle in one complete exercise.

These artifacts map directly to the SRE competency: **"Manages incidents professionally and drives systemic improvement."**
