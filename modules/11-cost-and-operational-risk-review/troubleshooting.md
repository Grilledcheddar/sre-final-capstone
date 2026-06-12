# Module 11 Troubleshooting Guide: Cost and Operational Risk Review

---

## Problem 1: Identifying the Production Cluster (SYN-CR-001) as a Waste Candidate

**Symptom:**
The learner's `COST_REVIEW_TEMPLATE.md` lists SYN-CR-001 (Production Cluster, $380/month) as a waste candidate and recommends right-sizing it to reduce costs. The review suggests reducing the production cluster from 3 nodes to 1 node to match the staging cluster savings approach.

**Likely Cause:**
The learner applied the "largest cost = biggest optimization opportunity" heuristic, which is correct for identifying where to focus attention but incorrect for determining what to optimize. The production cluster is expensive because production workloads require capacity headroom, availability, and scale. The staging cluster is expensive *relative to its workload* — a meaningful distinction that the learner has missed.

**Inspection Step:**
Check whether the learner distinguished between the two clusters' utilization rates. SYN-CR-005 (staging) runs at approximately 10% of production traffic volume. SYN-CR-001 (production) runs at the traffic volume it is sized for. A useful test: ask "what happens if I reduce this resource?" For SYN-CR-001, the answer is "degraded reliability for real users." For SYN-CR-005, the answer is "slightly reduced parallelism in test runs." Only the latter is acceptable.

**Fix:**
Reclassify SYN-CR-001 as a cost driver, not a waste candidate. Add a justification: "This cluster serves production traffic for all SYN-SVC-001 through SYN-SVC-008 services. Reducing it below the current 3-node configuration without a corresponding traffic reduction or architecture change would reduce availability headroom and increase the risk of a capacity-related incident." Remove SYN-CR-001 from the savings calculation.

**Prevention:**
Before classifying any resource as a waste candidate, apply the test: "Does this resource serve production traffic or a user-facing workload?" If yes, it is a cost driver. Investigate cost drivers for architecture improvements (e.g., moving to spot instances, implementing autoscaling to reduce idle capacity), not for simple right-sizing.

---

## Problem 2: Recommending Immediate Decommission of SYN-CR-008 Without Investigation

**Symptom:**
The learner's remediation roadmap places SYN-CR-008 (staging database, $55/month) in the Immediate section with the action "decommission now." The learner's justification is that it has no documented owner, no encryption, and appears unused.

**Likely Cause:**
The learner correctly identified the cost and the security concern (no encryption) but incorrectly concluded that "unused and insecure" means "safe to delete immediately." No documented owner is a warning sign that the database's contents and dependencies have not been audited — not evidence that it is empty.

**Inspection Step:**
Look for an investigation step before the decommission recommendation. The lab explicitly states that SYN-CR-008 may contain anonymized production data. A database with no documented owner is more likely to contain forgotten data than a database with an active owner. The absence of an owner means no one is actively managing it — not that it is empty.

**Fix:**
Move SYN-CR-008 to the Medium-Term section. Add an investigation step as a prerequisite: "(1) List all tables and row counts in SYN-CR-008 to determine whether it contains data. (2) Search CI/CD pipeline configurations and test scripts for any database connection string referencing SYN-CR-008. (3) Check `audit-log.jsonl` for any access events to SYN-CR-008 in the last 90 days. Document the investigation outcome before proceeding." If the investigation is clean (no data, no active references, no recent access), decommission proceeds. If data is found, the team decides whether to archive or delete with appropriate sign-off.

**Prevention:**
Data stores require investigation before decommission. Non-data resources (load balancers, CDN rules, monitoring configurations) can be deleted with less risk, but database decommission is irreversible. The rule is: never delete a database without first auditing what is in it.

---

## Problem 3: Calculating Toil Cost as Zero Because It Is Not on the Cloud Bill

**Symptom:**
The learner's cost review template does not include a toil inventory section, or the section states: "Toil is not a cloud cost and does not belong in a cost review." The review focuses exclusively on infrastructure spend and ignores manual secret rotation, manual deployment validation, and the flapping alert.

**Likely Cause:**
The learner interpreted "cost review" as "cloud bill review." Toil costs do not appear on the cloud bill — they appear as engineering hours consumed by repetitive manual processes. This framing is technically correct about the cloud bill but misses the SRE definition of operational cost, which includes human time.

**Inspection Step:**
Look for a toil section in `COST_REVIEW_TEMPLATE.md`. If absent, check whether the learner discussed manual processes at all — even in the remediation roadmap. If the roadmap includes "automate secret rotation" or "add CI/CD validation" without any quantification of current toil, the learner partially understood the requirement but did not quantify the cost.

**Fix:**
Add a toil inventory table to the cost review. Quantify each toil source in hours per month or per year. Use the reference calculations from the lab: manual secret rotation (30 hours/year), manual deployment validation (2.2 hours/month), SYN-SVC-005 alert triage (2.8 hours/month). Convert to annual totals and state the combined opportunity: approximately 90 engineer hours per year that can be reclaimed through automation. Express this in dollar terms using the loaded engineer rate ($150/hour = $13,500/year) to make the business case legible to `platform_lead`.

**Prevention:**
A complete operational cost review covers two categories: infrastructure spend and engineering time spend. Toil is the engineering-time equivalent of infrastructure waste — it costs real money (in opportunity cost) and grows with the system if not automated. Any SRE-facing process that is manual, repetitive, and occurs more than twice per quarter is a candidate for toil quantification.

---

## Problem 4: Remediation Roadmap Organized by Effort Instead of Risk Priority

**Symptom:**
The learner's remediation roadmap places alert tuning and CDN cache policy fix in the Immediate section (both 1–2 hours), the staging cluster resize in the Short-Term section ("requires a change ticket"), and the staging database in the Immediate section ("quick database drop"). The ordering is driven by perceived effort, not by savings potential or risk.

**Likely Cause:**
The learner treated "immediate" as "fast" and "short-term" as "takes more steps." In a cost remediation roadmap, time horizons should reflect both effort and risk. A 2-hour change with $60/month saving belongs in Immediate regardless of whether it requires a change ticket. A 4-hour database decommission belongs in Medium-Term because investigation must precede it, not because it is hard.

**Inspection Step:**
Check whether the savings amounts in the Immediate section are justified relative to the time horizon assignments. If the $60/month staging cluster saving is in Short-Term while a $9/month CDN fix is in Immediate, the ordering does not reflect value. Cross-check: does the staging cluster resize have a prerequisite that makes it impossible to do this week? If not, it belongs in Immediate.

**Fix:**
Re-organize by: (1) first sort by savings potential or risk reduction; (2) then check whether any prerequisites exist that prevent Immediate action; (3) place in the earliest time horizon where all prerequisites are met. SYN-CR-005 resize has no prerequisites and $60/month saving — Immediate. CDN fix has no prerequisites and $9/month saving — Immediate. SYN-CR-008 has a 4-hour investigation prerequisite — Medium-Term (start investigation in Short-Term, decommission in Medium-Term if investigation is clean).

**Prevention:**
Build the roadmap from the savings/risk register, not from effort estimates. Start with the highest-value, lowest-risk items. Only defer to a later time horizon if a genuine prerequisite (investigation, dependency, change review) requires more time. Effort alone is not a reason to defer a low-risk, high-value item.

---

## Problem 5: Presenting Findings Without a Business Context for Leadership

**Symptom:**
The learner's completed cost review consists of: a cost table (raw data from `costs.csv`), a list of savings opportunities (without prioritization), and a technical roadmap written for an SRE audience. When asked "how would you present this to `platform_lead`?", the learner submits the same document without any executive summary or restructuring.

**Likely Cause:**
The learner produced a technically correct analysis but did not adapt the output for the decision-making audience. `platform_lead` needs to make a decision — approve the remediation plan, allocate engineer time, or redirect resources. A raw data table and a technical roadmap do not give `platform_lead` what they need to make that decision in 5 minutes.

**Inspection Step:**
Check whether the cost review includes an executive summary with: total spend, 3-month trend, total identified waste in dollars per month, total toil savings in hours per year, and a clear recommendation (what to do first and why). If the review starts with the raw data table, the executive audience need is not met.

**Fix:**
Add an executive summary section at the top. Format: "OpsBridge total monthly cloud spend is $943, up 22% over three months. We have identified $124/month in infrastructure savings opportunities and 90 hours/year in toil reduction opportunities. The two highest-value, lowest-risk actions this week are: (1) resize SYN-CR-005 staging cluster from 3 to 1 node — saves $60/month, 2 hours of engineering time; (2) tune SYN-SVC-005 alert threshold — saves 2.8 hours/month of on-call attention, 1 hour to implement. Recommendation: approve these two actions for this week. A full remediation roadmap follows."

**Prevention:**
Before submitting any analysis document, read the first paragraph as if you are the decision-maker who has 5 minutes. Ask: "Do I know what is happening, what the options are, and what I should approve?" If not, add an executive summary. Technical depth belongs in the body of the document; the decision-enabling summary belongs at the top.
