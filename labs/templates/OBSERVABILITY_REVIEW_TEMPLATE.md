# Observability Review Template

**Synthetic Data Notice:** All service names, metric names, alert rules, dashboard names, and example data in this template are fabricated for training purposes only. They do not represent real monitoring configurations, real alerting systems, or real organizations.

---

## Purpose

Provide a structured format for auditing the completeness and quality of a platform's observability stack — logs, metrics, traces, dashboards, and alerts. An observability review identifies gaps that would prevent timely detection of incidents and recommends improvements to reduce mean time to detect (MTTD).

## When to Use This Template

- After an incident where the alert did not fire in time (Scenario 04)
- During quarterly observability audits
- When onboarding a new service (pre-production readiness check)
- When evaluating whether the current alerting configuration matches SLO commitments

## Required Inputs

- Alert rules configuration file (`alerts.json` or equivalent Prometheus rules)
- Dashboard inventory (Grafana or equivalent)
- Log configuration (log format, log level, log retention)
- Metrics list (Prometheus scrape targets or equivalent)
- Trace configuration (if applicable)
- SLO definitions and SLI measurements
- Recent incident history (last 6 months) to identify detection gaps

## Required Outputs

- Completed alert inventory with quality assessment for each alert
- Coverage gap analysis by service
- Gap prioritization (top 3 gaps to close)
- Recommended new or modified alert rules with full expressions

## Evidence Required

- `alerts.json` or equivalent alerting configuration
- `slo-windows.csv` or equivalent SLO tracking
- `metrics.csv` or equivalent time-series data
- `incidents.csv` — to identify past detection failures
- `service-inventory.csv` — to confirm which services have alert coverage

## Assumptions

- An alert is considered "adequate" if it would fire within 5 minutes of the onset of a condition that causes customer impact.
- An alert with a threshold that would not have caught the actual degradation during a past incident is "inadequate," even if it exists.
- Services with zero alert rules are a critical gap regardless of their tier.

## Risks

- Incomplete alert coverage leads to user-reported incidents (highest MTTD).
- Alert thresholds that are too high or durations that are too long cause late detection.
- Alert fatigue from false positives causes on-call engineers to suppress or ignore real alerts.

## Decision Required

**Which 3 alert gaps are most critical to close first?**  
Answer in Section 7, ranked by expected impact on MTTD.

## Owner

Assigned SRE (learner). In production, the observability team and on-call SRE team co-own alert coverage.

## Review Cadence

Quarterly, or triggered by any incident where detection was delayed.

---

## Review Metadata

| Field | Value |
|---|---|
| Review date | |
| Reviewer | |
| Trigger | (scheduled / post-incident / pre-release) |
| Incident reference (if post-incident) | |
| Alerting system | |
| Dashboard tool | |
| Logging system | |
| Tracing system | |

---

## Section 1: Log Coverage

For each service, document log availability and quality.

| service_id | service_name | logs_available | log_format | log_level_in_prod | log_retention_days | key_events_logged | notes |
|---|---|---|---|---|---|---|---|
| | | yes/no | structured/unstructured | | | | |

**Key events to verify are logged:** service start, request received, request error, dependency failure, configuration load, health check failure

**Log Coverage Gaps:**

---

## Section 2: Metric Coverage

For each service, document metric availability.

| service_id | service_name | metrics_available | http_request_rate | http_error_rate | latency_p95 | pod_cpu | pod_memory | custom_metrics | notes |
|---|---|---|---|---|---|---|---|---|---|
| | | yes/no | yes/no | yes/no | yes/no | yes/no | yes/no | list | |

**Metric Coverage Gaps:**

---

## Section 3: Trace Coverage

| service_id | service_name | tracing_enabled | trace_sampling_rate | trace_tool | inbound_traced | outbound_traced | notes |
|---|---|---|---|---|---|---|---|
| | | yes/no | | | yes/no | yes/no | |

**Trace Coverage Gaps:**

---

## Section 4: Dashboard Inventory

| dashboard_name | tool | services_covered | last_updated | used_in_incidents | quality_rating | notes |
|---|---|---|---|---|---|---|
| | | | | yes/no | strong/adequate/stale | |

**Dashboard Gaps (services with no dashboard):**

---

## Section 5: Alert Inventory

For each alert rule, document its configuration and quality.

| alert_id | alert_name | service | metric | threshold | duration_min | severity | would_fire_in_SYN-INC-001 | quality_rating | notes |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | yes/no/n-a | strong/adequate/weak/inadequate | |

**Quality Rating Definitions:**

- `strong` — Alert fires within 2 minutes of a customer-impacting condition; threshold is calibrated to actual incident data.
- `adequate` — Alert fires within 5 minutes; threshold is reasonable but not calibrated against historical incidents.
- `weak` — Alert exists but threshold or duration would have missed the actual incident.
- `inadequate` — Alert rule is misconfigured, covers the wrong metric, or would never fire under realistic conditions.

---

## Section 6: Alert Quality Assessment

**Total alerts reviewed:**  
**Strong:** / **Adequate:** / **Weak:** / **Inadequate:**  
**Services with zero alert coverage:**  

**Alerts that did not fire during SYN-INC-001 (or relevant incident) and the reason:**

| alert_id | reason_did_not_fire | threshold_at_incident_peak | required_threshold_to_fire |
|---|---|---|---|
| | | | |

---

## Section 7: Observability Gaps and Recommendations

**Top 3 gaps to close, ranked by impact on MTTD:**

**Gap 1 (Highest Priority):**

- Description:  
- Services affected:  
- Why it matters (MTTD impact):  
- Recommended alert rule:  
  - Metric:  
  - Expression (PromQL or equivalent):  
  - Threshold:  
  - Duration:  
  - Severity:  
  - Expected behavior:  

**Gap 2:**

- Description:  
- Services affected:  
- Why it matters (MTTD impact):  
- Recommended alert rule:  
  - Metric:  
  - Expression (PromQL or equivalent):  
  - Threshold:  
  - Duration:  
  - Severity:  
  - Expected behavior:  

**Gap 3:**

- Description:  
- Services affected:  
- Why it matters (MTTD impact):  
- Recommended alert rule:  
  - Metric:  
  - Expression (PromQL or equivalent):  
  - Threshold:  
  - Duration:  
  - Severity:  
  - Expected behavior:  

**Additional gaps (lower priority):**

---

## Final Review Checklist

- [ ] All services in the service inventory have a row in each coverage section (Sections 1–3)
- [ ] All alert rules are documented in the alert inventory (Section 5)
- [ ] Every alert has a quality rating
- [ ] Services with zero alert coverage are explicitly listed in Section 6
- [ ] All three top-priority gaps have a recommended alert rule with a complete expression
- [ ] Each recommended rule includes threshold, duration, severity, and expected behavior
- [ ] MTTD impact is estimated for each gap

---

## Example Rows (Synthetic Data)

**Alert Inventory:**

| alert_id | alert_name | service | metric | threshold | duration_min | severity | would_fire_in_SYN-INC-001 | quality_rating | notes |
|---|---|---|---|---|---|---|---|---|---|
| alert-006 | api-5xx-rate | opsbridge-api | http_requests_total{status=~"5.."} | 15% | 10 | warning | no | weak | Threshold too high; duration too long; missed 40% spike that partially recovered |

**Gap Recommendation:**

- Description: API 5xx rate alert threshold is 15% sustained for 10 minutes — too high and too slow for rolling-update failures.
- Expression: `rate(http_requests_total{status=~"5..",service="opsbridge-api"}[5m]) / rate(http_requests_total{service="opsbridge-api"}[5m]) > 0.05`
- Threshold: 5% (0.05)
- Duration: 2 minutes
- Severity: critical
- Expected behavior: Would have fired at approximately 03:33 UTC during SYN-INC-001, 14 minutes before actual detection.
