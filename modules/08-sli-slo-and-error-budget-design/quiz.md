# Module 08 Quiz: SLI/SLO and Error Budget Design

Show your work for all calculation questions.

---

## Section A: Multiple Choice

**Question 1.**
Which of the following is a correctly formed SLI?

A. "The server should have 99.9% uptime."
B. "The proportion of API requests that return a 2xx status code within 500ms."
C. "CPU utilization should not exceed 80% during peak hours."
D. "We will respond to incidents within 15 minutes."

---

**Question 2.**
The OpsBridge API has an SLO of 99.5% over 30 days. What is the error budget in minutes?

A. 43.2 minutes
B. 432 minutes
C. 216 minutes
D. 21.6 minutes

---

**Question 3.**
The current error rate for SYN-SVC-002 is 2.0%. The SLO target is 99.5%. What is the burn rate?

A. 1.0
B. 2.0
C. 4.0
D. 0.5

---

**Question 4.**
A burn rate of 1.0 means:

A. The error budget will be exhausted immediately.
B. The error budget is being consumed at exactly the rate that would exhaust it at the end of the window.
C. The service is currently meeting its SLO target exactly.
D. The error rate equals the SLO target.

---

**Question 5.**
Which of the following is the most appropriate SLI for a batch processing service?

A. CPU utilization of the batch processing pods.
B. The proportion of scheduled batch jobs that complete successfully within their scheduled time window.
C. The number of pod restarts per hour in the batch processing deployment.
D. The total number of batch jobs processed per day.

---

**Question 6.**
An SLO of 100% is problematic because:

A. It is too easy to achieve and provides no meaningful target.
B. It creates zero error budget, making any failure an immediate SLO breach.
C. It cannot be measured accurately by any monitoring system.
D. It conflicts with the four golden signals framework.

---

**Question 7.**
What is the primary purpose of an error budget policy?

A. To give engineering managers a way to penalize on-call engineers for incidents.
B. To govern when teams may deploy and when to prioritize reliability work over features.
C. To set the maximum number of incidents allowed per quarter.
D. To determine compensation for on-call engineers based on uptime.

---

**Question 8.**
SYN-INC-001 lasted 47 minutes with a 40% error rate. How many minutes of budget did it consume from the API SLO (99.5% target)?

A. 47.0 minutes
B. 18.8 minutes
C. 8.7 minutes
D. 216 minutes

---

**Question 9.**
What distinguishes an SLO from an SLA?

A. An SLO uses percentages; an SLA uses absolute counts.
B. An SLO is an internal engineering target; an SLA is a contractual promise to customers.
C. An SLO applies to APIs; an SLA applies to databases.
D. An SLO covers availability; an SLA covers latency.

---

**Question 10.**
A fast-burn alert for the API SLO (99.5%, 216-minute budget) is set at burn rate > 14.4 with a 5-minute window. This threshold means:

A. The alert fires only when the SLO has already been breached.
B. The alert fires when the current error rate is 14.4% above the SLO threshold.
C. At this burn rate, the 216-minute budget would be exhausted in approximately 15 minutes.
D. The alert fires exactly 14.4 minutes before the SLO window closes.

---

## Section B: Short Answer

**Question 11.**
Explain in your own words why a team with a healthy error budget should feel comfortable making risky deployments, while a team with an exhausted error budget should not.

**Question 12.**
Write the SLI definition for the Auth Service (SYN-SVC-001) in one complete sentence. Your definition must specify: what events are measured, what makes an event "good," and over what window.

**Question 13.**
A service has an SLO of 99.9% over 30 days. What is the error budget in minutes? (Show your work.)

**Question 14.**
Why is it important to set SLO targets based on historical data rather than on idealized aspirations?

---

## Section C: Calculation Problems

**Question 15.**
The OpsBridge Scheduler (SYN-SVC-006) has the following SLO: 99.0% of batch jobs complete successfully over a 30-day window.

Given:
- Window: 30 days = 43,200 minutes
- Current error rate: 2.5% (0.025)

Calculate:
a) The error budget in minutes.
b) The current burn rate.
c) If this burn rate is sustained, how many days until the budget is exhausted?

Show all work.

---

**Question 16.**
Fill in the missing values in the error budget table:

| SLO | Target | (1 - Target) | Window (min) | Budget (min) |
|-----|--------|--------------|--------------|--------------|
| API Request Success | 99.5% | 0.005 | 43,200 | **A** |
| Auth Success | 99.9% | **B** | 43,200 | **C** |
| Scheduled Job | **D** | 0.010 | 43,200 | 432 |
| Notification Delivery | 98.0% | 0.020 | 43,200 | **E** |

Values to find: A, B, C, D, E.

---

## Section D: Scenario Questions

**Question 17.**
It is day 20 of a 30-day SLO window. The API Request Success SLO has a 216-minute budget. So far, 180 minutes have been consumed.

a) What percentage of the budget has been consumed?
b) At what status threshold is this (Healthy / At Risk / Critical)?
c) What operational actions should be taken based on this status?
d) If the current burn rate is 1.8 for the remaining 10 days, will the SLO be breached?

Show the calculation for part (d).

---

**Question 18.**
You are designing a burn rate alert for the Auth Service SLO (99.9% target, 43.2-minute budget). You want a fast-burn alert that would give the team 10 minutes of warning before the budget is exhausted.

a) What burn rate threshold gives a 10-minute warning?
b) What window would you set for the alert?
c) Write the full alert specification in the format from the lab.

---

## Section E: Decision Justification

**Question 19.**
The product team is pushing to increase deployment frequency from once per week to twice per day. The engineering team is concerned about error budget impact. Using the OpsBridge API SLO (99.5%, 216-minute budget), construct an argument for how the team could evaluate whether this deployment frequency increase is safe from a reliability perspective.

Your answer should: reference the error budget, reference burn rate, and propose a specific check the team should perform before each deployment.

---

**Question 20.**
`platform_lead` asks you: "We've been at 99.8% API success rate for the last 6 months. Should we raise our SLO from 99.5% to 99.8%?"

Write a response of 100–150 words that addresses: the tradeoff involved, the impact on error budget, and what additional information you would want before making a final recommendation.

---

## Answer Key

**Q1: B** — An SLI is a measurement expressed as a ratio of good events. Option B is correctly formed: it identifies the event type (API requests), the measurement (return 2xx within 500ms), and is implicitly a ratio (proportion). Options A and C are SLO-like statements. Option D is a response time objective, not an SLI.

**Q2: C** — (1 - 0.995) × 43,200 = 0.005 × 43,200 = 216 minutes. This is the core formula from the lesson.

**Q3: C** — Burn rate = 0.02 / 0.005 = 4.0. The error rate (2%) divided by the allowed error rate (0.5%) = 4.0x.

**Q4: B** — Burn rate 1.0 means the budget is being consumed at exactly the sustainable rate. It does not mean the SLO is met exactly — it means the rate of consumption equals the rate that would exhaust the budget precisely at window end.

**Q5: B** — SLIs must measure user impact. For batch processing, the user cares whether jobs complete successfully and on time. CPU and pod restarts are infrastructure metrics. Total count is a volume metric, not a reliability metric.

**Q6: B** — A 100% SLO means zero error budget. Any single failing request is an SLO breach. This is operationally unworkable and incentivizes hiding incidents.

**Q7: B** — The error budget policy converts the budget from a metric into a governance mechanism. It answers the question "what do we do based on budget status?" for deployment, feature work, and reliability investment.

**Q8: B** — Budget consumed = 47 min × 0.40 error rate = 18.8 minutes. This is the "equivalent 100% error" method: 40% errors for 47 minutes equals 18.8 minutes of complete outage in terms of budget impact.

**Q9: B** — SLO is internal; SLA is contractual. SLOs should be stricter than SLAs so that internal action is taken before a customer commitment is violated.

**Q10: C** — At burn rate 14.4, the budget would be exhausted in 216/14.4 = 15 minutes. The fast-burn alert fires early enough to allow intervention before breach.

**Q11:** A healthy error budget means the team has tolerance remaining for things to go wrong. A risky deployment that causes 15 minutes of elevated errors is acceptable if 150 minutes of budget remain. An exhausted budget means every additional minute of degradation pushes the SLO further into breach territory — the team has no cushion. The budget translates the abstract concept of "reliability target" into a concrete resource that can be spent or saved, giving teams a rational basis for deployment risk decisions.

**Q12:** Example: The proportion of HTTP requests to `auth.opsbridge.example.test` that return a non-5xx response code within 1 second, measured over rolling 5-minute windows aggregated across the 30-day SLO window.

**Q13:** Error budget = (1 - 0.999) × 43,200 = 0.001 × 43,200 = **43.2 minutes**. A 99.9% SLO is very tight — only 43.2 minutes of allowed degradation per month.

**Q14:** Aspirational SLOs that exceed historical performance are not achievable without engineering investment. Setting a 99.9% SLO on a service that historically runs at 98.5% will result in immediate and continuous SLO breach, which creates policy paralysis (permanent deployment freeze, permanent reliability sprint). SLOs should represent a target the team can realistically hit while also driving continuous improvement.

**Q15:**
a) Error budget = (1 - 0.990) × 43,200 = 0.010 × 43,200 = **432 minutes**
b) Burn rate = 0.025 / 0.010 = **2.5**
c) Time to exhaustion: 432 minutes budget / burn rate 2.5 × (rate of consumption adjustment) — simplified: at burn rate 2.5, the budget runs out in 30/2.5 = **12 days**. The team has 18 days remaining in the window but only 12 days of budget at current burn rate. Budget will be exhausted 6 days before the window closes.

**Q16:**
A: 216 (0.005 × 43,200)
B: 0.001 (1 - 0.999)
C: 43.2 (0.001 × 43,200)
D: 99.0% (1 - 0.010 = 0.990, so 99.0%)
E: 864 (0.020 × 43,200)

**Q17:**
a) 180/216 = 83.3% consumed
b) Critical (>80%)
c) All non-emergency deployments should be frozen. `sre_oncall` and `platform_lead` must approve any change. The team should investigate what consumed the budget and implement fixes.
d) Remaining budget: 216 - 180 = 36 minutes. At burn rate 1.8, additional consumption in 10 days: the sustainable rate would consume 216 × (10/30) = 72 minutes over 10 days; at burn rate 1.8, consumption is 72 × 1.8 = 129.6 minutes. But only 36 remain. 129.6 > 36, so **yes, the SLO will be breached** if burn rate 1.8 is sustained for 10 days.

**Q18:**
a) Target: budget exhausted in 10 minutes. Budget = 43.2 min. Burn rate needed to exhaust in 10 min: 43.2 / 10 = 4.32. So alert threshold = burn rate > 4.32.
b) Window: 5 minutes (short window to detect fast burn quickly).
c) Alert spec: Name: SYN-SVC-001_SLO_FastBurn | Threshold: burn rate > 4.32 | Window: 5 minutes | Severity: critical | Owner: sre_oncall | Rationale: At burn rate 4.32, the 43.2-minute Auth SLO budget would be exhausted in 10 minutes, giving the team a 10-minute window to intervene.

**Q19:** Strong answer: Before each deployment, calculate the "deployment burn allowance" — how much error budget can be spent on this deployment before triggering a policy response. With 216 minutes total and current consumption at, say, 30% (65 minutes consumed), the team has 151 minutes remaining. A deployment that causes 5% error rate for 10 minutes consumes 0.5 budget minutes — trivial. A deployment that causes 10% error rate for 30 minutes consumes 3 budget minutes — acceptable. The team should define a deployment error budget cap per deployment (e.g., no single deployment may consume more than 20 budget minutes), implement burn rate monitoring during rollout, and use automated rollback if the burn rate exceeds a threshold. This translates the abstract deployment frequency question into a concrete budget math question.

**Q20:** Strong answer: Raising the SLO from 99.5% to 99.8% reduces the error budget from 216 minutes to 86.4 minutes — a 60% reduction in permitted downtime. Before recommending this change, I would want to know: (1) the root cause distribution of the current 0.2% error rate — if most errors come from controllable sources that are being fixed, 99.8% may be achievable; if they come from external dependencies, they are harder to control; (2) whether any upcoming planned maintenance windows would consume the smaller budget before new improvements are in place; and (3) what the customer SLA is — if the SLA is 99.5%, setting the internal SLO at 99.8% makes sense as a buffer, but it tightens operational constraints significantly.
