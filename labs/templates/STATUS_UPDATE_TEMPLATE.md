# Status Update Template

**Synthetic Data Notice:** All data in this template is synthetic. Incidents, services, and personnel reference the OpsBridge simulation platform and do not represent real infrastructure or real people.

---

## Purpose

Communicate incident state to stakeholders at defined intervals. Status updates reduce the volume of inbound "what is happening?" questions during an incident, which frees the responding engineer to focus on resolution rather than communication overhead.

## When to Use This Template

- Immediately when an incident is confirmed (initial update)
- Every 15–30 minutes during an active incident (progress update)
- When the incident is mitigated or resolved (resolution update)

Write updates in plain language. Avoid jargon that stakeholders outside the engineering team would not know. If a technical term is necessary, define it in one phrase.

---

## Sub-Template 1: Initial Update

Use this format when publishing the first status update for a new incident.

---

**INCIDENT STATUS: INITIAL UPDATE**

| Field | Value |
|---|---|
| Timestamp | 2026-06-12T02:16:00Z |
| Incident ID | SYN-INC-001 |
| Current Status | Investigating |

**Summary:** The opsbridge-api service is returning errors to a significant portion of users following a deployment at 01:52 UTC. We have acknowledged the alert and are currently investigating the cause.

**Impact:** Approximately 40% of API requests to opsbridge-api are failing with HTTP 503 errors. Users are unable to complete requests affected by these errors. Authentication and data retrieval operations are impacted.

**Next Update:** 2026-06-12T02:30:00Z or sooner if status changes.

**Incident Owner:** sre_oncall

---

## Sub-Template 2: Progress Update

Use this format for updates during the active investigation or mitigation phase.

---

**INCIDENT STATUS: PROGRESS UPDATE**

| Field | Value |
|---|---|
| Timestamp | 2026-06-12T02:35:00Z |
| Incident ID | SYN-INC-001 |
| Current Status | Mitigating |

**Summary of Progress:** Root cause identified. The v2.4.1 deployment of opsbridge-api was missing a health check configuration (readiness probe), causing the system to route traffic to servers that were not yet ready to handle requests. We are executing a rollback to the previous stable version (v2.3.9).

**Current Status:** Rollback in progress. Expect service restoration within 5 minutes.

**Remaining Work:** Rollback command has been issued. Monitoring pod health and error rates. Will confirm restoration once error rate returns to baseline.

**Estimated Resolution:** 2026-06-12T02:42:00Z

**Next Update:** 2026-06-12T02:42:00Z or sooner if service is restored.

**Incident Owner:** sre_oncall

---

## Sub-Template 3: Resolution Update

Use this format when the incident is mitigated or resolved and service has returned to normal.

---

**INCIDENT STATUS: RESOLVED**

| Field | Value |
|---|---|
| Timestamp | 2026-06-12T02:45:00Z |
| Incident ID | SYN-INC-001 |

**What Was Resolved:** opsbridge-api is restored. Error rates have returned to baseline (below 0.5%). All pod replicas are healthy and passing readiness checks under the v2.3.9 deployment.

**Root Cause (one sentence):** The v2.4.1 deployment manifest was missing a readiness probe configuration, causing Kubernetes to route production traffic to pods that were not yet ready to serve requests.

**Duration:** 42 minutes (first error detected at 02:03 UTC, resolved at 02:45 UTC). Service was impacted for 36 minutes of that window.

**Follow-Up Actions:** A postmortem will be completed within 48 hours. The primary action item is adding readiness probe validation as a required gate in the CI/CD deployment pipeline. Link to postmortem: `labs/evidence/12-postmortem/`.

---

## Final Review Checklist

Before submitting any status update:

- [ ] Timestamp is in UTC ISO 8601 format
- [ ] Incident ID is correct and consistent across all updates for this incident
- [ ] Summary uses plain language (no unexplained jargon)
- [ ] Impact statement names who is affected and what operations are impacted
- [ ] Current status uses one of the defined states: Investigating / Identified / Mitigating / Resolved
- [ ] Next update time is specified (except for resolution updates)
- [ ] Incident owner is named
- [ ] Resolution update includes: root cause one-liner, duration, and link to postmortem
- [ ] Files are saved to `labs/evidence/11-status-updates/`
