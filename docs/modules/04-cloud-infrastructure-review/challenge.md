# Module 04 Challenges — Cloud Infrastructure Review

Complete these challenges after finishing the lab. Each challenge builds on the previous one.

---

## Beginner Challenge

**Title:** Write a resource owner responsibility matrix

**What to do:**

From `cloud-resources.csv`, extract every resource and its owner. Create a responsibility matrix that shows what each owner (platform_lead, sre_oncall, security_reviewer) is responsible for, grouped by environment and resource type.

Create the file `labs/evidence/04-cloud-infrastructure-review/owner-responsibility-matrix.md`.

Structure it as three sections — one per owner — with each section showing:
- The resources that owner is responsible for
- The total monthly cost of those resources (sum of `cost_usd_monthly`)
- Any security or availability findings tied to their resources

Then write a one-paragraph summary for each owner assessing: is this owner's portfolio of resources in good shape? What are the top two things that owner needs to remediate?

**Why this matters:**

In a real organization, cloud resources are distributed across multiple teams. When a security or availability finding is identified, the question "who owns this and who has to fix it?" is the first thing the incident or security team asks. A pre-built responsibility matrix answers that question in seconds rather than requiring an investigation.

**Minimum acceptable answer:**

All three owners represented. Resource list is accurate (matches cloud-resources.csv). Monthly cost totals are correct. Each owner has a two-finding remediation note that references specific resource IDs.

---

## Intermediate Challenge

**Title:** Quantify the cost of downtime for SYN-CR-002

**What to do:**

SYN-CR-002 (opsbridge-db-prod) has no high availability configuration. A primary database failure requires manual intervention for recovery. Create a downtime cost analysis for this resource.

Create the file `labs/evidence/04-cloud-infrastructure-review/downtime-cost-analysis.md`.

Make the following assumptions (document them in your analysis):
- Mean time to detect (MTTD) a silent database failure (process crash, not full node failure): 5 minutes, based on monitoring alert latency from metrics-collector
- Mean time to respond (MTTR) for a manual database recovery with no HA: 45 minutes minimum
- Total downtime window without HA: 50 minutes
- OpsBridge is used by an internal operations team of 40 analysts, each earning a fully-loaded cost of $95/hour

Calculate:
1. The number of analyst-hours lost during the 50-minute outage (40 analysts × 50/60 hours)
2. The cost of lost analyst productivity (analyst-hours × $95/hour)
3. The monthly cost of enabling HA on opsbridge-db-prod (estimate: 2× current cost = $420/month for a second replica)
4. How many months of HA cost are covered by avoiding a single 50-minute outage

Write a recommendation paragraph: based on this analysis, is HA justified? What additional cost factors should `platform_lead` consider?

**Why this matters:**

SREs frequently need to make the business case for reliability investments. "We should add HA because it is safer" is a claim. "One HA-preventable outage costs more than six months of HA infrastructure" is evidence. The ability to quantify the cost of downtime and compare it to the cost of prevention is one of the most valuable skills an SRE brings to an organization.

**Minimum acceptable answer:**

All four calculations present with correct arithmetic. Assumptions clearly stated. Recommendation paragraph names a specific resource ID, a specific decision-maker (platform_lead), and at least one additional cost factor not included in the calculation (for example: SLA penalties, user trust, incident response engineering time, post-mortem costs).

---

## Advanced Challenge

**Title:** Write a 30-day remediation roadmap

**What to do:**

Based on your security risk findings from the lab, write a prioritized 30-day remediation roadmap for the OpsBridge cloud infrastructure. The roadmap must be realistic: not every finding can be remediated in 30 days, and some findings require planning, approval, or coordinated work.

Create the file `labs/evidence/04-cloud-infrastructure-review/remediation-roadmap.md`.

Structure the roadmap as three phases:

**Phase 1 — Immediate actions (Days 1–7):** Findings that can be remediated by a single engineer without downtime and without extended change approval. Example: disabling public read on SYN-CR-006, reviewing what is in the bucket, and verifying access logs.

**Phase 2 — Planned changes (Days 8–21):** Findings that require a change record, coordination across teams, or a maintenance window. Example: enabling encryption at rest on SYN-CR-008 requires re-provisioning the database; this needs platform_lead approval, a migration plan, and a staging-environment validation.

**Phase 3 — Strategic improvements (Days 22–30):** Findings that require architectural decisions, budget approval, or long-lead planning. Example: adding HA to SYN-CR-002 is a significant cost and architectural change requiring business justification and a failover test plan.

For each finding in each phase, specify:
- The resource ID and finding
- Who is responsible for the remediation (platform_lead, sre_oncall, or security_reviewer)
- The prerequisite (what needs to happen before this can be done)
- The success criterion (how you know the remediation is complete)

**Why this matters:**

A prioritized roadmap is the deliverable that turns a security audit into organizational action. Without a roadmap, a list of findings sits in a document and nothing happens. A roadmap with owners, prerequisites, and success criteria can be tracked in a ticket system, reviewed in sprint planning, and verified in the next audit cycle.

**Minimum acceptable answer:**

All three phases present with at least two findings each. Each finding has owner, prerequisite, and success criterion. Phase 1 items are genuinely low-effort (do not include database re-provisioning in Phase 1). Phase 3 items have a business justification component. The roadmap does not require the learner to have SYN-CR-006 remediated in Phase 1 while simultaneously addressing HA in Phase 1 — the prioritization must be realistic.

---

## Stretch Challenge

**Title:** Design a cloud inventory monitoring alert

**What to do:**

The current cloud review is a point-in-time snapshot. In a production environment, the configuration of these resources can change at any time — a team member could enable public read on a bucket, a TLS certificate could expire overnight, or a backup policy could be accidentally disabled.

Design a monitoring strategy that would automatically detect configuration drift and security regressions in the OpsBridge cloud resources.

Create the file `labs/evidence/04-cloud-infrastructure-review/cloud-monitoring-design.md`.

For each of the six findings from your security risk list, design one monitoring check:

1. A description of what the check monitors (the specific cloud resource attribute)
2. The alert condition (what value or state triggers the alert)
3. The alert severity (page immediately, ticket only, or weekly report)
4. The alert recipient (who gets paged: platform_lead, sre_oncall, or security_reviewer)
5. The remediation link or runbook reference in the alert body

Then write a one-paragraph assessment of the difference between reactive (post-incident) cloud review and proactive (continuous) cloud monitoring. What would have caught SYN-CR-006's public read exposure earlier if this monitoring had been in place?

**Why this matters:**

Manual quarterly cloud reviews catch findings that have existed for months. Automated continuous monitoring catches them within minutes. The design skill — knowing what to monitor, at what threshold, with what alert routing — is what separates an SRE who reacts to cloud incidents from one who prevents them. This challenge asks you to bridge the gap between the manual review you just did and the automated monitoring that should replace it.

**Minimum acceptable answer:**

Six monitoring checks, one per finding. Each check has all five components. Alert severities are calibrated (a public read exposure on a prod bucket is "page immediately," not "weekly report"). The assessment paragraph names at least one specific date that the monitoring would have caught the SYN-CR-006 finding earlier, based on the `last_change` date in the CSV.
