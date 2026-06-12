# Module 11 Challenges: Cost and Operational Risk Review

Work through each challenge in order. Use `labs/sample-data/costs.csv`, `labs/sample-data/incidents.csv`, and `labs/sample-data/alerts.csv` as your primary data sources.

---

## Beginner Challenge

**Prompt:**

Open `labs/sample-data/costs.csv` and identify the three highest-cost resources in the OpsBridge environment.

For each of the three:

1. State the resource ID, resource name, type, and monthly cost.
2. Explain in 3–4 sentences why this resource costs what it does. What type of infrastructure is it? What workload does it support? Is the cost appropriate for its role, or does it look out of line?
3. State whether you would classify it as a **cost driver** (large, legitimate cost that supports a critical workload) or a **waste candidate** (cost that may be reducible without losing value).

After completing the three entries, answer this question in 2–3 sentences: If you could only optimize one of the three resources to reduce costs, which would you choose and why?

---

## Intermediate Challenge

**Prompt:**

Using the waste candidates identified in the lab (SYN-CR-005 staging cluster, SYN-CR-008 staging database, and SYN-CR-007 CDN delivery), calculate the total potential monthly savings if all three optimizations are implemented.

For each optimization:

1. **Current cost**: State the current monthly cost from `costs.csv`.
2. **Optimized cost**: State the estimated monthly cost after optimization (for SYN-CR-005: 1 node instead of 3; for SYN-CR-008: decommissioned; for SYN-CR-007: improved cache policy reduces egress cost).
3. **Monthly saving**: Current cost minus optimized cost.
4. **Engineer hours required**: Estimate how many hours it would take to implement this optimization. Justify your estimate.
5. **Payback period in hours**: How many months of savings would it take to recover the engineer hours invested? (Use a notional $150/hour loaded engineer cost for the calculation.)

Build a summary table and calculate the total monthly savings across all three.

After the table, write a one-paragraph recommendation for which optimization to do first, second, and third, explaining the priority ordering.

---

## Advanced Challenge

**Prompt:**

Write a cost remediation roadmap for OpsBridge covering three time horizons. Format the roadmap so that `platform_lead` can read it in 5 minutes and understand what is being done, who is doing it, and when it will be complete.

**Immediate — This Week (low risk, quick wins):**

Include: SYN-CR-005 staging cluster resize, CDN cache policy update, SYN-SVC-005 alert tuning.

For each:
- State the specific action (not a vague direction — name the configuration change, the target state, or the command category).
- Name the owner.
- Estimate effort in hours.
- State the expected outcome (savings in dollars per month or hours per month).

**Short-Term — This Month (moderate effort, medium risk):**

Include: Secret rotation automation, CI/CD deployment manifest validation (readiness probe check).

For each:
- State the specific automation approach (what tool, what pipeline step, what enforcement mechanism).
- Name the owner.
- Estimate effort in days.
- State the risk reduction in addition to the toil reduction.

**Medium-Term — Next Quarter (investigation required first):**

Include: SYN-CR-008 staging database — investigate before decommission.

For this item:
- State what investigation is required before any action can be taken.
- Name the investigation owner and the decommission decision owner.
- State the condition under which decommission can proceed and the condition under which an alternative action (encrypt and retain, or migrate data) should be chosen instead.

---

## Stretch Challenge

**Prompt:**

After you present the cost review findings, `platform_lead` says:

> "The staging environment costs $150/month — that's the cluster plus the database. Let's just delete everything and save the money. We don't need a staging environment, people can test in production."

Write a structured response that is respectful, professional, and technically rigorous. Your response must address:

1. **The data risk**: SYN-CR-008 (staging database) has no documented owner and no encryption. Before any data store is deleted, its contents must be audited. What specific risks exist if the database contains anonymized production data and is deleted without a backup?

2. **The operational risk of removing staging**: The staging environment serves as the test environment for deployments before they reach production. SYN-INC-001 was caused by a deployment without readiness probe validation. If staging is removed, where does that validation happen? What happens to the deployment pipeline without a pre-production environment?

3. **The alternative path**: Instead of deleting everything, propose a 3-step decommission checklist for the staging environment that ensures: no data is lost, no pipelines are broken, and the cost reduction is still achieved safely. Write the checklist in a format that `platform_lead` can approve and assign to `sre_oncall` to execute.

4. **The business case for staging**: In 3–5 sentences, make the case that a right-sized staging environment (1 node, $35/month) is worth retaining, not because it is required by policy, but because the cost of the next deployment-caused incident (47-minute outage, 8.7% SLO budget consumed, postmortem overhead) is likely to exceed the annual cost of maintaining a staging environment where such errors are caught first.

Write 250–350 words total.
