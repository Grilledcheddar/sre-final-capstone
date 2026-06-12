# SLI / SLO Definition Template

**Synthetic Data Notice:** All service names, SLI definitions, SLO targets, burn rate thresholds, and example data in this template are fabricated for training purposes only. They do not represent real SLO commitments, real services, or real organizations.

---

## Purpose

Provide a structured format for defining and documenting Service Level Indicators (SLIs) and Service Level Objectives (SLOs) for a single service. Each service should have one completed instance of this template. SLOs must be tied to a critical user journey and measurable with existing instrumentation.

## When to Use This Template

- When defining SLOs for a new service
- When revising an existing SLO (after a budget policy change or reliability improvement)
- During SLO reviews where the current definition needs to be documented and verified
- When a new critical user journey is identified that is not yet covered by an SLO

## Required Inputs

- Service name and ID
- Critical user journey that this SLO covers
- Metric(s) available to measure the SLI (from Prometheus or equivalent)
- Historical data to calibrate the SLO target (last 90 days recommended)
- Stakeholder input on acceptable reliability threshold (from product or engineering lead)

## Required Outputs

- Completed SLI definition (specific, measurable)
- SLO target and measurement window
- Error budget calculation
- Burn rate alert thresholds (at minimum: fast-burn and slow-burn)
- Review cadence and owner

## Evidence Required

- Service metrics (to verify the SLI is measurable)
- Historical availability or latency data (to calibrate target)
- User journey documentation

## Assumptions

- An SLI must be measurable with existing instrumentation. If the metric does not exist, the SLI must be accompanied by a plan to add the metric before the SLO takes effect.
- The SLO target should be set at a level the service can realistically achieve — not aspirationally. Setting an SLO the service cannot meet makes it meaningless.
- Error budgets are calculated for a rolling 30-day window unless otherwise specified.
- SLO targets that are relaxed must have a documented rationale and a timeline for improvement.

## Risks

- SLOs set too high create constant budget exhaustion and alert fatigue.
- SLOs set too low signal acceptance of poor reliability and remove incentive to improve.
- SLIs that are not tied to user experience measure technical metrics that may not reflect customer impact.

## Decision

For SLO revision: Is the proposed target achievable with current infrastructure? Is it tight enough to protect the user experience? Document the decision rationale in the Review Notes field.

## Owner

SRE lead (or assigned SRE). Reviewed with product lead and engineering manager.

## Review Cadence

Quarterly, or triggered by: error budget exhaustion, a major incident, or a significant architecture change.

---

## SLO Definition

### Service Identification

| Field | Value |
|---|---|
| Service ID | |
| Service Name | |
| Service Tier | |
| SLO Owner | |
| SLO Version | |
| Effective Date | |

---

### Critical User Journey

**Journey Name:**  
**Journey Description (1–2 sentences):**  
**Who is the user?**  
**What is the user trying to accomplish?**  
**How does this service participate in the journey?**  

---

### SLI Definition

**SLI Type:** (availability / latency / throughput / error rate / data freshness)

**SLI Description (plain English):**  
Write one sentence describing what is being measured from the user's perspective.

Example: "The proportion of API requests that return a successful response (HTTP 2xx or 3xx) within 500 milliseconds."

**SLI Measurement:**

| Field | Value |
|---|---|
| Metric name | |
| Metric source | (Prometheus / Datadog / custom / etc.) |
| Numerator (good events) | |
| Denominator (valid events) | |
| PromQL or equivalent expression | |
| Measurement interval | |

---

### SLO Target

| Field | Value |
|---|---|
| SLO Target | (e.g., 99.5%) |
| Measurement Window | (e.g., 30-day rolling) |
| Justification for target | |
| Historical performance (last 90 days) | |

---

### Error Budget Calculation

| Field | Value |
|---|---|
| Window duration (minutes) | (e.g., 43,200 min for 30 days) |
| SLO target | (e.g., 99.5% = 0.995) |
| Error budget (minutes) | Window × (1 - SLO target) |
| Error budget (percentage) | 1 - SLO target |
| Current budget consumed (minutes) | |
| Current budget remaining (minutes) | |
| Current budget remaining (percentage) | |

---

### Burn Rate Thresholds

A burn rate of 1.0 means the service is consuming budget at exactly the sustainable pace. A burn rate of 2.0 means it will exhaust the budget in half the window.

| Alert Name | Burn Rate | Evaluation Window | Severity | Notification Target | Time to Exhaustion |
|---|---|---|---|---|---|
| Fast burn — critical | 14.4x | 1 hour | critical | page on-call | ~2 hours remaining |
| Fast burn — warning | 6x | 6 hours | warning | Slack channel | ~5 days remaining |
| Slow burn — warning | 3x | 24 hours | warning | Slack channel | ~10 days remaining |

**PromQL expression for fast burn alert:**  
```
(
  rate(request_errors_total[1h]) / rate(requests_total[1h])
) / (1 - <slo_target>) > 14.4
```

Replace `<slo_target>` with the decimal SLO target (e.g., 0.995).

---

### Alerting Policy

| Condition | Alert Name | Severity | Channel | On-Call Action |
|---|---|---|---|---|
| Burn rate > 14.4x for 1h | SLO Fast Burn Critical | critical | PagerDuty | Page immediately |
| Burn rate > 6x for 6h | SLO Fast Burn Warning | warning | Slack | Investigate within 1 hour |
| Burn rate > 3x for 24h | SLO Slow Burn Warning | warning | Slack | Investigate by end of day |
| Budget < 10% remaining | SLO Budget Critical | critical | PagerDuty | Freeze non-essential changes |

---

### Review Cadence

| Review Type | Frequency | Participants | Trigger |
|---|---|---|---|
| Monthly budget review | Monthly | SRE lead, service owner | End of each calendar month |
| SLO target review | Quarterly | SRE lead, product lead, engineering manager | Quarterly planning cycle |
| Ad-hoc review | As needed | SRE lead | Budget exhaustion, major incident, architecture change |

---

### Review Notes

| Date | Reviewer | Change Made | Rationale |
|---|---|---|---|
| | | | |

---

## Final Review Checklist

- [ ] The SLI is tied to a named critical user journey
- [ ] The SLI is measurable with a specific metric and PromQL expression
- [ ] The SLO target has a documented rationale and historical performance reference
- [ ] The error budget is calculated correctly (window × (1 - target))
- [ ] Burn rate thresholds are defined for at minimum two burn rates (fast and slow)
- [ ] Alerting policy maps each burn rate to a specific notification channel and on-call action
- [ ] Owner and review cadence are documented
- [ ] If the SLO target was recently revised, the rationale is in Review Notes

---

## Example (Synthetic Data)

**Service:** opsbridge-api (SYN-SVC-001)  
**Journey:** Journey 2 — On-call engineer receives alert from OpsBridge within 2 minutes of a threshold breach  
**SLI:** Proportion of API requests that return HTTP 2xx or 3xx within 500ms  
**SLO Target:** 99.9% availability, 30-day rolling window  
**Error Budget:** 43,200 × 0.001 = 43.2 minutes per 30 days  
**Fast burn alert expression:**  
```
(rate(http_requests_total{status!~"2..|3..",service="opsbridge-api"}[1h])
 / rate(http_requests_total{service="opsbridge-api"}[1h])) / 0.001 > 14.4
```
