# Incident Timeline Template

**Synthetic Data Notice:** All data in this template is synthetic. Services, actors, and timestamps reference the OpsBridge simulation platform and do not represent real infrastructure or real personnel.

---

## Purpose

Record the complete chronological sequence of an incident: every action taken, by whom, at what time, and from what information source. The incident timeline is the on-call handoff artifact: it allows an incoming engineer to understand the current state without asking the outgoing engineer to reconstruct the history verbally.

## When to Use This Template

- During an active incident (update the timeline in real time as events occur)
- Immediately after an incident, while events are fresh
- During postmortem preparation (the timeline is the foundation of the 5 Whys)

---

## Incident Metadata

| Field | Value |
|---|---|
| Incident ID | SYN-INC-001 |
| Title | opsbridge-api 503 errors — missing readiness probe in v2.4.1 deployment |
| Severity | SEV-2 |
| Started At | 2026-06-12T02:03:00Z |
| Mitigated At | 2026-06-12T02:39:00Z |
| Resolved At | 2026-06-12T02:45:00Z |
| Duration (minutes) | 42 (detection to resolved); 36 (mitigation window) |
| Incident Owner | sre_oncall |
| Reviewed By | platform_lead |

---

## Timeline

| Timestamp | Actor | Action | Source | Notes |
|---|---|---|---|---|
| 2026-06-12T01:48:00Z | platform_lead | Approved deployment of opsbridge-api v2.4.1 to production | Deployment approval log | Deployment included changes to authentication middleware. Readiness probe section was not present in the updated manifest; approval did not catch the omission. |
| 2026-06-12T01:52:00Z | CI/CD pipeline | Deployed opsbridge-api v2.4.1 to production namespace | Deployment log | All pods reported `Running` status. No readiness probe was configured; pods accepted traffic immediately on scheduling. |
| 2026-06-12T02:03:00Z | Monitoring system | Alert fired: opsbridge-api 503 error rate exceeded 40% threshold | Alert manager | Alert routed to sre_oncall PagerDuty rotation. |
| 2026-06-12T02:14:00Z | sre_oncall | Acknowledged alert | PagerDuty | 11-minute detection-to-acknowledgment gap. sre_oncall was asleep; woke to page. |
| 2026-06-12T02:17:00Z | sre_oncall | Checked opsbridge-api pod logs | kubectl logs | Error messages: `connection refused` on downstream health check endpoints. Pods reporting running but not healthy. |
| 2026-06-12T02:22:00Z | sre_oncall | Checked deployment manifest for opsbridge-api v2.4.1 | Git diff against v2.3.9 | Identified missing `readinessProbe` block in the container spec. Confirmed this was the cause of pods receiving traffic before they were ready. |
| 2026-06-12T02:31:00Z | sre_oncall | Root cause confirmed: missing readiness probe | Investigation notes | Decision: rollback to v2.3.9 rather than patch forward. Rationale: the root cause is a manifest issue, not a code bug. Rollback is the fastest safe path to restoration. |
| 2026-06-12T02:35:00Z | sre_oncall | Posted status update: root cause identified, rollback in progress | Status update SYN-INC-001-002 | Notified platform_lead via Slack. |
| 2026-06-12T02:38:00Z | sre_oncall | Executed rollback: `kubectl rollout undo deployment/opsbridge-api` | kubectl | Rollback initiated. New pods from v2.3.9 scheduling. |
| 2026-06-12T02:39:00Z | Monitoring system | Alert resolved: opsbridge-api 503 error rate below threshold | Alert manager | Error rate returned to <0.5%. Pods from v2.3.9 passing readiness checks. |
| 2026-06-12T02:45:00Z | sre_oncall | Incident resolved. Posted resolution status update. | Status update SYN-INC-001-003 | Confirmed all pod replicas healthy. Service operating within SLO parameters. |
| 2026-06-12T03:15:00Z | sre_oncall | Began postmortem draft | Postmortem doc | Initial 5 Whys analysis written while memory fresh. |

---

## Key Milestones

| Milestone | Time | Duration from Start |
|---|---|---|
| Incident started (first error) | 2026-06-12T02:03:00Z | 0 min |
| Alert fired | 2026-06-12T02:03:00Z | 0 min |
| Alert acknowledged | 2026-06-12T02:14:00Z | 11 min |
| Root cause identified | 2026-06-12T02:31:00Z | 28 min |
| Mitigation started (rollback executed) | 2026-06-12T02:38:00Z | 35 min |
| Mitigation complete (errors resolved) | 2026-06-12T02:39:00Z | 36 min |
| Incident resolved (confirmed stable) | 2026-06-12T02:45:00Z | 42 min |

---

## Customer Impact Summary

- **Who was affected:** All users making requests to opsbridge-api during the 36-minute window. Approximately 40% of API requests returned HTTP 503 errors.
- **What was affected:** All opsbridge-api endpoints, including authenticated data retrieval and write operations.
- **Severity of impact:** Users received errors with no workaround. No data was lost; no writes were partially committed.
- **Estimated impacted requests:** Based on synthetic traffic model, approximately 4,800 requests failed during the 36-minute window.

---

## Root Cause One-Liner

The opsbridge-api v2.4.1 deployment manifest was missing a `readinessProbe` configuration, causing Kubernetes to route production traffic to pods that were not yet ready to serve requests, resulting in a 41% HTTP 503 error rate for 36 minutes.

---

## Final Review Checklist

Before submitting this timeline:

- [ ] Every row has a timestamp in UTC ISO 8601 format
- [ ] Every row names the actor (person, system, or automated process)
- [ ] The action column describes what was done, not what was observed
- [ ] The source column identifies where the information came from
- [ ] Key milestones section is filled in with actual times
- [ ] Customer impact summary names who was affected and for how long
- [ ] Root cause one-liner is present and specific (not "there was an error")
- [ ] The timeline is written from contemporaneous notes or logs, not reconstructed from memory
- [ ] The file is saved to `labs/evidence/10-incident-timeline/`
