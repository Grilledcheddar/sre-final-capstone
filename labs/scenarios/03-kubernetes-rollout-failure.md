# Scenario 03 — Kubernetes Rollout Failure

**Scenario ID:** SYN-SCEN-003  
**Incident Reference:** SYN-INC-001  
**Estimated Time:** 45–75 minutes  
**Difficulty:** Intermediate  
**Role Context:** You are the on-call SRE. You received a PagerDuty page at 2026-05-14 03:47 UTC. The subject line reads: "ALERT: opsbridge-api 5xx rate > 10% — prod-us-east-1."

---

## Background

The engineering team deployed `opsbridge-api:v2.1.0` to production at 2026-05-14 03:31 UTC as part of a planned release. The deployment used a rolling update strategy. No canary or blue-green process was in place for this service.

Within 5 minutes of the rollout completing, the API error rate began climbing. By 03:47 UTC, 40% of API requests were returning HTTP 503. The deployment pipeline reported success. No tests failed. The alert that fired was a general 5xx rate threshold alert.

This is Incident SYN-INC-001. You are the first responder.

---

## Current State at Time of Page

- **Time of page:** 2026-05-14 03:47 UTC  
- **Service affected:** `opsbridge-api` (SYN-SVC-001)  
- **Error rate:** 40% of requests returning HTTP 503  
- **Deployment completed:** 2026-05-14 03:31 UTC (16 minutes before page)  
- **Deployed image:** `opsbridge-api:v2.1.0` (previously `v2.0.3`)  
- **Deployment strategy:** RollingUpdate (maxUnavailable: 0, maxSurge: 1)  
- **Replica count:** 4 desired, 4 ready (per `kubectl get deployment`)  
- **Kubernetes cluster:** `prod-us-east-1`  

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|---|---|---|
| Application Logs | `data/logs.jsonl` | Structured JSON logs from opsbridge-api, 03:25–04:15 UTC |
| Kubernetes Objects | `data/k8s-objects.yaml` | Current state of Deployment, ReplicaSet, Pods, Service |
| Metrics | `data/metrics.csv` | HTTP request rate, error rate, latency p50/p95/p99, pod CPU/memory |
| Alerts Config | `data/alerts.json` | Active alert rules at time of incident |
| Incidents Log | `data/incidents.csv` | Row for SYN-INC-001 with timeline fields |

---

## Learner Task

1. Use the provided evidence to diagnose why 40% of API requests are returning HTTP 503.
2. Identify the root cause. The root cause is specific and visible in the evidence — do not speculate beyond what the evidence shows.
3. Determine the correct immediate action: **rollback now** or **investigate further before rolling back**.
4. If you decide to investigate further, state exactly what you would check and in what order.
5. If you decide to rollback, state the exact `kubectl` command you would run and the expected outcome.
6. Document your reasoning using `labs/templates/INCIDENT_TIMELINE_TEMPLATE.md` (partial — first responder section only).

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Incident Timeline (partial) | `evidence/03-incident-timeline-partial.md` | `INCIDENT_TIMELINE_TEMPLATE.md` |

The timeline must cover the period from deployment (03:31 UTC) through your rollback decision (your logged action). Include every event you can reconstruct from evidence, with timestamps and sources cited.

---

## Decision Required

**Rollback immediately, or investigate further before acting?**

Your answer must include:
- Your decision (rollback or investigate)
- The evidence that led to this decision
- If rollback: the exact `kubectl` command and expected time to recovery
- If investigate: the next 3 specific checks you would run, in order, and what each check would confirm or rule out

---

## Hints

1. "4 of 4 pods ready" does not mean all 4 pods are healthy. The readiness probe definition in `k8s-objects.yaml` determines what "ready" means — check it carefully.
2. A 503 from the Kubernetes Service layer is different from a 503 returned by the application. The layer producing the 503 tells you where the problem is.
3. Rolling updates replace pods one at a time. With 4 replicas and maxSurge: 1, the rollout creates new pods and removes old ones sequentially. If the health check is misconfigured, the Service may route traffic to new pods that are not actually serving.
4. Check the log timestamps against the rollout timeline. If errors began at the same time new pods came up, the new pods are the cause.
5. The fastest path to recovery from a bad deployment is `kubectl rollout undo`. You do not need to know the exact root cause to execute a rollback — you need to know that the deployment is the likely cause.
6. Speed matters in an incident. If the evidence points clearly at the deployment, rolling back is the right call. Investigating on a live incident while users are experiencing errors is justified only when the rollback itself carries significant risk.

---

## Expected Reasoning Path

1. **Correlate the timeline.** Deployment completed 03:31. Errors started climbing shortly after. Page at 03:47. The deployment is the most likely cause — prior version was stable.
2. **Check pod readiness vs. actual health.** In `k8s-objects.yaml`, the `opsbridge-api` Deployment has no `readinessProbe` defined for `v2.1.0`. The old version had one. The new version's pods report "Ready" to the kubelet immediately because there is no probe to gate them — but the application takes ~90 seconds to fully initialize its connection pool.
3. **Check the logs.** In `logs.jsonl`, new pods log `"status":"starting","msg":"connection pool initializing"` for 90 seconds after startup, but receive traffic immediately because the Service sees them as Ready.
4. **Check metrics.** `metrics.csv` shows error rate spiked at the same timestamps as new pods appeared (correlate pod_start timestamps with error rate rows). Latency p99 also spiked, consistent with requests hitting unready pods.
5. **Decision point.** The evidence is conclusive. The deployment caused the issue. Rolling back is appropriate immediately — further investigation can happen on the rolled-back version.
6. **Rollback command:** `kubectl rollout undo deployment/opsbridge-api -n opsbridge-prod`
7. **Expected recovery:** Old pods (`v2.0.3`) come up with their readiness probe intact. Error rate should return to baseline within 3–5 minutes as new pods replace the v2.1.0 pods.

---

## Solution Reference

**Root cause:** The `opsbridge-api:v2.1.0` deployment manifest omitted the `readinessProbe` that was present in `v2.0.3`. Without a readiness probe, Kubernetes marked new pods as Ready as soon as the container started — before the application had completed its 90-second initialization sequence. The Service began routing traffic to these pods, which returned 503 because the connection pool was not yet available.

**Correct decision:** Rollback immediately.

**Evidence chain:**
- `k8s-objects.yaml`: `v2.1.0` Deployment has no `readinessProbe` block. `v2.0.3` ReplicaSet (still present as old RS) shows `readinessProbe: httpGet /healthz port 8080 initialDelaySeconds: 30`.
- `logs.jsonl`: Entries from new pod IDs show `"msg":"connection pool initializing"` from 03:31–04:00 UTC interleaved with `"msg":"request received","status":503`.
- `metrics.csv`: HTTP 503 rate begins at 03:32 UTC, peaking at 40% by 03:45, correlated exactly with new pod start times.

**Rollback command:** `kubectl rollout undo deployment/opsbridge-api -n opsbridge-prod`  
**Expected recovery time:** 3–5 minutes.

---

## Common Mistakes

- **Assuming "4/4 Ready" means everything is fine.** Ready status is only as meaningful as the probe that defines it. A missing readiness probe means Ready = container started, not container healthy.
- **Restarting pods instead of rolling back.** Restarting pods of `v2.1.0` does not fix the missing readiness probe — it recreates the same problem.
- **Investigating the application code before rolling back.** Code investigation is appropriate after the incident is mitigated, not during active user impact.
- **Checking CPU and memory first.** Resource exhaustion is a common cause of 503s, but the timeline (starts immediately after deployment, not gradually) points to a deployment issue, not resource exhaustion.
- **Not citing the specific evidence** that led to the diagnosis. "The deployment caused it" is not sufficient — cite the `k8s-objects.yaml` readiness probe comparison and the log timestamps.

---

## Portfolio Artifact Produced

Completing this scenario produces one evidence file that demonstrates:
- Ability to diagnose a live Kubernetes incident using logs, metrics, and cluster state
- Structured incident timeline construction with timestamped evidence
- Correct rollback decision-making under time pressure
- Understanding of Kubernetes readiness probes and their role in safe deployments

These artifacts map directly to the SRE competency: **"Responds to incidents effectively and documents actions taken."**
