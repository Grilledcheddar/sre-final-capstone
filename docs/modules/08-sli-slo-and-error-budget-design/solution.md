# Module 08 Solutions: SLI/SLO and Error Budget Design

Do not read this until you have attempted the lab and all challenges independently.

---

## Reference Error Budget Calculations

### Core Formula
```
Error budget (minutes) = (1 - SLO target) × 43,200
```

| SLO | Target | (1 - Target) | Budget (min) |
|-----|--------|--------------|--------------|
| API Request Success | 99.5% | 0.005 | 216.0 |
| Auth Success | 99.9% | 0.001 | 43.2 |
| Scheduled Job | 99.0% | 0.010 | 432.0 |
| Notification Delivery | 98.0% | 0.020 | 864.0 |

### Reference Burn Rate Calculations

```
Burn rate = error_rate / (1 - SLO_target)

API SLO (0.5% budget):
  At 0.7% error rate: burn rate = 0.007 / 0.005 = 1.4
  At 1.0% error rate: burn rate = 0.010 / 0.005 = 2.0
  At 5.0% error rate: burn rate = 0.050 / 0.005 = 10.0
  At 40% error rate (SYN-INC-001): burn rate = 0.40 / 0.005 = 80.0

Auth SLO (0.1% budget):
  At 0.05% error rate: burn rate = 0.0005 / 0.001 = 0.5
  At 0.2% error rate: burn rate = 0.002 / 0.001 = 2.0
```

---

## Lab Reference Solution

### Reference SLI Definitions

**Journey 1: API Request Success**
SLI: The proportion of HTTP requests to `api.opsbridge.example.test` that return a 2xx or 3xx status code within 500 milliseconds, measured over rolling 5-minute windows.

**Journey 2: Authentication Success**
SLI: The proportion of authentication requests to SYN-SVC-001 that complete without an error response (non-5xx) within 1 second, measured over rolling 5-minute windows.

**Journey 3: Scheduled Job Completion**
SLI: The proportion of scheduled batch job executions in SYN-SVC-006 that complete successfully (exit code 0) within their allocated time window, measured per job execution.

### Reference SLO Document Structure

A complete SLI/SLO spec for the API Request Success journey:

```
SLO: API Request Success
SLI: Proportion of HTTP requests returning 2xx/3xx within 500ms
Target: 99.5%
Window: Rolling 30 days
Error budget: 216 minutes
Rationale: The API gateway is the primary user entry point. 99.5% is achievable
based on 90 days of historical data showing 99.6–99.8% success rate. Setting the
target at 99.5% rather than 99.9% preserves 172 additional minutes of error budget
per month, which is needed to absorb routine deployments and dependency incidents
without triggering policy responses.
```

### Reference Burn Rate Alert Policy (API SLO)

```
Fast-burn alert:
  Name: SYN-SVC-002_SLO_FastBurn
  Threshold: burn rate > 14.4
  Window: 5 minutes
  Severity: critical
  Owner: sre_oncall
  Rationale: At burn rate 14.4, the 216-minute monthly budget would be
  exhausted in 216/14.4 = 15 minutes. This alert gives the team
  15 minutes to intervene before the SLO is breached.

Slow-burn alert:
  Name: SYN-SVC-002_SLO_SlowBurn
  Threshold: burn rate > 3.0
  Window: 1 hour
  Severity: high
  Owner: sre_oncall (notify platform_lead after 2 hours)
  Rationale: At burn rate 3.0, the budget would be exhausted in
  216/3 = 72 hours (3 days). A 1-hour window filters transient spikes.
  This gives the team days to investigate sustained degradation.
```

---

## Beginner Challenge Solution

**Proposed SLO for SYN-SVC-005 Notification Service:**

Historical data: 98.2%, 97.8%, 98.5% — average 98.17%, range 97.8%–98.5%.
User complaint threshold: below 97%.
Proposed target: **98.0%**

Rationale: The historical range sits between 97.8% and 98.5%. A target of 98.0% is achievable (two of three windows exceeded it) and provides a 1% safety margin above the user complaint threshold of 97%. Setting it higher (e.g., 99.0%) would require significant reliability improvement work that is not currently funded.

**Error budget at 98.0% SLO:**
```
Error budget = (1 - 0.980) × 43,200
             = 0.020 × 43,200
             = 864 minutes
```

At 98.0% target, the Notification Service is permitted 864 minutes of degraded delivery per 30-day window. This is approximately 14.4 hours — a generous budget reflecting the asynchronous nature of the service (delayed notifications are less severe than failed API calls).

**SLI definition:**
The proportion of notification delivery attempts that result in a confirmed delivery receipt within 5 minutes of trigger time, measured per delivery attempt.

---

## Intermediate Challenge Solution

**Budget consumption calculation:**

| Event | Duration (min) | Error Rate | Budget Consumed |
|-------|---------------|------------|-----------------|
| SYN-INC-001 (day 5) | 47 | 0.40 | 47 × 0.40 = 18.80 min |
| Deployment (day 8) | 12 | 0.02 | 12 × 0.02 = 0.24 min |
| Dependency noise (day 12) | 90 | 0.008 | 90 × 0.008 = 0.72 min |
| **Total consumed** | | | **19.76 min** |

Note: This calculation treats budget consumption as error_rate × duration_in_minutes, which is equivalent to saying "if 100% error rate for 1 minute costs 1 budget minute, then 40% error rate for 47 minutes costs 18.8 budget minutes." This is the direct fraction approach.

Remaining budget: 216 − 19.76 = **196.24 minutes**

**Linear consumption check:**
At day 15 of 30, you are halfway through the window.
Expected consumed at linear rate: 216 × (15/30) = 108 minutes.
Actual consumed: 19.76 minutes.
You are well ahead of budget — only 9.1% consumed at the halfway point. This is a healthy state.

**Current burn rate:**
Error rate: 0.3% = 0.003
Burn rate = 0.003 / 0.005 = **0.6**

A burn rate of 0.6 means you are consuming the budget slower than the baseline rate. The budget is recovering relative to the expected consumption curve.

**Days of budget remaining at current burn rate:**
At burn rate 0.6, you are consuming 0.6 × (216 / 43,200) minutes of budget per minute of real time.
Alternatively: at burn rate 0.6, the effective budget extends to 216 / 0.6 = 360 minutes of equivalent budget, but this is already in the context of the 30-day window.

Practical interpretation: At burn rate 0.6 for the remaining 15 days, the additional budget consumed = 0.003 × (15 × 24 × 60) = 0.003 × 21,600 = 64.8 minutes. Total consumed by end of window would be 19.76 + 64.8 = 84.56 minutes — well within the 216-minute budget.

**Narrative summary:**
The API Request Success SLO budget is in a healthy state at day 15 of the 30-day window. SYN-INC-001 consumed the largest portion of budget (18.8 minutes, 8.7% of monthly budget), but the current burn rate of 0.6 indicates the service is performing better than the SLO target at present. If this burn rate is sustained, the window will close with approximately 131 minutes of budget remaining — a surplus that can be carried forward as confidence for upcoming deployments. No policy action is required at this time.

---

## Advanced Challenge Solution: Reference Error Budget Policy

**OpsBridge Platform — Error Budget Policy**
Effective: [date of adoption]
Owner: platform_lead
Review cycle: Quarterly

**Purpose**

This policy governs how the OpsBridge engineering team uses SLO error budgets to make decisions about deployment velocity, risk tolerance, and reliability investment. It applies to all services covered by the OpsBridge SLO specifications, with particular emphasis on the API Request Success SLO (SYN-SVC-002, 99.5% target) and the Auth Success SLO (SYN-SVC-001, 99.9% target).

**Budget Status Thresholds**

The following thresholds define the budget status for each SLO:

Healthy: Less than 50% of the 30-day error budget consumed. At this level, normal deployment velocity is permitted. Teams may run experiments, load tests, and non-critical maintenance during the Healthy state.

At Risk: 50% to 80% of the 30-day error budget consumed. At this level, deployments require explicit approval from `platform_lead`. High-risk changes (database schema migrations, major version upgrades) are deferred to the next window. On-call rotation must be informed of the At Risk status before any deployment proceeds.

Critical: More than 80% of the 30-day error budget consumed. At this level, all non-emergency deployments are frozen. `sre_oncall` and `platform_lead` must agree in writing before any change is deployed. The on-call team shifts focus to reliability investigation and remediation.

**Breach Condition**

A breach occurs when the error budget is 100% consumed before the end of the 30-day window. Upon breach:
1. All production deployments are immediately frozen.
2. `platform_lead` declares a Reliability Sprint for the following two-week period.
3. No new feature work is scheduled during the Reliability Sprint.
4. The root cause of the breach is documented in a postmortem within 5 business days.
5. The error budget policy threshold for the next window is reviewed and may be tightened.

**Override Clause**

`platform_lead` may override this policy for emergency security patches, regulatory compliance fixes, or customer-impacting incidents where deployment is required to restore service. All overrides must be documented within 24 hours with: the name of the change, the justification, the risk assessment, and the name of the person who authorized the override.

**Earning Budget Back**

Error budgets reset at the start of each 30-day window. There is no mechanism for "earning back" budget within a window. If a breach occurs in window N, the next window (N+1) begins with a full budget and the lessons from the Reliability Sprint applied.

---

## Stretch Challenge Solution: Monthly Reliability Report Format

**OpsBridge Platform — Monthly Reliability Report**
Period: [Month Year]
Prepared by: sre_oncall
Reviewed by: platform_lead

**Overall Reliability Grade: B**
Grade definitions: A = All SLOs met with >50% budget remaining. B = All SLOs met, one or more with <50% remaining. C = One SLO breached or two At Risk. D = Two SLOs breached. F = Multiple breaches with no remediation plan.

**SLO Status Summary**

API Service Availability — STATUS: YELLOW
Plain-language status: The API service met its reliability target this month, but an incident on day 5 consumed roughly 9% of our reliability allowance for the month. The service is stable now and running better than the target. We expect to end the month with budget to spare.
Trend: Improving. The incident has been resolved and deployment safeguards have been added to prevent recurrence.

Authentication Reliability — STATUS: GREEN
Plain-language status: Login and authentication worked correctly for essentially all users this month. This service is our most reliable and remained well within its reliability target.
Trend: Stable. No reliability work needed at this time.

Scheduled Processing Reliability — STATUS: RED
Plain-language status: Our batch processing service failed more often than permitted this month. Users or downstream systems may have experienced delayed or missing data on two occasions. This service needs immediate attention.
Trend: Degrading. A reliability review for SYN-SVC-006 is scheduled for next sprint.

**Incidents This Month**

SYN-INC-001 (day 5, 47 minutes): The API service experienced a configuration error during a deployment, causing approximately 40% of requests to fail for 47 minutes. The issue was resolved by rolling back the deployment. A postmortem was conducted and a fix for the deployment process was implemented.

**Looking Forward**

API Service: We will introduce automated rollback testing before deployments reach production to prevent recurrence of the day-5 incident.
Authentication: No changes planned. We will continue to monitor.
Scheduled Processing: A dedicated reliability sprint will address the job failure pattern identified this month. Target: return to Healthy status within two windows.
