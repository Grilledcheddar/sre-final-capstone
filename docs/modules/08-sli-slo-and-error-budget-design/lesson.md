# Module 08: SLI/SLO and Error Budget Design

## Learning Objectives

By the end of this module you will be able to:

1. Define Service Level Indicator (SLI), Service Level Objective (SLO), and error budget and explain how they relate to each other.
2. Identify critical user journeys for the OpsBridge platform and map them to SLIs.
3. Calculate error budgets from SLO targets and time windows.
4. Calculate burn rate from an error rate and an SLO target.
5. Design an appropriate alert policy based on burn rate thresholds.
6. Write a complete SLI/SLO specification document.
7. Write an error budget review document that explains consumption and remaining budget.
8. Write a reliability decision record explaining an SRE tradeoff.
9. Produce an executive-facing reliability summary.

---

## Plain-English Explanation

### Service Level Indicators (SLIs)

An SLI is a measurement of service behavior from the user's perspective. It answers the question: "Is this request a good one or a bad one?"

For an API, a good request might be one that:
- Returns a successful HTTP status code (2xx or 3xx).
- Returns a response within 500 milliseconds.

An SLI is typically expressed as a ratio: the number of good events divided by the total number of events. This ratio, expressed as a percentage, gives you a measurement of how reliably the service is performing.

Examples of well-formed SLIs:
- "Percentage of API requests returning a 2xx or 3xx response within 500ms over a 5-minute window."
- "Percentage of authentication requests completing without error over a 1-hour window."
- "Percentage of scheduled batch jobs completing successfully within their scheduled window."

SLIs should measure what users care about, not what servers care about. Users care about getting responses. Servers care about CPU. A user never reports "the CPU was too high" — they report "the page was slow" or "my request failed."

### Service Level Objectives (SLOs)

An SLO is a target for an SLI. It says: "We want our SLI to be at or above this value, measured over this time window."

Example: "99.5% of API requests should be good events over a rolling 30-day window."

This is a promise to yourself about how reliably you intend to operate the service. It is not a promise to customers (that would be an SLA — Service Level Agreement), but it is the internal engineering target from which reliability work is prioritized.

Key properties of a good SLO:
- It is specific (names the SLI, the target percentage, and the time window).
- It is achievable (based on historical data and engineering capacity).
- It is meaningful (tied to a real user journey, not a random infrastructure metric).
- It is reviewed regularly (the target should evolve as the service matures).

### Error Budgets

The error budget is the amount of unreliability permitted within the SLO window. It is the complement of the SLO target.

**Formula:**
```
Error budget = (1 - SLO target) × window in minutes
```

**OpsBridge API Example:**
- SLO target: 99.5% (0.995)
- Window: 30 days = 30 × 24 × 60 = 43,200 minutes
- Error budget = (1 - 0.995) × 43,200 = 0.005 × 43,200 = **216 minutes**

This means: over the next 30 days, the OpsBridge API is permitted to have up to 216 minutes worth of bad request rate before breaching its SLO. If requests fail at 100% for 216 minutes, the budget is gone.

The error budget is not just a number — it is a policy tool. Engineering teams use the error budget to make decisions:
- If budget is healthy (much remains), teams can take more risk: deploy faster, experiment, run load tests.
- If budget is low (most is consumed), teams should reduce risk: freeze non-essential changes, investigate reliability issues, focus on stability.
- If budget is exhausted, the SLO is breached: the team should stop feature work and focus exclusively on reliability.

### Burn Rate

Burn rate measures how fast the error budget is being consumed relative to the expected rate.

**Formula:**
```
Burn rate = current error rate / (1 - SLO target)
```

Where error rate = fraction of bad events (e.g., 0.01 = 1% error rate).

A burn rate of 1.0 means the error budget will be consumed at exactly the rate that would exhaust it by the end of the window — neither faster nor slower.

A burn rate above 1.0 means the budget is being consumed faster than permitted. If the burn rate stays at 2.0 for the entire 30-day window, the budget will be exhausted in 15 days.

**OpsBridge API Example:**
- SLO target: 99.5%, so (1 - SLO) = 0.005
- Current error rate: 1% (0.01)
- Burn rate = 0.01 / 0.005 = **2.0**

A burn rate of 2.0 is significant but not immediately catastrophic. It would exhaust the budget in 15 days.

- Error rate: 5% (0.05)
- Burn rate = 0.05 / 0.005 = **10.0**

A burn rate of 10.0 is severe. At this rate, the 216-minute budget would be exhausted in 21.6 minutes.

---

## Why This Matters for SRE Work

SLOs are the mathematical foundation of SRE decision-making. Without them, reliability discussions are qualitative: "the system feels slow" or "we've had a lot of incidents lately." With SLOs and error budgets, reliability discussions are quantitative: "we have consumed 60% of our error budget in 10 days and are on track to breach."

The error budget policy converts SLOs from measurements into governance. It answers: "When should we slow down feature delivery in favor of reliability work?" The answer is: when the error budget is consumed faster than expected.

This is not about perfection. A 99.5% SLO explicitly acknowledges that 0.5% of requests will fail. That is a design decision, not a failure. The error budget is the mechanism for making that tradeoff explicit and observable.

---

## Capstone Context

OpsBridge has eight services. For this module, you will design SLIs and SLOs for the critical user journeys of the platform:

1. **API Request Success** (SYN-SVC-002): The primary user-facing journey. Target: 99.5% success rate over 30 days.
2. **Authentication Success** (SYN-SVC-001): Users must be able to log in. Target: 99.9% success rate over 30 days.
3. **Scheduled Job Completion** (SYN-SVC-006): Batch processing must complete within window. Target: 99.0% success rate over 30 days.

You will calculate error budgets for each, design burn rate alerts, and produce an SLI/SLO specification document and an error budget review.

The data file `labs/sample-data/slo-windows.csv` contains historical window data. The file `labs/sample-data/metrics.csv` contains the raw error rate measurements you will use for calculations.

---

## Mental Model

Think of the error budget as a piggy bank that resets every 30 days. You start with a full piggy bank. Every minute of degraded service costs you coins. You can spend coins intentionally (risky deployments, load tests, maintenance windows) or accidentally (incidents, bugs, misconfigurations). When the piggy bank is empty, you stop spending until it refills.

The SLO is the size of the piggy bank. A 99.5% SLO gives you 216 minutes of coins in 30 days. A 99.9% SLO gives you only 43.2 minutes — a much smaller piggy bank, requiring much more careful spending.

The burn rate is how fast you are pulling coins out. A burn rate of 1 is sustainable. A burn rate of 10 empties the piggy bank ten times faster than expected.

Good SRE practice is about managing the piggy bank deliberately: knowing how full it is, knowing how fast it is draining, and making decisions accordingly.

---

## Beginner Example

Suppose your service processes 1,000 requests per hour. Your SLO is 99% over 30 days. That means:
- Error budget = (1 - 0.99) × (30 × 24 × 60) = 0.01 × 43,200 = 432 minutes of budget.
- You can tolerate up to 432 minutes where some requests fail, or equivalently, up to 1% of all requests failing on average.

In one hour, 1,000 requests × 1% = 10 errors are within budget. If you suddenly see 100 errors in an hour (10%), your burn rate = 10% / 1% = 10.0. You are consuming the budget 10× faster than the sustainable rate.

At burn rate 10.0, your 432-minute budget would last: 432 / 10 = 43.2 minutes from when the problem started. If you do not fix it, you breach your SLO within the hour.

---

## Operational Example

At 14:23 UTC, the SYN-INC-001 incident began. SYN-SVC-002 returned 503 errors to 40% of requests. Let us calculate the burn rate and budget impact.

- SLO target: 99.5%
- (1 - SLO): 0.005
- Error rate during incident: 40% = 0.40
- Burn rate: 0.40 / 0.005 = **80.0**

A burn rate of 80.0 is catastrophic. The 216-minute monthly budget would be exhausted in: 216 / 80 = 2.7 minutes.

The incident lasted 47 minutes. Error consumption during incident:
- Budget consumed = 47 minutes × (burn rate 80.0 / 30-day window in minutes contribution)
- Simpler: during 47 minutes of 40% error rate, the budget impact equals: 47 × 40% = 18.8 minutes of "100% error equivalent" budget consumed.
- Alternatively: the bad events ratio was 0.40 for 47 minutes, consuming 0.40 × 47 = 18.8 equivalent budget minutes.

After this incident, 18.8 of 216 budget minutes were consumed — 8.7% of the monthly budget in one 47-minute event.

This calculation would appear in an error budget review document and would inform the burn rate alert design (specifically: an alert on burn rate > 14.4 would give the team a 15-minute warning before the budget was exhausted).

---

## Common Mistakes

**Mistake 1: Confusing SLI with SLO.**
An SLI is the measurement. An SLO is the target. "99.5% of requests succeed" is an SLO. "The ratio of successful requests to total requests" is the SLI.

**Mistake 2: Setting SLOs at 100%.**
A 100% SLO has zero error budget. Any single failure breaches it. This is impractical for any real system and creates perverse incentives (teams will hide incidents rather than report them). The correct approach is to set the SLO at the highest level that is achievable and meaningful, accepting that some failures are permissible.

**Mistake 3: Setting SLOs too low without evidence.**
An SLO of 90% for an API gateway is very generous — it allows 4,320 minutes of failure per month. This is unlikely to reflect actual user expectations. SLO targets should be calibrated against historical data and user tolerance.

**Mistake 4: Measuring the wrong thing.**
An SLI that measures server-side CPU is not a user-facing measurement. SLIs must measure user-impacting dimensions: availability, latency, correctness.

**Mistake 5: Not tracking error budget consumption.**
An SLO without error budget tracking is just a dashboard metric. The power of the error budget comes from tracking consumption and using it to make decisions. If you do not review the budget weekly, you will not know when it is about to be exhausted.

**Mistake 6: Burn rate alerts that are too sensitive or too late.**
An alert on burn rate > 1.0 will fire almost constantly (any degradation triggers it). An alert on burn rate > 100.0 fires only in catastrophic scenarios. The right thresholds depend on how much warning time you want. A common pattern is a two-tier alert: fast-burn alert (high burn rate, short window) for catastrophic situations, and slow-burn alert (moderate burn rate, longer window) for sustained degradation.

**Mistake 7: Treating SLOs as SLAs.**
An SLO is an internal target. An SLA is a contractual promise to customers with financial penalties. SLOs should be stricter than SLAs, so that the SLA is breached only after the SLO has been consistently missed. Confusing the two leads to teams treating SLO breaches as minor issues when they should be treated as signals of approaching SLA violations.

---

## Evidence You Must Produce

This module requires two evidence artifacts:

**Evidence Artifact: `sli-slo-spec.md`**
A complete SLI/SLO specification document covering at least three critical user journeys. For each, include: the SLI definition, the SLO target and window, the error budget calculation, and the rationale for the chosen target.

**Evidence Artifact: `error-budget-review.md`**
An error budget review document showing: current budget consumption for each SLO, burn rate analysis, incidents that consumed budget, and recommendations for budget policy.

Both artifacts are listed as required items in the Final Evidence Packet (Module 12).

---

## Summary

SLIs, SLOs, and error budgets form the quantitative language of SRE. SLIs measure what users experience. SLOs set the reliability target. Error budgets make the permitted unreliability explicit and provide a governance mechanism for balancing feature velocity with reliability investment. Burn rates tell you how fast the budget is draining and enable proactive alerting before an SLO is breached. For OpsBridge, the API gateway SLO of 99.5% over 30 days produces an error budget of 216 minutes — a meaningful number that drives alert design, incident prioritization, and deployment policy. The SYN-INC-001 incident consumed approximately 18.8 minutes of that budget, demonstrating how a single incident translates to a real budget impact.

---

## Math Reference

For easy reference during lab work:

```
Error budget (minutes) = (1 - SLO target) × window_in_minutes

Window in minutes:
  30 days = 43,200 minutes
  28 days = 40,320 minutes
  7 days  =  10,080 minutes

Burn rate = error_rate / (1 - SLO target)

Time to budget exhaustion = budget_remaining / (burn_rate × rate_of_consumption)
Simplified: time_to_exhaustion (minutes) = budget_remaining / (burn_rate - 1) × ... 

More practical formula:
  If error rate is constant at rate r, and SLO allows (1-s):
  Budget exhausted in: budget_minutes / (r / (1-s)) minutes = budget_minutes × (1-s) / r
  
OpsBridge API reference:
  SLO: 99.5%
  Budget: 216 minutes per 30 days
  At 1% error rate: burn rate = 2.0, budget lasts 15 days
  At 5% error rate: burn rate = 10.0, budget lasts 3 days
  At 40% error rate (SYN-INC-001): burn rate = 80.0, budget lasts ~2.7 minutes
```
