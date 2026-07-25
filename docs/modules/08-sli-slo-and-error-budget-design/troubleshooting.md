# Module 08 Troubleshooting Guide: SLI/SLO and Error Budget Design

---

## Mistake 1: Calculating Error Budget as a Percentage Instead of Minutes

**Symptom:**
The learner writes "the error budget is 0.5%" instead of "the error budget is 216 minutes." When asked to explain the budget impact of SYN-INC-001, they cannot connect the 47-minute incident to a budget figure.

**Likely Cause:**
The learner is calculating (1 - SLO target) and stopping there, treating the resulting fraction as the budget itself. The error budget as a fraction is useful conceptually but not operationally useful for comparing against incident durations.

**Inspection Step:**
Check whether the error budget calculation in the learner's document includes the multiplication by the window in minutes:
```
Error budget = (1 - SLO target) × 43,200
             = 0.005 × 43,200
             = 216 minutes
```
If the learner stopped at `0.005` or wrote `0.5%`, the multiplication step was missed.

**Fix:**
Re-do the calculation, remembering to multiply by the window size in minutes. The result should always be in minutes, not a percentage. The percentage `(1 - SLO target)` is an intermediate step, not the final answer.

**Prevention Note:**
Always label units in your calculations. If the result of your error budget formula is a dimensionless number less than 1, you have not yet converted to minutes. The final answer must have units of "minutes" to be operationally meaningful.

---

## Mistake 2: Confusing Burn Rate with Error Rate

**Symptom:**
The learner calculates burn rate as "the current error rate" — they write "burn rate = 1.0% = 0.01" for a service with a 1% error rate, without dividing by the allowed error rate. They then cannot explain why the burn rate matters relative to the SLO.

**Likely Cause:**
The learner has memorized the term "burn rate" but skipped the division step in the formula. They are treating burn rate as a synonym for error rate.

**Inspection Step:**
Check the burn rate formula used:
```
Correct: Burn rate = error_rate / (1 - SLO_target)
Wrong:   Burn rate = error_rate
```
For a 99.5% SLO with 1% error rate, the correct burn rate is 0.01 / 0.005 = 2.0, not 0.01.

**Fix:**
Re-apply the formula. Explain: burn rate tells you how many times faster than sustainable the budget is being consumed. A burn rate of 2.0 means the budget will run out in half the time it should. A burn rate of 1.0 is exactly sustainable. Error rate alone doesn't tell you this — you need the comparison against the allowed rate.

**Prevention Note:**
Think of burn rate as a multiplier relative to the budget baseline. If you are at burn rate 1.0, you are "spending" exactly one budget unit per budget unit of time. If the number you calculated is the same as the error rate in percentage form (e.g., 1% = 0.01), you forgot the division.

---

## Mistake 3: Writing an SLI That Is Not User-Facing

**Symptom:**
The learner writes an SLI like: "The proportion of time that CPU utilization is below 80%." This is a resource utilization metric, not a user-facing SLI. The review document is marked down for using an incorrect SLI.

**Likely Cause:**
The learner knows SLIs should be measurements, but has not internalized the constraint that SLIs must measure user-impacting behavior. CPU and memory are easy to measure but measure server health, not user experience.

**Inspection Step:**
For each SLI the learner defined, ask the test question: "If this SLI is poor (e.g., 50%), would a user definitely be experiencing a problem?" If the answer is "not necessarily," the SLI is not user-facing enough. CPU at 95% doesn't mean users are seeing errors. An error rate of 50% definitely means users are seeing errors.

**Fix:**
Replace the infrastructure SLI with a user-facing equivalent. For an API: error rate or latency. For a batch processor: job completion rate. For an auth service: login success rate. The measurement must be "good event / total event" where "good" is defined from the user's perspective.

**Prevention Note:**
Before writing an SLI, answer this question first: "What would a user say was wrong if this service degraded?" The answer to that question is your SLI. If the answer is "my request failed," the SLI is error rate. If the answer is "the page was slow," the SLI is latency.

---

## Mistake 4: Setting the Burn Rate Alert Threshold Too Low

**Symptom:**
The learner sets the fast-burn alert threshold at burn rate > 1.1, reasoning that "any burn rate above 1.0 means the budget is being consumed." The alert analysis section notes this would generate significant noise.

**Likely Cause:**
The learner understands that burn rate > 1.0 means overconsumption, but does not account for the operational cost of alerting on every minor overconsumption. A burn rate of 1.1 means the budget drains in 27 days instead of 30 — a slow creep, not a crisis.

**Inspection Step:**
For any fast-burn alert, calculate: "At this threshold, how long would the budget last before exhaustion?" For a fast-burn alert, the answer should be 15–30 minutes. For a slow-burn alert, the answer should be days to a week.
- Burn rate 1.1: budget lasts 30/1.1 = 27.3 days — not a fast burn.
- Burn rate 14.4: budget lasts 30/14.4 = 2.08 days — too slow for "fast burn" at the full budget level, but at a per-minute rate it gives 15 minutes of warning for a fresh budget.

**Fix:**
Design fast-burn thresholds by working backwards from how much warning time you want. For 15 minutes of warning on a 216-minute budget:
```
Threshold = budget_minutes / warning_minutes = 216 / 15 = 14.4
```
The fast-burn threshold should be much higher than 1.0.

**Prevention Note:**
Fast-burn alerts detect catastrophic situations (incident-level burn). Slow-burn alerts detect sustained degradation. The two tiers should have meaningfully different thresholds. If your fast-burn and slow-burn thresholds are close together (e.g., 1.1 and 1.5), you have not designed two distinct tiers.

---

## Mistake 5: Omitting the Reliability Decision Record From the SLI/SLO Spec

**Symptom:**
The learner's `sli-slo-spec.md` contains correct SLI definitions, SLO targets, and error budget calculations, but lacks a section explaining the reasoning behind key design choices. The document reads as a table of values with no narrative.

**Likely Cause:**
The learner treated the spec as a mathematical output rather than a design document. They calculated the values correctly but did not explain the decisions embedded in those values (why 99.5% and not 99.9%, why 30 days and not 7 days, why the Scheduler has a lower target than the API gateway).

**Inspection Step:**
Look for a section named "Reliability Decision Record" or "Rationale" or "Design Decisions" in the spec. If no such section exists, or if it exists but only says "because this is the SLO target," the reasoning is absent.

**Fix:**
Add a Reliability Decision Record section. For each major design choice, write 2–3 sentences explaining: what options were considered, what was chosen, and why. Example: "The API Request Success SLO is set at 99.5% rather than 99.9%. A 99.9% target would reduce the error budget to 43.2 minutes — insufficient to absorb a single routine deployment plus one minor incident per month. 99.5% provides 216 minutes of budget, which historical data shows is achievable while allowing normal operational activity."

**Prevention Note:**
An SLI/SLO spec without a decision record is incomplete. Future engineers who inherit the spec need to understand why the targets were chosen, not just what they are. Without this context, they may change targets arbitrarily or interpret SLO breaches incorrectly.
