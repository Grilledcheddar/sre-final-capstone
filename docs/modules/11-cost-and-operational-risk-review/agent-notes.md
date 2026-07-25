# Agent Notes: Module 11 — Cost and Operational Risk Review

---

## How to Expand This Module

### Adding Real Cost Trend Analysis

The current module provides a static 3-month cost increase figure (22%, from $773 to $943). An expansion would provide month-by-month cost data in `costs.csv` (or a separate `cost-history.csv`) with one row per resource per month, allowing learners to calculate the trend per resource, identify which resources grew and which stayed flat, and build a cost trend chart. This gives learners practice with the analytical skill of identifying the source of cost growth rather than just the total.

Adding a `cost_delta_pct` column and requiring learners to answer: "Which specific resource is responsible for the largest absolute dollar increase over the 3-month period?" adds a meaningful analytical step that does not require new infrastructure.

### Adding a Quota Review Step

The current module does not include a quota review. A natural extension is a `quota-usage.csv` file with columns: `quota_name`, `resource_type`, `current_usage`, `quota_limit`, `utilization_pct`, `region`. Learners would identify any quota above 70% utilization and write a short recommendation for each: "Request a limit increase for X quota before hitting the ceiling at current growth rate."

This requires adding a lab step between the current Steps 4 and 5 and updating the `COST_REVIEW_TEMPLATE.md` to include a quota status section.

### Adding a FinOps Tagging Review

Cloud cost optimization depends on resource tagging — every resource tagged with owner, environment, service, and cost center allows accurate attribution and chargebacks. An expansion track could include a `resource-tags.csv` with some resources missing required tags, and ask learners to identify which resources are untagged and write a tagging remediation plan. This bridges cost analysis with governance practices.

---

## Sample Data Requirements

The following files must be present in `labs/sample-data/` for this module to function as written.

**`costs.csv`** — required columns:
- `resource_id`: string (e.g., `SYN-CR-001`)
- `resource_name`: string (e.g., `Production Cluster`)
- `type`: string (e.g., `kubernetes-cluster`, `managed-database`, `cdn`, `object-storage`)
- `monthly_cost_usd`: float (e.g., `380.00`)
- `utilization_pct`: float or empty (e.g., `0.10` for 10%)
- `environment`: string (`production`, `staging`, `dev`)
- `owner`: string or empty
- `note`: string (brief explanation or empty)

Required entries (minimum):
- SYN-CR-001: $380, production, 3-node Kubernetes cluster
- SYN-CR-002: $210, production, managed database
- SYN-CR-005: $95, staging, 3-node Kubernetes cluster, utilization ~0.10
- SYN-CR-008: $55, staging, managed database, no encryption flag, no owner
- SYN-CR-007: $31, production, CDN, cache hit rate ~0.12
- All remaining resources should sum to $943 total

The 3-month cost trend (+22%) should be represented either as a `previous_monthly_cost_usd` column or as a note in the executive summary template, since the current module does not include a separate cost-history file.

**`alerts.csv`** — required columns:
- `alert_name`: string (e.g., `SYN-SVC-005_NotificationQueueDepth`)
- `service`: string
- `fires_per_30_days`: integer
- `incident_created`: boolean or integer (count of incidents created from this alert in the period)
- `avg_resolution_minutes`: float
- `actionable`: boolean
- `threshold`: string or float

Required entry: `SYN-SVC-005_NotificationQueueDepth` with 34 fires, 0 incidents created, avg resolution 3 minutes, actionable = false.

**`labs/templates/COST_REVIEW_TEMPLATE.md`** — must include sections:
- Executive Summary
- Top Cost Drivers (table)
- Waste Candidates (table with current cost, optimized cost, saving, effort, risk)
- Toil Inventory (table with source, current volume, automation approach, effort)
- Remediation Roadmap (Immediate / Short-Term / Medium-Term subsections)
- Cost Trend Analysis

---

## What Not to Change

**Total monthly cost ($943)**: This figure appears in the lesson, lab, challenge, solution, and quiz. It is also referenced in Module 12 as the cost baseline against which remediation improvements are measured. Changing it requires updating all six files.

**SYN-CR-005 savings ($60/month from 3 nodes to 1 node)**: This specific calculation (3 × $31.67/node vs 1 × $35/node, roughly — the exact numbers should reconcile to $95 current and $35 optimized) appears in the Intermediate Challenge solution, the lab, the quiz, and the roadmap in the solution. Changing the node count or unit cost requires updating all references.

**Toil volumes**: The three toil figures (30 hours/year for secret rotation, 2.2 hours/month for deployment validation, 2.8 hours/month for alert triage) appear in the lab and solution. They are derived from specific assumptions stated in the lab. If the deployment cadence or secret count changes, the toil calculations change.

**SYN-CR-008 decommission requirement**: Every file in this module that mentions SYN-CR-008 includes an explicit statement that investigation is required before decommission. This constraint is central to the module's pedagogical purpose (teaching that data infrastructure requires more caution than compute infrastructure). Do not remove this constraint from any file.

**`platform_lead`'s "just delete it all" statement in the Stretch Challenge**: This statement is intentionally provocative — it is a teaching scenario, not a realistic characterization of `platform_lead`. The challenge exists to test whether learners can push back with technical rigor. Do not soften the statement into something the learner can simply agree with.

---

## Quality Checklist

- [ ] `costs.csv` contains all required entries and sums to $943 total.
- [ ] `alerts.csv` contains the `SYN-SVC-005_NotificationQueueDepth` entry with 34 fires and 0 incidents.
- [ ] The quiz has exactly 10 numbered questions with a complete answer key.
- [ ] The troubleshooting guide has exactly 5 problems, each with Symptom, Likely Cause, Inspection Step, Fix, and Prevention sections.
- [ ] The lesson covers all six required topics: cost drivers, idle/waste resources, quota risk, operational toil, alert fatigue, and remediation roadmap.
- [ ] The lab references `python tools/capstoneops.py costs` as the starting command.
- [ ] The staging cluster savings calculation ($95 → $35 = $60/month) is consistent across lesson, lab, challenge, and solution.
- [ ] The staging database (SYN-CR-008) is explicitly marked as requiring investigation in every file that mentions decommission.
- [ ] The solution explicitly distinguishes "easy savings" (staging cluster resize) from "risky savings" (staging database decommission without investigation).
- [ ] No real billing account data, real cloud region names, or real pricing data appears in any file.
- [ ] The challenge has exactly four levels: Beginner, Intermediate, Advanced, Stretch.
- [ ] Evidence artifact names in the lab match Module 12 expectations (`COST_REVIEW_TEMPLATE.md`, `cost-remediation-roadmap.md`).
