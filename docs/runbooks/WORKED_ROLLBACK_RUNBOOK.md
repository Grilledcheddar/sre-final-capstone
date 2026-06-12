# Worked Rollback Runbook — opsbridge-api
# Document: WORKED_ROLLBACK_RUNBOOK.md
# Service: SYN-SVC-001 (opsbridge-api)
# Prepared by: sre_oncall
# Last validated: 2026-06-01
# Status: COMPLETE — study example

---

## Runbook Metadata

| Field              | Value                                      |
|--------------------|--------------------------------------------|
| Service            | opsbridge-api (SYN-SVC-001)                |
| Namespace          | ops-prod                                   |
| Owner              | sre_oncall                                 |
| Escalation contact | platform_lead                              |
| Incident reference | SYN-INC-001                                |
| Rollback risk      | Brief pod restart — 30-90 second disruption during rollout |
| Estimated time     | 2-5 minutes end-to-end                     |
| Trigger condition  | Error rate > 1% sustained for 5 minutes OR P1/P2 incident declared |

---

## When to Use This Runbook

Use this runbook when:
- A new deployment of opsbridge-api has caused elevated error rates, 503s, or user-visible failures
- An incident ticket (SEV-1 or SEV-2) has been declared for opsbridge-api
- The on-call engineer has determined that rollback is faster than forward-fix

Do NOT use this runbook if:
- The issue is a database schema migration (rollback may leave DB in inconsistent state — escalate to platform_lead)
- The deployment has been running for more than 2 hours and users are not experiencing active issues

---

## Step 1 — Confirm Incident Ticket is Open and SEV-2

**Why:** Rollback is a service-affecting action. It must be tied to an open incident for audit trail.

**Action:**
1. Navigate to the incident management system and confirm ticket SYN-INC-001 is open
2. Confirm the severity is SEV-2 (or higher — SEV-1 also applies)
3. Confirm you are listed as the assigned responder

**Evidence to capture:**
```
Incident: SYN-INC-001
Title: opsbridge-api returning 503 — elevated error rate
Severity: SEV-2
Status: OPEN
Assigned: sre_oncall
Opened: 2026-05-22 14:23 UTC
```

**Validation:** If the ticket is not open or severity is wrong, do not proceed — open or update the
ticket first. A rollback without an incident ticket creates an untracked production change.

**What a weak step looks like:** "Check if there's an incident." — No verification of SEV, no ticket
reference, no instruction on what to do if ticket is missing.

---

## Step 2 — Notify Stakeholders in #ops-incidents

**Why:** Rollback causes a brief disruption. Stakeholders need advance notice, not a surprise outage.

**Action:**
Post the following message to the #ops-incidents Slack channel (synthetic):

```
[ROLLBACK INITIATED] opsbridge-api — SYN-INC-001
Time: 2026-05-22 14:28 UTC
Responder: sre_oncall
Action: Rolling back opsbridge-api to previous stable version
Expected disruption: 30-90 seconds of pod restarts
Status updates: every 5 minutes in this thread
Escalation: platform_lead (@platform_lead paged)
```

**Validation:** Confirm message posted. If Slack is unavailable, send email to the ops-incidents
distribution list and note this in the incident ticket.

---

## Step 3 — Execute Rollback

**Why:** `kubectl rollout undo` instructs Kubernetes to replace the current ReplicaSet with the
previously deployed ReplicaSet. This is non-destructive — the previous version's container image
and configuration are already present in the cluster history.

**Command:**
```bash
kubectl rollout undo deployment/opsbridge-api -n ops-prod
```

**What this does:**
- Kubernetes identifies the previous ReplicaSet for `opsbridge-api` in the `ops-prod` namespace
- It scales up the previous ReplicaSet (old pods start)
- It scales down the current ReplicaSet (new pods terminate) using rolling strategy
- The rollout respects `maxUnavailable` and `maxSurge` settings in the deployment spec

**Expected output:**
```
deployment.apps/opsbridge-api rolled back
```

**If this fails:**
- `Error: no rollout history found` — the deployment has never been updated; check that the
  deployment name and namespace are correct
- `Error: forbidden` — your kubeconfig does not have rollout permissions; escalate to platform_lead
- `Error: context deadline exceeded` — cluster connectivity issue; do not retry blindly; check
  cluster health first

**Rollback risk detail:**
During the rollout, pods from the new version terminate and pods from the old version start.
If `maxUnavailable=1`, there may be a 30-90 second window where the service has reduced capacity.
If readiness probes are absent (as in the SYN-INC-001 scenario), pods may serve traffic before
they are ready — this is the exact failure mode that caused the incident. After rollback, confirm
the old version has proper readiness probe configuration before treating the service as stable.

---

## Step 4 — Verify Rollout Completion

**Why:** The rollout undo command initiates the rollback but does not wait for it to complete.
You must confirm all pods are running on the previous version before proceeding.

**Command:**
```bash
kubectl rollout status deployment/opsbridge-api -n ops-prod
```

**Expected output:**
```
Waiting for deployment "opsbridge-api" rollout to finish: 1 out of 2 new replicas have been updated...
Waiting for deployment "opsbridge-api" rollout to finish: 2 of 2 updated replicas are available...
deployment "opsbridge-api" successfully rolled out
```

**Supplementary check — confirm image version:**
```bash
kubectl get deployment opsbridge-api -n ops-prod -o jsonpath='{.spec.template.spec.containers[0].image}'
```

**Expected output:** The previous image tag, e.g., `registry.opsbridge.example.test/opsbridge-api:v2.1.3`
(not the version that caused the incident, e.g., `v2.1.4`)

**If rollout does not complete within 5 minutes:** escalate to platform_lead. Do not cancel the
rollout without understanding why it is stalled — a stalled rollout may indicate a node pressure
issue or image pull failure.

---

## Step 5 — Verify Health Endpoint

**Why:** A completed rollout does not guarantee the service is responding correctly. The health
endpoint provides a quick application-level confirmation.

**Command:**
```bash
curl -s -o /dev/null -w "%{http_code}" https://api.opsbridge.example.test/api/health
```

**Expected output:**
```
200
```

**Full health response (for detailed check):**
```bash
curl -s https://api.opsbridge.example.test/api/health | jq .
```

**Expected JSON response:**
```json
{
  "status": "ok",
  "service": "opsbridge-api",
  "version": "v2.1.3",
  "db_connected": true,
  "uptime_seconds": 47
}
```

**Validation criteria:**
- HTTP status: 200
- `status` field: "ok"
- `db_connected`: true
- Version matches the rolled-back version (not the incident version)

**If health check returns non-200:** Do not declare resolution. Check pod logs:
```bash
kubectl logs -l app=opsbridge-api -n ops-prod --tail=50
```
Escalate to platform_lead if logs show database connection errors or panic-level messages.

---

## Step 6 — Verify Error Rate Drops Below 0.1%

**Why:** The health endpoint checks one pod's self-report. Error rate in the metrics system shows
aggregate user-facing error rate across all traffic.

**Action:**
1. Navigate to the metrics dashboard at `https://metrics.opsbridge.example.test/d/api-overview`
2. Check the panel "API Error Rate (5m)" for `opsbridge-api`
3. Confirm the rate has dropped below 0.1% and is trending downward

**PromQL query (for manual verification):**
```promql
sum(rate(http_requests_total{service="opsbridge-api",status=~"5.."}[5m]))
/
sum(rate(http_requests_total{service="opsbridge-api"}[5m]))
```

**Expected result:** Value < 0.001 (0.1%)

**Evidence to capture:** Screenshot or query result with timestamp. Paste into incident ticket.

**If error rate is still elevated after 3 minutes:**
- Check if there is a second service contributing errors (alert-manager, auth-service)
- Check if there is a CDN caching error responses
- Escalate to platform_lead if error rate does not drop within 5 minutes of rollout completion

---

## Step 7 — Update Incident Ticket

**Why:** The incident ticket is the authoritative audit record. Update it at every significant
state change.

**Action:**
Update SYN-INC-001 with:
```
14:33 UTC — Rollback of opsbridge-api to v2.1.3 completed successfully.
Rollout status: succeeded. Health endpoint: 200 OK, db_connected: true.
Error rate: 0.04% (below 0.1% threshold). Service declared stable.
Rollback responder: sre_oncall. Next step: monitoring for 30 minutes before close.
```

**Set ticket status:** MONITORING (not yet RESOLVED — allow 30 minutes of observation)

---

## Step 8 — Post Status Update

**Action:**
Post to #ops-incidents:

```
[ROLLBACK COMPLETE] opsbridge-api — SYN-INC-001
Time: 2026-05-22 14:33 UTC
Outcome: Rollback to v2.1.3 succeeded
Error rate: 0.04% (below threshold)
Health check: PASS
Status: Monitoring for 30 minutes — will declare resolution at 15:03 UTC if stable
Next update: 15:03 UTC
Responder: sre_oncall
```

---

## Escalation Path

| Condition                                  | Escalate to     | Method                     |
|--------------------------------------------|-----------------|----------------------------|
| Rollback command fails (permission denied) | platform_lead   | PagerDuty + Slack DM       |
| Rollout does not complete in 5 min         | platform_lead   | PagerDuty + Slack DM       |
| Error rate does not drop in 5 min          | platform_lead   | PagerDuty + Slack DM       |
| DB connection errors after rollback        | platform_lead   | PagerDuty + Slack DM       |
| Platform_lead unavailable                  | security_reviewer (secondary on-call) | PagerDuty escalation |

---

## Post-Rollback Checklist

- [ ] Incident ticket SYN-INC-001 status set to MONITORING
- [ ] Rollback version confirmed in deployment spec
- [ ] Health endpoint returned 200 with correct version
- [ ] Error rate confirmed below 0.1%
- [ ] Stakeholders notified of completion
- [ ] 30-minute observation window started
- [ ] Root cause investigation scheduled (separate from rollback)

---

## Validation — Is This Runbook Complete?

A complete rollback runbook must have:
- [x] A trigger condition (when to use it)
- [x] A contraindication (when NOT to use it)
- [x] Stakeholder notification before action
- [x] Exact commands with expected output
- [x] Failure paths for each step
- [x] Health verification beyond "pod is running"
- [x] Metrics verification at the system level
- [x] Incident ticket update instructions
- [x] Escalation path with names and methods
- [x] Post-rollback checklist

**What a weak runbook looks like:**

> "Step 1: Roll back the deployment. Step 2: Check it's working. Step 3: Update ticket."

Problems: No exact commands, no expected output, no failure paths, no stakeholder notification,
no error rate verification, no escalation path. An engineer executing this runbook during an
incident at 3 AM would have no idea what "check it's working" means or what to do if it fails.
