# Worked Major Incident Packet — SYN-INC-001
# Document: WORKED_MAJOR_INCIDENT_PACKET.md
# Incident: SYN-INC-001
# Prepared by: sre_oncall
# Reviewed by: platform_lead
# Packet date: 2026-06-01
# Status: COMPLETE — RESOLVED — study example

---

## Incident Summary

| Field                | Value                                                              |
|----------------------|--------------------------------------------------------------------|
| Incident ID          | SYN-INC-001                                                        |
| Title                | opsbridge-api returning 503 — pods not ready at deploy             |
| Severity             | SEV-2                                                              |
| Status               | RESOLVED                                                           |
| Opened               | 2026-05-22 14:23 UTC                                               |
| Resolved             | 2026-05-22 15:13 UTC                                               |
| Total duration       | 50 minutes                                                         |
| User-visible impact  | All API operations returning 503 for approximately 18 minutes (14:23-14:41 UTC) |
| Services affected    | SYN-SVC-001 (opsbridge-api), cascading impact on SYN-SVC-004 (log-ingestion) |
| Root cause           | Readiness probe absent from deployment spec; new pods received traffic before startup complete |
| Responder            | sre_oncall                                                         |
| Incident commander   | platform_lead                                                      |

---

## Incident Timeline

### 2026-05-22 — All times UTC

**14:18** — platform_lead deploys opsbridge-api v2.1.4 via CI pipeline. Pipeline reports success.
Rolling update begins: 2 new pods start, 2 old pods terminate.

**14:21** — New pods (v2.1.4) enter Running state in Kubernetes. No readiness probe configured —
Kubernetes immediately adds pods to service endpoints. Traffic begins routing to new pods.

**14:22** — New pods' application startup not complete (database connection pool initialization
requires ~90 seconds). Pods receive HTTP traffic while still initializing.

**14:23** — First user reports: "Dashboard showing error." Alert fires:
`OpsBridgeAPIHighErrorRate` — error rate 94.3% over 1-minute window. Incident ticket SYN-INC-001
auto-created. sre_oncall receives PagerDuty page.

**14:25** — sre_oncall acknowledges PagerDuty. Navigates to metrics dashboard. Confirms error rate
is 94.3%. Checks pod status:
```
kubectl get pods -n ops-prod -l app=opsbridge-api
NAME                            READY   STATUS    RESTARTS
opsbridge-api-7d9f8c-xkp2n      1/1     Running   0
opsbridge-api-7d9f8c-m3vqt      1/1     Running   0
```
Pods show Running/Ready — this is misleading because no readiness probe exists. Kubernetes
reports Ready:1/1 when in fact the application is not ready.

**14:27** — sre_oncall checks application logs:
```
kubectl logs opsbridge-api-7d9f8c-xkp2n --tail=20
2026-05-22T14:21:47Z INFO  Starting opsbridge-api v2.1.4
2026-05-22T14:21:47Z INFO  Connecting to database...
2026-05-22T14:21:47Z INFO  Initializing connection pool (size: 20)
2026-05-22T14:22:14Z ERROR Request received before startup complete — DB pool not ready
2026-05-22T14:22:15Z ERROR Request received before startup complete — DB pool not ready
[... 847 more error lines ...]
```
Root cause identified: pods received traffic before DB connection pool initialization completed.

**14:28** — sre_oncall posts to #ops-incidents:
```
[INCIDENT SYN-INC-001] SEV-2 — opsbridge-api 503 errors. Root cause identified:
readiness probe absent, pods received traffic before startup. Evaluating options:
rollback vs. forward-fix with probe. Recommend rollback.
```

**14:29** — platform_lead joins #ops-incidents. Confirms rollback decision.

**14:30** — sre_oncall posts initial status update (see Status Updates section).

**14:31** — sre_oncall executes rollback:
```
kubectl rollout undo deployment/opsbridge-api -n ops-prod
> deployment.apps/opsbridge-api rolled back
```

**14:33** — Old pods (v2.1.3) become Ready. New pods (v2.1.4) terminate.
Error rate begins dropping.

**14:35** — Error rate drops below 1%. Health endpoint returns 200 with v2.1.3.
User-facing impact ends. sre_oncall updates incident ticket: "Service restored, monitoring."

**14:41** — Error rate drops to 0.03% — baseline. sre_oncall posts to #ops-incidents:
"Error rate at baseline. Service stable on v2.1.3. Monitoring for 30 minutes."

**14:45** — log-ingestion (SYN-SVC-004) event queue backlog observed: 14,200 events queued
during the incident period. Log-ingestion processing at 3,200 events/minute — backlog clears
within 4-5 minutes.

**14:50** — Log-ingestion backlog cleared. All incident-period events ingested.

**15:00** — sre_oncall posts progress status update (see Status Updates section).

**15:10** — 30-minute observation window complete. No new errors. Service fully stable.
platform_lead and sre_oncall confirm resolution.

**15:13** — Incident ticket SYN-INC-001 status updated to RESOLVED.

**15:15** — sre_oncall posts resolution status update (see Status Updates section).
Postmortem scheduled for 2026-05-24 at 15:00 UTC.

---

## Status Updates

### Initial Status — 14:30 UTC

```
[STATUS UPDATE — SYN-INC-001 — 14:30 UTC]
Severity: SEV-2
Status: ACTIVE INCIDENT — ROLLBACK IN PROGRESS

Impact: opsbridge-api returning 503 for all requests since 14:23 UTC (~7 minutes so far)
User impact: All dashboard, ticket, and API operations failing

Root cause: opsbridge-api v2.1.4 deployed at 14:18 UTC. Readiness probe absent from
deployment spec. New pods received traffic before database connection pool initialization
complete (~90 second startup). Result: 503s for all requests during startup window.

Action taken: Rollback to v2.1.3 initiated at 14:31 UTC.
ETA for resolution: 14:35 UTC (4 minutes)

Responder: sre_oncall
IC: platform_lead
Next update: 15:00 UTC or on status change
```

### Progress Update — 15:00 UTC

```
[STATUS UPDATE — SYN-INC-001 — 15:00 UTC]
Status: MONITORING — SERVICE RESTORED

Timeline:
  14:23 UTC — Incident opened
  14:31 UTC — Rollback initiated
  14:35 UTC — Error rate below 1%
  14:41 UTC — Error rate at baseline (0.03%)
  14:50 UTC — Log-ingestion backlog cleared

Current state: opsbridge-api v2.1.3 running, 0.03% error rate, health endpoint 200 OK
User impact: ENDED at 14:41 UTC (total user-visible impact: ~18 minutes)

Monitoring: 30-minute observation window in progress, ends 15:10 UTC
Postmortem: Scheduled 2026-05-24 15:00 UTC

Responder: sre_oncall
Next update: 15:15 UTC (expected resolution confirmation)
```

### Resolution Update — 15:15 UTC

```
[STATUS UPDATE — SYN-INC-001 — 15:15 UTC]
Status: RESOLVED

Incident SYN-INC-001 is resolved.

Duration: 14:23-15:13 UTC (50 minutes open; 18 minutes user-visible impact)
Resolution: Rollback to opsbridge-api v2.1.3 completed at 14:35 UTC.
30-minute observation window completed at 15:10 UTC with no new errors.

Root cause confirmed: Readiness probe absent from deployment spec.
Action items: Assigned. See postmortem.

Postmortem: 2026-05-24 15:00 UTC — all responders expected.
Follow-up: API redeployment with readiness probe to be scheduled after postmortem.

Incident commander: platform_lead
Responder: sre_oncall
```

---

## Blameless Postmortem

### Postmortem Principles

This postmortem is blameless. The goal is to understand the system conditions that allowed this
failure to occur, and to make changes so it cannot recur — not to assign fault to individuals.
The engineer who deployed v2.1.4 followed the existing process correctly. The process was
insufficient.

### 5 Whys Analysis

**The observable failure:** opsbridge-api returned 503 errors for 18 minutes on 2026-05-22.

---

**Why 1: Why did the API return 503 errors?**

Because pods received HTTP traffic before the application's database connection pool had
finished initializing. The application returned 503 for every request during this ~90-second
startup window.

*Evidence:* Application logs show "Request received before startup complete — DB pool not ready"
starting at 14:22:14 UTC, 27 seconds after pod start. DB pool initialization completed at
14:23:23 UTC — 96 seconds after pod start.

---

**Why 2: Why was traffic sent to pods before they were ready?**

Because the Kubernetes deployment spec for opsbridge-api had no readiness probe defined.
Kubernetes uses readiness probes to determine when a pod should receive traffic. Without a
readiness probe, Kubernetes assumes a pod is ready as soon as it enters Running state — which
occurred before the application was actually ready to serve requests.

*Evidence:* `kubectl get deployment opsbridge-api -n ops-prod -o yaml | grep -A5 readinessProbe`
returns no output — no readiness probe was defined in the v2.1.4 deployment spec.

---

**Why 3: Why was the readiness probe absent from the deployment spec?**

Because the readiness probe was not required by the deployment template used by the engineering
team. The opsbridge-api deployment spec was created from a team-maintained template
(`infra/templates/deployment-template.yaml`) that does not include a readiness probe definition.

*Evidence:* `infra/templates/deployment-template.yaml` reviewed — no `readinessProbe` field.
Template last updated 2026-01-15. Six deployments have been made from this template since then,
none with readiness probes.

---

**Why 4: Why did the deployment template not require a readiness probe?**

Because there was no requirement in the template itself or in the deployment process that
enforced probe configuration. The template is advisory — engineers can use it as a starting
point but there is no validation that enforces the resulting deployment YAML has required fields
before it is applied to production.

*Evidence:* CI pipeline review shows no linting step for deployment manifests. The pipeline
runs: build → test → push image → apply manifest. No step validates the manifest against a
required-fields schema.

---

**Why 5: Why was there no validation step in the deployment pipeline?**

Because the deployment process did not include a pre-deploy gate for Kubernetes deployment
manifest quality. The team has never had a manifest linting requirement. There is no deployment
checklist that includes probe verification.

*Evidence:* CI pipeline definition at `.github/workflows/deploy.yaml` reviewed — no manifest
linting step exists. Deployment process documentation at `docs/runbooks/deploy-guide.md`
reviewed — no pre-deploy checklist referenced.

---

### System Factors Contributing to the Incident

1. **Template does not enforce required fields:** The deployment template is a guide, not a
   validated schema. Engineers can omit critical fields without any automated warning.

2. **No manifest linting in CI:** The CI pipeline does not check Kubernetes manifests for
   correctness or required configurations before deployment.

3. **No pre-deploy checklist:** There is no formal checklist step in the deployment process that
   requires an engineer to verify readiness probe configuration before deploying to production.

4. **Alert gap:** The error rate alert (which did fire) is a detection control, not a prevention
   control. There was no prevention control that would have stopped the deployment from occurring.

5. **Kubernetes default behavior obscures the issue:** Without a readiness probe, Kubernetes
   reports pods as Ready:1/1 when they are not application-ready. This misled the initial
   investigation (see 14:25 timeline entry).

---

## Action Items

| ID  | Action                                                        | Owner        | Due Date   | Priority |
|-----|---------------------------------------------------------------|--------------|------------|----------|
| AI-1 | Add readiness probe requirement to deployment template       | platform_lead | 2026-06-05 | P1       |
| AI-2 | Add manifest linting step to CI pipeline (kubeconform or conftest) | sre_oncall | 2026-06-12 | P1     |
| AI-3 | Create pre-deploy checklist with probe check as required step | platform_lead | 2026-06-10 | P1      |
| AI-4 | Re-deploy opsbridge-api v2.1.4 with readiness probe added    | platform_lead | 2026-06-07 | P2       |
| AI-5 | Add burn rate alert for API to detect issues earlier (5-min vs. 1-min window) | sre_oncall | 2026-06-12 | P2 |

**Action item tracking:** All AIs tracked in issue tracker under milestone SYN-INC-001-Followup.
Review status at 2026-06-14 team sync.

---

## Evidence Quality Assessment

### What WEAK Incident Evidence Looks Like

**Weak timeline:**
> "Around 2pm the API went down. We rolled back and it got better. Should be fine now."

Problems:
- No timestamps — impossible to reconstruct duration or responder response time
- "Around 2pm" — imprecise, not auditable
- No description of actions taken
- No confirmation of resolution criteria met
- "Should be fine" — not a validated statement

**Weak root cause (blame-focused):**
> "The developer who deployed v2.1.4 forgot to add a readiness probe. They need to be more
> careful in the future."

Problems:
- Assigns blame to an individual for a system failure
- Does not identify the system conditions that allowed the mistake (no template requirement,
  no CI validation, no checklist)
- Produces no actionable system improvements
- An engineer reading this postmortem learns to be scared of deploying, not to be confident
  that the process has been improved
- Does not prevent recurrence — the next deployment from the same template will have the
  same risk

### What STRONG Incident Evidence Looks Like

This document. Specifically:
- Precise timestamps to the minute throughout the timeline
- Exact commands run and their output
- Root cause traced through 5 Whys to the system-level conditions
- Action items address system conditions, not individual behavior
- Blameless framing maintained — "the process was insufficient, not the person"
- Resolution criteria explicitly verified (error rate, health check, observation window)
- Evidence cited for every claim in the 5 Whys analysis

---

## Validation Checklist

- [x] Incident summary complete with all metadata fields
- [x] Timeline precise to the minute, spans full incident duration
- [x] 3 status updates written (initial, progress, resolution)
- [x] 5 Whys completed with evidence citation at each step
- [x] Root cause identifies system condition (not individual blame)
- [x] 5 action items with owner, due date, and priority
- [x] Weak vs. strong evidence explicitly contrasted
- [x] Blameless framing maintained throughout
