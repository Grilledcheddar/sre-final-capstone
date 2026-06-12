# Postmortem Template

**Synthetic Data Notice:** All data in this template is synthetic. Incidents, services, actors, and timestamps reference the OpsBridge simulation platform and do not represent real infrastructure or real personnel.

**Note on Blameless Culture:** A postmortem is not a document that assigns fault to individuals. It is a document that identifies systemic conditions that made a failure possible. Engineers make decisions based on the information and tools available to them at the time. The question this document answers is not "who made a mistake?" — it is "what conditions allowed this failure to occur, and what changes to systems or processes will prevent it from occurring again?"

---

## Incident Summary

| Field | Value |
|---|---|
| Incident ID | SYN-INC-001 |
| Title | opsbridge-api 503 errors — missing readiness probe in v2.4.1 deployment |
| Severity | SEV-2 |
| Incident Started | 2026-06-12T02:03:00Z |
| Incident Mitigated | 2026-06-12T02:39:00Z |
| Incident Resolved | 2026-06-12T02:45:00Z |
| Duration | 42 minutes (detection to resolved) |
| Postmortem Author | sre_oncall |
| Postmortem Date | 2026-06-12 |
| Reviewers | platform_lead, security_reviewer |

---

## Executive Summary

At 02:03 UTC on 2026-06-12, automated monitoring detected a 503 error rate of 41% on opsbridge-api following a production deployment of v2.4.1 at 01:52 UTC. The root cause was a missing `readinessProbe` configuration in the updated deployment manifest, which caused Kubernetes to route traffic to pods before they were ready to handle requests. The incident was mitigated at 02:39 UTC via rollback to v2.3.9, with full resolution confirmed at 02:45 UTC. One primary action item was produced: add readiness probe validation as a policy-enforced gate in the CI/CD pipeline.

---

## Timeline

| Timestamp | Event | Source |
|---|---|---|
| 2026-06-12T01:48:00Z | Deployment of opsbridge-api v2.4.1 approved by platform_lead | Deployment approval log |
| 2026-06-12T01:52:00Z | CI/CD pipeline deployed v2.4.1 to production. No readiness probe in manifest; pods began receiving traffic immediately on scheduling. | Deployment log |
| 2026-06-12T02:03:00Z | Alert fired: 503 error rate exceeded 40% threshold on opsbridge-api. Alert routed to sre_oncall. | Alert manager |
| 2026-06-12T02:14:00Z | sre_oncall acknowledged alert. | PagerDuty |
| 2026-06-12T02:17:00Z | sre_oncall checked pod logs. Found `connection refused` errors on health check endpoints. | kubectl logs |
| 2026-06-12T02:22:00Z | sre_oncall compared v2.4.1 manifest to v2.3.9 via git diff. Identified missing `readinessProbe` block. | Git diff |
| 2026-06-12T02:31:00Z | Root cause confirmed. Rollback decision made. | Investigation notes |
| 2026-06-12T02:38:00Z | Rollback executed: `kubectl rollout undo deployment/opsbridge-api`. | kubectl |
| 2026-06-12T02:39:00Z | 503 error rate returned below threshold. Pods from v2.3.9 healthy. | Alert manager |
| 2026-06-12T02:45:00Z | Incident resolved. All replicas healthy. | sre_oncall confirmation |

---

## Root Cause Analysis: 5 Whys

**Why 1: Why did users receive 503 errors?**
Kubernetes was routing production traffic to opsbridge-api pods that were not yet ready to handle requests.

**Why 2: Why were pods receiving traffic before they were ready?**
The opsbridge-api v2.4.1 deployment manifest did not include a `readinessProbe` configuration. Without a readiness probe, Kubernetes cannot determine whether a pod is ready to serve traffic and defaults to routing traffic as soon as the container starts.

**Why 3: Why was the readiness probe missing from the manifest?**
The v2.4.1 manifest was modified to update authentication middleware configuration. The engineer who made the change did not include the readiness probe block in the updated container spec, and no automated check validated its presence.

**Why 4: Why was there no automated check for readiness probe presence?**
The CI/CD pipeline did not include a deployment manifest validation step. Manifest correctness was reviewed manually as part of the deployment approval process, and the omission was not caught during that review.

**Why 5: Why did the manual approval review not catch the missing probe?**
The deployment approval checklist did not include a readiness probe requirement as an explicit line item. The reviewer approved the manifest based on the authentication middleware changes, which were the documented purpose of the deployment. The structural omission was outside the scope of what the reviewer was checking for.

---

## Contributing Factors

- No automated manifest validation in the CI/CD pipeline
- Deployment approval checklist did not include a readiness probe requirement
- The monitoring alert threshold was set at 40%, meaning the first 40% of errors passed silently before the alert fired — there was no early-warning signal at a lower threshold
- The 11-minute detection-to-acknowledgment gap reflects an on-call response time that could be improved by automated runbook execution for known failure signatures

---

## Customer Impact

- **Who was affected:** All users making requests to opsbridge-api during the 36-minute impact window
- **What was affected:** All API endpoints; approximately 40% of requests returned HTTP 503 errors
- **Duration:** 36 minutes (02:03 UTC to 02:39 UTC)
- **Data integrity:** No data loss; no partial writes; no corruption
- **Estimated failed requests:** Approximately 4,800 based on synthetic traffic model

---

## What Went Well

- The monitoring alert fired promptly when the error threshold was crossed
- sre_oncall identified the root cause (missing readiness probe) within 17 minutes of acknowledging the alert
- The rollback decision was made quickly and executed correctly
- A status update was posted before the rollback was complete, keeping stakeholders informed
- Postmortem was initiated within 30 minutes of resolution while events were fresh

---

## What Went Wrong

- The CI/CD pipeline had no automated validation for required manifest fields
- The deployment approval review did not catch the structural omission
- The early-warning threshold was too high (40%); a 5–10% error rate threshold would have provided earlier detection
- The 11-minute detection-to-acknowledgment gap indicates the on-call rotation was not actively monitoring at the time of deployment

---

## Action Items

| Action | Owner | Due Date | Status | Priority |
|---|---|---|---|---|
| Add readiness probe validation as a required gate in the CI/CD pipeline, enforced as policy-as-code (e.g., OPA/Gatekeeper admission webhook). Deployment manifests without a `readinessProbe` block must be rejected before reaching staging. | platform_lead | 2026-06-19 | Open | Critical |
| Update the deployment approval checklist to include an explicit readiness probe requirement as a line item. | sre_oncall | 2026-06-14 | Open | High |
| Lower the 503 error rate alert threshold from 40% to 5% for opsbridge-api. Add a warning-level alert at 2% for early detection. | sre_oncall | 2026-06-14 | Open | High |
| Review on-call rotation policy: during scheduled deployments, the on-call SRE should be actively monitoring for the 15 minutes following deployment completion. | platform_lead | 2026-06-19 | Open | Medium |
| Document rollback procedure for opsbridge-api in the service runbook, including the exact command, expected output, and confirmation step. | sre_oncall | 2026-06-16 | Open | Medium |

---

## Final Review Checklist

Before submitting this postmortem:

- [ ] Timeline is complete with timestamps, actors, events, and sources
- [ ] Root cause analysis uses the 5 Whys format and reaches a systemic cause (not "human error")
- [ ] Every action item has an owner, a due date, a status, and a priority
- [ ] What went well and what went wrong sections are honest and specific
- [ ] No individual is named in the "what went wrong" section in a blaming way
- [ ] Customer impact states duration, scope, and data integrity
- [ ] Postmortem is reviewed by at least one person other than the author
- [ ] The file is saved to `labs/evidence/12-postmortem/`
