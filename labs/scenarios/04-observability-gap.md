# Scenario 04 — Observability Gap Analysis

**Scenario ID:** SYN-SCEN-004  
**Estimated Time:** 45–60 minutes  
**Difficulty:** Intermediate  
**Role Context:** You are an SRE conducting a post-incident observability review following SYN-INC-001.

---

## Background

SYN-INC-001 (the opsbridge-api rollout failure on 2026-05-14) revealed a significant observability gap: the error rate spike was not detected by any automated alert. The incident was first reported by a user who noticed degraded behavior in the executive dashboard at 03:51 UTC — four minutes after the error rate had already climbed to 40%.

The existing alert for HTTP 5xx rate (`alert-006` in `alerts.json`) was configured with a threshold of 15% sustained over 10 minutes. Because the error rate peaked and then partially self-corrected as old pods continued serving traffic, the alert never fired during the incident. The on-call SRE was paged via a separate alert triggered by an upstream monitor, not by the API error rate alert.

Your task is to audit the full `alerts.json` configuration, identify coverage gaps, and recommend new or modified alert rules to close the most critical gaps first.

---

## Current State

- **Total configured alerts:** 14 (as of 2026-05-14)  
- **Alerts that fired during SYN-INC-001:** 1 (upstream latency alert, `alert-012`)  
- **Alerts that should have fired but did not:** at minimum, `alert-006` (API 5xx rate)  
- **Time to detection via alert:** None — detection was by user complaint  
- **Alerting system:** Prometheus + Alertmanager  
- **Dashboard tool:** Grafana  

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|---|---|---|
| Alerts Config | `data/alerts.json` | All 14 current alert rules with thresholds, durations, severity |
| Metrics | `data/metrics.csv` | Full metric time-series including the incident window |
| Incidents Log | `data/incidents.csv` | SYN-INC-001 timeline showing detection gap |
| Service Inventory | `data/service-inventory.csv` | Services, tiers, SLO targets |
| SLO Windows | `data/slo-windows.csv` | Current SLO definitions and burn rates |

---

## Learner Task

1. Read all 14 current alert rules in `alerts.json`. For each, note: what it detects, the threshold, the duration before firing, and the severity.
2. Simulate each alert rule against the `metrics.csv` time-series for the SYN-INC-001 window (2026-05-14 03:31–04:15 UTC). Would each alert have fired? If not, why not?
3. Identify all coverage gaps — services or conditions that have no alert, or alerts whose thresholds would not have caught the actual degradation seen.
4. Prioritize the gaps. Rank the top 3 gaps that, if closed, would have the greatest impact on mean time to detect (MTTD).
5. Write a recommended alert rule for each of the top 3 gaps. Each recommendation must include: metric, PromQL expression (approximate), threshold, duration, severity, and expected behavior.
6. Complete an **Observability Review** using `labs/templates/OBSERVABILITY_REVIEW_TEMPLATE.md`.

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Observability Review | `evidence/04-observability-review.md` | `OBSERVABILITY_REVIEW_TEMPLATE.md` |

The Observability Review must include a completed alert inventory, gap analysis, and the 3 recommended new alert rules with full PromQL expressions.

---

## Decision Required

**Which 3 alert gaps are most critical to close first?**

Your answer must rank the gaps and justify each ranking based on:
- The customer impact that would have been detected earlier
- The feasibility of implementing the alert with existing metrics
- The risk of false positives at the recommended threshold

---

## Hints

1. An alert that fires too late is as bad as no alert. When evaluating existing alerts, check whether the threshold and duration together would catch a *short* spike, not just a sustained one.
2. Deployment events are a critical signal. An alert that fires when a new deployment rolls out — even a "heads up" informational alert — gives the on-call engineer context that makes other alerts interpretable.
3. Readiness probe failures produce a specific metric in Kubernetes: `kube_pod_container_status_ready`. If you can alert on this, you detect the class of issue that caused SYN-INC-001 before it affects user traffic.
4. Burn rate alerts are more powerful than static threshold alerts for SLO-aligned services. A 5xx rate of 8% for 3 hours is worse for an SLO than 40% for 1 minute.
5. Consider the alert audience. A severity-3 alert that pages the on-call at 03:47 is different from a severity-1 that triggers an incident bridge. Severity should match the business impact of the condition.
6. Review which services have *no* alerts at all. These are complete gaps, not just misconfigured ones.

---

## Expected Reasoning Path

1. **Inventory all 14 alerts.** For each, record: service covered, metric, threshold, duration, severity. Build a table.
2. **Simulate against metrics.csv.** For the SYN-INC-001 window, did the 5xx rate exceed 15% for 10 minutes? No — it peaked at 40% but partially recovered to ~20% as old pods continued serving. The alert required 10 minutes sustained above 15%, which never occurred cleanly.
3. **Find complete gaps:** At least 2 services in `service-inventory.csv` have zero alert rules in `alerts.json`. These are complete coverage gaps.
4. **Find threshold/duration gaps:** `alert-006` threshold is too high (15%) and duration too long (10 min) for a rolling-update failure that resolves partially on its own. A threshold of 5% for 2 minutes would have fired.
5. **Identify deployment-event gap:** No alert fires when a new deployment is created. A deployment change event alert would have given the on-call engineer a "heads up" at 03:31 — 16 minutes before the page actually arrived.
6. **Identify pod readiness gap:** No alert monitors pod readiness state. An alert on `kube_pod_container_status_ready == 0` for a sustained period on a critical service would detect the readiness probe issue directly.
7. **Rank top 3:** (1) Lower `alert-006` threshold to 5% / 2 min, (2) Add deployment-event notification alert, (3) Add pod readiness alert for tier-1 services.

---

## Solution Reference

**Top 3 gaps and recommended rules:**

**Gap 1 — API 5xx threshold too high and duration too long (existing alert-006)**
- Current: `rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m]) > 0.15` for 10 minutes
- Problem: A spike to 40% that partially recovers to 18% never triggers the 10-minute sustained threshold.
- Recommended: Lower threshold to 0.05 (5%), reduce duration to 2 minutes. Add a separate "critical" rule at 0.25 for 1 minute.
- Expected MTTD improvement: Would have fired at approximately 03:33 UTC — 14 minutes earlier than actual detection.

**Gap 2 — No deployment event alert**
- Current: Nothing alerts when a new rollout begins.
- Recommended: `kube_deployment_status_observed_generation != kube_deployment_metadata_generation` — fires when a deployment update is in progress.
- Severity: Info/warning (not page). Sends a Slack notification with deployment name and image tag.
- Expected benefit: On-call engineer has context when the 5xx alert fires — they know a deployment happened 16 minutes ago.

**Gap 3 — No pod readiness state alert for tier-1 services**
- Current: No alert monitors whether pods are reporting as not-ready.
- Recommended: `kube_pod_container_status_ready{namespace="opsbridge-prod"} == 0` sustained for 3 minutes.
- Severity: Warning. Correlates with deployment events.
- Expected benefit: Would have fired if any pod remained not-ready; with the missing readiness probe, this depends on whether the containers ever transition to not-ready — they did not in this case. The primary value is catching future probe failures or crash loops.

**Services with no alert coverage at all:** SYN-SVC-006 (trace-collector) and SYN-SVC-008 (retention-manager) have zero alert rules. Both should receive at minimum a liveness/availability alert.

---

## Common Mistakes

- **Recommending alerts without PromQL.** Alert rules that say "alert on high error rate" without a specific expression are not implementable. Every recommendation must have a metric and threshold.
- **Setting thresholds based on intuition rather than the actual data.** Use `metrics.csv` to determine what threshold the actual incident would have crossed, then set the alert threshold slightly below that.
- **Ignoring false positive risk.** An alert that fires on every minor traffic blip creates alert fatigue. The threshold must balance sensitivity against precision.
- **Recommending only modifications to existing alerts.** The scenario requires identifying *gaps* — services or conditions with no coverage at all.
- **Not linking the gaps to MTTD.** Every recommended alert should come with an estimate of how much earlier it would have fired during SYN-INC-001.

---

## Portfolio Artifact Produced

Completing this scenario produces one evidence file that demonstrates:
- Systematic audit of an alerting configuration
- Ability to simulate alert behavior against historical metrics
- PromQL-based alert rule authoring
- Prioritization of observability improvements by customer impact

These artifacts map directly to the SRE competency: **"Builds and maintains the observability systems the team relies on."**
