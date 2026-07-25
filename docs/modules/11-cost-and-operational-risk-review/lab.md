# Lab 11: Cost and Operational Risk Review — OpsBridge

## Goal

Analyze the OpsBridge cloud cost data, identify waste candidates and operational toil, calculate potential savings, and produce a completed cost review template with a prioritized remediation roadmap. All artifacts must be portfolio-quality and internally consistent with the scenario data.

---

## Prerequisites

- Completed Module 10 (Security Review) — the staging database finding (SYN-CR-008, no encryption) was first identified in Module 10 and reappears here as a cost-and-risk candidate.
- Access to `labs/sample-data/costs.csv`.
- Access to `labs/sample-data/incidents.csv` and `labs/sample-data/alerts.csv` for toil identification.
- `python tools/capstoneops.py costs` must complete without error before beginning Step 1.

---

## Synthetic Data Notice

All cost figures in this lab are synthetic. The $943 total monthly cost, individual resource costs, and savings estimates are constructed to reflect a realistic small-to-medium cloud environment. No real billing account, cloud provider pricing, or actual organization's cost data is used. The resource identifiers (SYN-CR-001 through SYN-CR-009) are synthetic and do not correspond to real infrastructure.

---

## Scenario Recap

OpsBridge has been running without a cost review for the past quarter. Total monthly spend has increased 22% over three months (from approximately $773/month to $943/month) without a corresponding increase in traffic or user base. `platform_lead` has asked for a cost review to identify optimization opportunities before the next budget cycle. Your task is to analyze the cost data, identify waste candidates, quantify toil, and build a remediation roadmap.

---

## Step-by-Step Lab

### Step 1: Run the Cost Analysis Tool

Run the OpsBridge cost analysis tool:

```
python tools/capstoneops.py costs
```

The tool output will display:
- Monthly cost by resource, sorted descending.
- Month-over-month cost trend for the last 3 months.
- Flagged resources: any resource where cost-per-request exceeds a threshold or where utilization is below a minimum threshold.
- Total monthly spend.

Review the output before proceeding. The tool output is part of your evidence.

---

### Step 2: Identify the Top 3 Cost Drivers

Open `labs/sample-data/costs.csv`. Columns: `resource_id`, `resource_name`, `type`, `monthly_cost_usd`, `utilization_pct`, `note`.

Sort by `monthly_cost_usd` descending. Identify the three most expensive resources.

For each of the top 3, record:
1. The resource ID, name, and type.
2. The monthly cost.
3. The utilization percentage (if available).
4. Whether this cost is expected (legitimate for the resource's role) or potentially over-provisioned.

**Reference top 3:**

| Resource | Name | Type | Monthly Cost | Note |
|----------|------|------|-------------|------|
| SYN-CR-001 | Production Cluster | Kubernetes cluster (3 nodes) | $380 | Expected — production workload |
| SYN-CR-002 | Managed Database | Managed PostgreSQL | $210 | Expected — production database |
| SYN-CR-005 | Staging Cluster | Kubernetes cluster (3 nodes) | $95 | Over-provisioned — 10% of production traffic |

Document your analysis in `COST_REVIEW_TEMPLATE.md` under "Top Cost Drivers."

---

### Step 3: Identify Waste Candidates

Review the full `costs.csv` for resources that meet any of these criteria:
- Utilization below 30% (over-provisioned).
- Type is `staging` or `dev` but provisioned at production scale.
- No note indicating active use or owner.
- Cost exists but no traffic or job executions are recorded.

**Waste candidate 1 — SYN-CR-005 (Staging Cluster):**
- Monthly cost: $95
- Current configuration: 3 nodes (production scale)
- Utilization: approximately 10% of production traffic
- Savings opportunity: Reduce to 1 node → estimated $60/month savings
- Risk: Low — staging is not user-facing; test parallelism reduces but functional testing is unaffected

**Waste candidate 2 — SYN-CR-008 (Staging Database):**
- Monthly cost: $55
- Current configuration: Managed PostgreSQL instance (staging)
- Encryption: Disabled (also a security finding — SYN-RISK-004 from Module 10)
- Owner: None documented
- Savings opportunity: Decommission → $55/month savings if unused
- Risk: Medium — must audit contents before decommissioning; may contain anonymized production data

**Waste candidate 3 — CDN delivery (SYN-CR-007):**
- Monthly cost: $31
- Current cache hit rate: 12% (target: 60%+)
- Issue: Cache-control headers not set correctly on SYN-SVC-003 API responses; 88% of requests are cache misses, passing through to origin
- Savings opportunity: Improve cache policy → estimated $9/month savings (reducing origin egress cost)
- Risk: Low — cache policy changes are reversible and can be rolled back in minutes

For each waste candidate, record the potential savings, the confidence level (high/medium/low), and any prerequisites before optimization can proceed.

---

### Step 4: Identify Toil From Incident and Alert Data

Open `labs/sample-data/incidents.csv` and `labs/sample-data/alerts.csv` alongside your Module 09 and 10 notes.

**Toil source 1 — Manual secret rotation:**
The OpsBridge environment has six secrets that require quarterly rotation. Each rotation requires: generating a new secret, updating the secrets manager, updating all service references, restarting affected services, verifying connectivity, and documenting the rotation in the ticket system. Estimated time: 60–90 minutes per secret. At 4 rotations per year × 6 secrets × 75 minutes average = 30 engineer hours per year. This is automatable using secrets manager rotation policies.

Note from `costs.csv`: SYN-CR-009 (secrets management infrastructure) shows a $28/month cost but rotation automation has not been implemented — meaning the infrastructure is in place but the automation has not been configured.

**Toil source 2 — Manual deployment validation:**
Before SYN-INC-001, the team relied on human review of deployment manifests to catch configuration errors such as missing readiness probes. This review was inconsistently applied and failed to catch the error in `opsbridge-api:v2.1.0`. Post-incident, a manual checklist has been added to the change process, adding 15–20 minutes to every deployment. For the current deployment cadence (approximately 8 deployments per month), this is 2–2.7 hours of engineering time per month that should be replaced by automated CI/CD validation.

**Toil source 3 — Manual alert triage for flapping alerts:**
Review `labs/sample-data/alerts.csv` and identify any alert that fired more than 20 times in the past 30 days without generating an incident. The `SYN-SVC-005_NotificationQueueDepth` alert fired 34 times in the past 30 days; in every case, the alert resolved within 3 minutes without human intervention and no incident was created. This is a flapping alert. Each alert event requires `sre_oncall` to acknowledge and review it — even "non-actionable" acknowledgments consume attention during on-call rotations. At 34 events × 5 minutes average review time = 170 minutes (2.8 hours) of on-call attention per month consumed by a non-actionable alert.

For each toil source, record: description, current time cost (hours/month or hours/year), automation approach, and estimated time to implement the automation.

---

### Step 5: Calculate Total Potential Savings

Build a savings summary table:

| Optimization | Type | Estimated Saving | Confidence | Effort | Risk |
|-------------|------|-----------------|-----------|--------|------|
| SYN-CR-005 staging cluster resize | Cost reduction | $60/month | High | 2 hours | Low |
| SYN-CR-008 staging DB decommission | Cost elimination | $55/month | Medium | 4 hours (after investigation) | Medium |
| CDN cache policy fix (SYN-CR-007) | Cost reduction | $9/month | Medium | 2 hours | Low |
| Secret rotation automation | Toil elimination | ~30 hrs/year | High | 20 hours to implement | Low |
| CI/CD manifest validation | Toil elimination | ~2 hrs/month | High | 16 hours to implement | Low |
| Alert tuning (SYN-SVC-005) | Toil elimination | ~2.8 hrs/month | High | 1 hour | Low |

**Total cash savings (if all three cost reductions are realized):** $124/month (staging cluster + CDN improvement + staging DB if investigation confirms it is safe to decommission).

**Total toil savings (if all three automation improvements are implemented):** approximately 62 engineering hours per year — roughly 1.5 weeks of engineering time freed per engineer per year on a small team.

---

### Step 6: Fill Out the Cost Review Template

Using `labs/templates/COST_REVIEW_TEMPLATE.md`, complete all sections:

1. **Executive Summary**: Total monthly spend ($943), 3-month trend (+22%), top 3 cost drivers, total identified waste ($124/month maximum potential), total toil volume, overall efficiency rating (Healthy / At Risk / Needs Attention).

2. **Top Cost Drivers**: Table from Step 2 with justification for each.

3. **Waste Candidates**: Table from Step 3 with savings estimate, confidence, effort, and risk for each.

4. **Toil Inventory**: Table from Step 4 with current time cost, automation approach, and implementation effort for each.

5. **Remediation Roadmap**: Three time horizons (from Step 3 and 4 data):
   - Immediate (this week): SYN-CR-005 resize, CDN cache fix, alert tuning
   - Short-Term (this month): Secret rotation automation, CI/CD manifest validation
   - Medium-Term (next quarter): SYN-CR-008 investigation and potential decommission

6. **Cost Trend Analysis**: State what caused the 22% cost increase over 3 months. Reference the staging cluster (unchanged cost), identify whether any new resources were added, and note whether the trend is explainable or requires further investigation.

---

## Evidence to Save

- `labs/evidence/COST_REVIEW_TEMPLATE.md` (completed)
- `labs/evidence/cost-remediation-roadmap.md` (the three-horizon roadmap as a standalone document)

Both are required for Module 12.

---

## Cleanup

No infrastructure was provisioned during this lab. The `capstoneops.py costs` command is read-only. Ensure both evidence artifacts are saved to `labs/evidence/` before moving to Module 12.

---

## Production Translation

In a real cost review:
- Cost data comes from cloud provider billing APIs (AWS Cost Explorer, GCP Billing API, Azure Cost Management) with daily or hourly granularity, not from a static CSV file.
- Right-sizing recommendations are generated by tools like AWS Compute Optimizer, GCP Recommender, or third-party platforms (Spot.io, Kubecost, CloudHealth) that analyze utilization metrics over time.
- Toil measurement requires engineering managers to track how on-call time is spent — most organizations use tagging in PagerDuty or Opsgenie to categorize alert response time by alert type, then aggregate to find the noisiest and least-actionable alerts.
- Alert tuning is a continuous process. The first pass (eliminating obvious flapping alerts) takes 1–2 hours. The second pass (tuning thresholds for borderline alerts) requires 2–4 weeks of data collection after initial changes.
- The staging environment cost discussion (`platform_lead` says "just delete it all") reflects a real organizational dynamic. Engineers who understand data governance and decommission risk provide more value than those who simply execute the fastest cost reduction.
