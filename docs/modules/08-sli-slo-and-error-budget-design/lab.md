# Lab 08: SLI/SLO Specification and Error Budget Review

## Goal

Design SLIs and SLOs for the critical user journeys of the OpsBridge platform, calculate error budgets, analyze error budget consumption from historical data, design burn rate alert policies, and produce an SLI/SLO specification document and error budget review document.

---

## Prerequisites

- Completed Module 07 (Observability Review) — you need to know which metrics are available.
- Access to `labs/sample-data/slo-windows.csv` and `labs/sample-data/metrics.csv`.
- Calculator or spreadsheet for error budget math.
- The critical user journeys defined in the Capstone Context section of the lesson.

---

## Synthetic Data Notice

All data files are synthetic. The error rates, request counts, and window data are constructed to reflect realistic SRE scenarios. No real service metrics are represented. Use the data as given for all calculations in this lab.

---

## Step-by-Step Lab

### Step 1: Identify Critical User Journeys

Before writing SLIs, identify what users actually do with OpsBridge. A critical user journey is a sequence of actions that a user takes to accomplish a goal. If this journey breaks, the user cannot accomplish their goal.

For OpsBridge, identify at least three critical user journeys from the following candidates. Document each in one sentence.

**Candidate journeys:**
- A user submits an API request through the API gateway and receives a response.
- A user logs in through the Auth Service and receives a session token.
- A scheduled job runs through the Scheduler and completes within its time window.
- An administrator accesses the Admin Console and retrieves a service status report.
- A notification is triggered and delivered to the recipient via the Notification Service.

**For each journey you select, write:**
1. Journey name (short label)
2. Which service(s) are in the critical path
3. What "good" looks like from the user's perspective
4. What "bad" looks like from the user's perspective

You must select at least three journeys. The API request journey (SYN-SVC-002) is required. You choose the other two.

---

### Step 2: Define SLIs

For each critical user journey, define an SLI. Your SLI must be:

- A ratio (good events / total events)
- Measured from a user-perspective signal (not server CPU or memory)
- Expressed in a complete sentence

**Template:**
```
SLI for [Journey Name]:
Measurement: The proportion of [event type] that [quality criterion].
Data source: [which metric or log field provides this measurement]
Measurement window: [rolling 5 minutes / rolling 1 hour / etc.]
```

**Example (completed):**
```
SLI for API Request Success:
Measurement: The proportion of HTTP requests to api.opsbridge.example.test
             that return a 2xx or 3xx status code within 500ms.
Data source: http_requests_total metric, filtered by service=SYN-SVC-002,
             status_code labels 2xx/3xx, and request_duration_seconds <= 0.5
Measurement window: rolling 5-minute windows, aggregated to 30-day compliance
```

Write SLI definitions for all three of your selected journeys.

---

### Step 3: Set SLO Targets

For each SLI, set an SLO target and justify it.

Use the following guidance for OpsBridge:
- SYN-SVC-002 (API Gateway): Target **99.5%** over 30 days. This service is user-facing and the primary entry point. 99.5% is achievable based on the historical error rate in metrics.csv and leaves sufficient error budget for deployments and maintenance.
- SYN-SVC-001 (Auth Service): Target **99.9%** over 30 days. Authentication is a prerequisite for all other user journeys. Higher reliability is required because auth failures block all platform access.
- SYN-SVC-006 (Scheduler): Target **99.0%** over 30 days. Batch jobs can tolerate more failures than synchronous API calls, and achieving higher than 99.0% would require significant engineering investment.
- For any additional journey you selected: choose a target between 99.0% and 99.9% and justify your choice.

**For each SLO, document:**
```
SLO for [Journey Name]:
SLI: [reference your Step 2 SLI]
Target: [X.X%]
Window: 30 days (rolling)
Rationale: [2–3 sentences explaining why this target is appropriate]
```

---

### Step 4: Calculate Error Budgets

For each SLO, calculate the error budget using the formula from the lesson:

```
Error budget (minutes) = (1 - SLO target) × window_in_minutes
Window: 30 days = 43,200 minutes
```

Show your work. Record the results in a table:

| Journey | SLO Target | (1 - Target) | Window (min) | Error Budget (min) |
|---------|------------|--------------|--------------|-------------------|
| API Request Success | 99.5% | 0.005 | 43,200 | 216 |
| Auth Success | 99.9% | 0.001 | 43,200 | 43.2 |
| Scheduled Job | 99.0% | 0.010 | 43,200 | 432 |
| [Your 4th if selected] | | | | |

Round to one decimal place. Note which SLO has the smallest budget and consider what operational constraints that creates.

---

### Step 5: Analyze Historical Error Budget Consumption

Open `labs/sample-data/slo-windows.csv`. This file contains a rolling 30-day window of historical error rate data for each SLO.

For each SLO, the file provides:
- `window_start`: start timestamp of the 30-day window
- `slo_name`: which SLO this row covers
- `total_requests`: total request count in the window
- `good_requests`: good request count
- `error_rate`: proportion of bad requests
- `budget_consumed_minutes`: pre-calculated budget consumption

From this data, answer:

1. What is the current SLI value for each SLO? (good_requests / total_requests × 100%)
2. How many minutes of error budget have been consumed this window?
3. What percentage of the monthly budget has been consumed?
4. Is the current consumption on track (less than the fraction of the month elapsed), or is budget being consumed faster than expected?

**Example calculation:**
```
SLO: API Request Success (99.5%)
Current SLI: 99.3% (0.7% error rate)
Budget consumed: 0.007 × 43,200 = 302.4 minutes consumed at current rate (pro-rated)
But actual consumed: read from slo-windows.csv budget_consumed_minutes
Remaining budget: 216 − consumed_so_far minutes
```

---

### Step 6: Calculate Burn Rates

For each SLO, calculate the current burn rate using:

```
Burn rate = current_error_rate / (1 - SLO_target)
```

Use the error rate from `metrics.csv` for the most recent time window.

Record your results:

| Journey | Error Rate | (1 - SLO Target) | Burn Rate | Interpretation |
|---------|------------|------------------|-----------|----------------|
| API Request Success | 0.007 (0.7%) | 0.005 | 1.4 | Slightly elevated, budget draining faster than expected |
| Auth Success | 0.0005 (0.05%) | 0.001 | 0.5 | Under budget, currently healthy |
| Scheduled Job | 0.015 (1.5%) | 0.010 | 1.5 | Elevated, schedule failures occurring |

For each non-1.0 burn rate, write one sentence explaining the operational implication.

---

### Step 7: Design Burn Rate Alert Policy

Design a two-tier burn rate alert policy for the API Request Success SLO (SYN-SVC-002, 99.5% target).

**Fast-burn alert** (detect catastrophic budget consumption quickly):
- Burn rate threshold: **14.4** (this would exhaust the 216-minute budget in 15 minutes if sustained)
- Window: 5 minutes (short window for fast detection)
- Severity: critical
- Action: page `sre_oncall` immediately
- Rationale: At burn rate 14.4, the monthly budget would be gone in 15 minutes.

**Slow-burn alert** (detect sustained moderate degradation):
- Burn rate threshold: **3.0** (this would exhaust the budget in 10 days if sustained)
- Window: 1 hour (longer window to filter transient spikes)
- Severity: high
- Action: create ticket and notify `platform_lead`, page `sre_oncall` if sustained 2+ hours
- Rationale: At burn rate 3.0 for 10 days, the team would run out of budget 20 days before the window closes.

Document these two alerts in the following format:
```
Alert: [name]
SLO: [name]
Window: [duration]
Threshold: burn rate > [value]
Severity: [critical/high/medium]
Owner: [who is paged]
Rationale: [why this threshold and window]
```

Design equivalent two-tier alerts for at least one other SLO.

---

### Step 8: Produce the SLI/SLO Specification Document

Create `labs/evidence/sli-slo-spec.md` with the following structure:

```markdown
# SLI/SLO Specification — OpsBridge Platform
**Author:** [your learner identifier]
**Date:** [today's date]
**Review Cycle:** Quarterly

## Critical User Journeys

### Journey 1: [Name]
**Journey description:** [one sentence]
**SLI definition:** [from Step 2]
**SLO target:** [from Step 3]
**Error budget:** [from Step 4]
**Rationale:** [from Step 3]

[Repeat for each journey]

## Burn Rate Alert Policy

[Alert specifications from Step 7]

## Review and Governance

This SLO specification is reviewed quarterly by `platform_lead` and `sre_oncall`.
SLO targets may be adjusted based on:
- Historical SLI data from the previous quarter
- Changes in user expectations or contractual SLAs
- Infrastructure changes that materially affect reliability

## Reliability Decision Record

[One paragraph explaining the most significant SLO design decision you made — for example, why you chose 99.5% rather than 99.9% for the API gateway, or why you set the Auth SLO higher than the API SLO.]
```

---

### Step 9: Produce the Error Budget Review Document

Create `labs/evidence/error-budget-review.md` with the following structure:

```markdown
# Error Budget Review — OpsBridge Platform
**Period:** [30-day window dates]
**Author:** [your learner identifier]
**Date:** [today's date]

## Summary

| SLO | Target | Current SLI | Budget (min) | Consumed (min) | Remaining | Status |
|-----|--------|-------------|--------------|----------------|-----------|--------|

Status should be: Healthy (< 50% consumed), At Risk (50–80% consumed), Critical (> 80% consumed), Breached (> 100% consumed).

## Budget Consumption Analysis

[For each SLO: narrative paragraph covering what consumed the budget,
which incidents or deployments were responsible, and current burn rate]

## SYN-INC-001 Budget Impact

Calculate the budget consumed by SYN-INC-001:
- Duration: 47 minutes
- Error rate during incident: 40% (0.40)
- Budget consumed = 47 × 0.40 = 18.8 minutes equivalent
- Percentage of monthly budget: 18.8 / 216 = 8.7%

[Write a narrative explaining this calculation and its significance]

## Burn Rate Assessment

[Table of current burn rates and their status]

## Recommendations

[Prioritized list: what to do to preserve the remaining budget, what to investigate,
whether to implement a deployment freeze based on current consumption]

## Executive Summary (2 sentences)

[Non-technical statement of the reliability posture this period]
```

---

## Evidence to Save

- `labs/evidence/sli-slo-spec.md`
- `labs/evidence/error-budget-review.md`

Both are required artifacts for Module 12.

---

## Validation

Your work is complete when:
- [ ] At least three SLOs are fully specified with SLI, target, window, budget calculation, and rationale.
- [ ] Error budget table shows correct calculations (verify: 99.5% target = 216 min budget).
- [ ] Burn rate calculations are present and correct for all SLOs.
- [ ] At least one two-tier alert policy is fully specified (fast-burn and slow-burn).
- [ ] SYN-INC-001 budget impact is calculated and included in the error budget review.
- [ ] Both documents are readable as professional handoff artifacts.

---

## Cleanup

No infrastructure to tear down. Ensure both evidence documents are saved before proceeding to Module 09.

---

## Production Translation

In a real SRE engagement, SLO design requires:
- Stakeholder interviews to understand user expectations and tolerance for failure.
- Historical data analysis (often 3–12 months of metric history) to calibrate achievable targets.
- Negotiation between product, engineering, and operations about the tradeoff between reliability investment and feature velocity.
- Integration of SLOs into the deployment pipeline (error budget gates on deployments).
- Dashboards that show real-time error budget consumption and burn rates.
- Quarterly SLO reviews that adjust targets based on learning.

The math in this lab is identical to what you would perform in production. The difference is the scale of the data and the number of stakeholders involved in the target-setting process.
