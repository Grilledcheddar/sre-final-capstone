# Module 11 Quiz: Cost and Operational Risk Review

Answer every question. For short-answer questions, write 2–4 sentences. Show your arithmetic for any calculation questions.

---

**Question 1.**
What does "over-provisioned" mean in the context of cloud infrastructure?

A. A resource is running at more than 100% CPU utilization.
B. A resource is configured with more capacity than its current workload requires, resulting in unnecessary cost.
C. A resource has exceeded its service quota and cannot scale further.
D. A resource is serving traffic from multiple regions simultaneously.

---

**Question 2.**
SYN-CR-005 is a 3-node staging cluster that costs $95/month and handles approximately 10% of production traffic. If the cluster is right-sized to 1 node at a cost of $35/month, what is the monthly saving?

A. $60/month
B. $95/month
C. $35/month
D. $30/month

---

**Question 3.**
What is "operational toil" in the SRE definition?

A. Any work that involves fixing production incidents.
B. Work that is manual, repetitive, automatable, and scales with the size of the system — consuming engineering time without producing lasting improvements.
C. The process of writing runbooks and operational documentation.
D. The cost of on-call rotations and after-hours alerts.

---

**Question 4.**
The OpsBridge manual secret rotation process takes approximately 30 engineer hours per year. If implementing automation requires 20 hours of upfront engineering work, what is the payback period in years?

A. 0.67 years (approximately 8 months)
B. 1.5 years
C. 20 years
D. 0.25 years

---

**Question 5.**
What is the difference between a cost driver and a waste candidate?

A. A cost driver is a resource that is too expensive; a waste candidate is a resource that is inexpensive but unreliable.
B. A cost driver is a large, legitimate cost that supports a critical workload; a waste candidate is a cost that is disproportionate to the value it provides and can be reduced or eliminated.
C. A cost driver is a resource billed by the hour; a waste candidate is a resource billed by the month.
D. A cost driver cannot be optimized; a waste candidate can be decommissioned immediately without any risk.

---

**Question 6.**
The `SYN-SVC-005_NotificationQueueDepth` alert fires 34 times per month. In every case, it resolves automatically within 3 minutes and no incident is created. What should the team do with this alert?

A. Keep the alert as-is because alert coverage is always valuable.
B. Convert the alert into a SEV-2 incident ticket on each firing to ensure proper tracking.
C. Tune the alert threshold to reduce or eliminate non-actionable firings, or convert it to a warning-level notification that does not page the on-call engineer.
D. Delete the alert permanently because it has never resulted in an incident.

---

**Question 7.**
What is quota risk in the context of cloud operations?

A. The risk that cloud provider pricing will increase and the budget will be exhausted.
B. The risk that a service limit will be reached, preventing new resource creation and potentially causing an outage when the system tries to auto-scale.
C. The risk that too many engineers have access to cloud billing dashboards.
D. The risk of exceeding the number of allowed API calls to a monitoring tool.

---

**Question 8.**
How should the remediation roadmap for OpsBridge prioritize between the following two items: (A) resize SYN-CR-005 staging cluster from 3 to 1 node — saves $60/month, 2 hours of effort, low risk; and (B) audit and potentially decommission SYN-CR-008 staging database — saves $55/month, 5 hours total effort, medium risk.

A. Prioritize B first because the total savings are nearly the same and the database is a security concern.
B. Prioritize A first (Immediate roadmap section) and B second (Medium-Term, after investigation). A has lower risk and lower effort.
C. Do both simultaneously to save engineering time.
D. Defer both to next quarter because neither saves more than $100/month.

---

**Question 9.**
What does "anonymized production data" risk mean when considering whether to decommission the staging database SYN-CR-008?

A. The staging database contains production customer data that was not properly anonymized, creating a compliance liability.
B. The staging database may contain data derived from production that, even if anonymized, may be required for compliance audits or incident investigations. Decommissioning without auditing could destroy data that cannot be recovered.
C. The staging database is encrypting data using a production key, creating a key management conflict.
D. The staging database has been accidentally exposed to production traffic, meaning the data in it is no longer synthetic.

---

**Question 10.**
How would you present cost findings to `platform_lead` in a way that supports a decision?

A. Share the full `costs.csv` file and let `platform_lead` draw their own conclusions.
B. Write a 10-page detailed analysis covering every resource, every alert, and every optimization opportunity in equal depth.
C. Provide an executive summary with total spend, 3-month trend, top 3 drivers, identified waste with savings estimates, and a prioritized remediation roadmap — so the decision-maker can see the key information in under 5 minutes.
D. Send a Slack message saying "we're spending $943/month, let me know if you want details."

---

## Answer Key

**Q1: B** — Over-provisioned means the resource has more capacity (nodes, CPU, memory, storage) than the workload actually uses. SYN-CR-005 is a clear example: 3 nodes sized for production capacity, running a staging workload at 10% of production traffic. The excess capacity is paid for but delivers no additional value.

**Q2: A** — $95 (current) minus $35 (1-node optimized cost) = $60/month saving. The full $95 (B) would only apply if the cluster were completely decommissioned. The $35 (C) is the optimized cost, not the saving. $30 (D) is not derived from the scenario data.

**Q3: B** — The SRE definition of toil requires all four characteristics: manual, repetitive, automatable, and scaling with the system. Writing runbooks (C) is documentation work and does not automatically meet all four criteria. Fixing production incidents (A) is incident response, not toil in the SRE sense. On-call costs (D) are a budget item, not the definition of toil.

**Q4: A** — Upfront investment: 20 hours. Annual return: 30 hours. Payback period = 20/30 = 0.67 years ≈ 8 months. After 8 months, the automation is producing a net positive return. Option B (1.5 years) incorrectly inverts the ratio. Option C (20 years) confuses hours with years. Option D (0.25 years) is not supported by the math.

**Q5: B** — A cost driver is large but justified — the production cluster ($380) is expensive because production reliability requires it. A waste candidate is disproportionate — the staging cluster ($95) is sized for production but handles only 10% of traffic. Option D is wrong because some waste candidates require investigation before decommission, not immediate deletion.

**Q6: C** — An alert that fires 34 times per month and is never actionable is consuming on-call attention without producing value. The correct response is to tune the threshold (raise it so the alert only fires under conditions that require action) or convert it to a non-paging warning. Keeping it as-is (A) perpetuates alert fatigue. Creating SEV-2 tickets (B) would generate 34 low-value tickets per month. Deleting it permanently (D) may remove coverage that is needed — tuning is preferred over deletion unless the alert is confirmed to measure nothing meaningful.

**Q7: B** — Quota risk is specifically about service limits. When a hard quota is reached, new resource creation fails. Auto-scaling groups that cannot launch instances during a traffic spike will cause service degradation or outage. Pricing risk (A), access control risk (C), and API rate limits on monitoring tools (D) are real concerns but are not the definition of quota risk in cloud operations.

**Q8: B** — A is Immediate because it has low risk, known effort (2 hours), and no investigation required. B belongs in Medium-Term because the investigation (auditing database contents) must happen before any decommission action, and the investigation itself takes 4 hours before any money is saved. Prioritizing A and B simultaneously (C) is acceptable but misses the point that B cannot be resolved this week — the investigation determines whether decommission is safe. Deferring both (D) forgoes $60/month in easy savings.

**Q9: B** — Staging databases sometimes receive data copies from production for testing purposes. If those copies were anonymized (names replaced, emails hashed, etc.) but not completely removed, the database may contain data that is subject to data retention or audit requirements. Deleting it without first auditing what is inside could destroy data that a regulator asks for in an audit or that an incident investigator needs. The risk is data loss and compliance exposure, not a security breach per se.

**Q10: C** — An effective cost presentation for a decision-maker is concise, structured, and action-oriented. Total spend, trend, top drivers, identified waste, and a roadmap — these are the five elements that allow a decision-maker to approve or redirect the optimization plan. Dumping the raw CSV (A) provides data but no analysis. A 10-page report (B) may be thorough but is not digestible in a decision meeting. A Slack message (D) provides no supporting data for a decision.
