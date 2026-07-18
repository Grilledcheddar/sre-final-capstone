# Module 08 Challenges: SLI/SLO and Error Budget Design

Work through each challenge in order. Challenges build on each other. Show your math for all calculations.

---

## Beginner Challenge

**Prompt:**

The OpsBridge Notification Service (SYN-SVC-005) currently has no SLO defined. You are asked to propose one.

Given:
- The service delivers notifications to users asynchronously.
- Historical data shows that over the last 90 days, the delivery success rate has been 98.2%, 97.8%, and 98.5% in three consecutive 30-day windows.
- The product team has said that users begin complaining when notification delivery drops below 97%.

Answer the following:

1. What SLO target would you propose and why?
2. Calculate the error budget in minutes for your proposed SLO over a 30-day window.
3. Write a one-sentence SLI definition for this service.

Show your arithmetic.

---

## Intermediate Challenge

**Prompt:**

It is day 15 of the current 30-day SLO window for the API Request Success SLO (99.5% target, 216-minute monthly budget).

The following events have occurred in the first 15 days:
- SYN-INC-001 (at day 5): 47 minutes of 40% error rate — consumed 18.8 budget minutes.
- Deployment at day 8: 12 minutes of 2% error rate — consumed 12 × 0.02 = 0.24 budget minutes.
- Noisy dependency at day 12: 90 minutes of 0.8% error rate — consumed 90 × 0.008 = 0.72 budget minutes.

Calculate:
1. Total budget consumed so far (sum of all three events).
2. Remaining budget.
3. At the current consumption rate (day 15 of 30), what fraction of the budget should have been consumed if consumption were linear? Are you ahead or behind?
4. The current burn rate based on the most recent 24-hour error rate of 0.3%.
5. How many days of budget remain at the current burn rate?

Show all work. Write a one-paragraph narrative summary of the budget status.

---

## Advanced Challenge

**Prompt:**

The OpsBridge `platform_lead` wants to implement an error budget policy. They want a written policy that governs:
- When teams may deploy changes to production.
- When a deployment freeze should be declared.
- How error budget is "earned back" after a breach.
- Who has authority to override the policy.

Write a complete **Error Budget Policy** document of 300–500 words. The policy must:
1. Reference the OpsBridge SLOs by name (use the API Request Success and Auth Success SLOs).
2. Define three thresholds: Healthy, At Risk, and Critical, with specific percentage values.
3. State what is permitted at each threshold level.
4. Define a breach condition and what happens when it is triggered.
5. Include an override clause (a named role who can override the policy with documented justification).
6. Be written in the style of a professional operational policy document, not a homework answer.

---

## Stretch Challenge

**Prompt:**

You have been asked to design an executive reliability summary for OpsBridge. The audience is non-technical senior leadership who want to know: "How reliable is our platform?" without reading dashboards or log files.

Design a one-page (approximately 300–400 words) **Monthly Reliability Report** format that:
1. Shows the SLO status for all three primary SLOs in plain language (not percentages or burn rates — translate them).
2. Summarizes any SLO breaches or near-misses in the past month.
3. Includes a traffic light status for each SLO (Green / Yellow / Red).
4. Includes one forward-looking statement per SLO (what is the reliability trend and what is planned to improve or maintain it).
5. States the overall reliability grade for the month (A through F, with a brief definition of each grade).

Write an example Monthly Reliability Report for the current OpsBridge SLO state (using data from the lab) in this format, populated with realistic synthetic values.

## ShopFleet Checkout SLO Defense

Prepare an interview-ready SLO defense for ShopFleet checkout. Define the critical user journey, the SLIs, the SLO targets, and the error budget policy for `checkout-api` and its dependencies.

Your answer must include:

- Availability, latency, error-rate, and successful-order SLIs
- Proposed SLO targets and windows with math
- Error budget burn alerting policy
- Developer and business stakeholder alignment plan
- Tradeoffs between stricter reliability targets, release velocity, cost, and operational load
- A 5-sentence executive summary suitable for a final presentation
