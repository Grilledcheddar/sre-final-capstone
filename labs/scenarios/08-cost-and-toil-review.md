# Scenario 08 — Cost and Toil Review

**Scenario ID:** SYN-SCEN-008
**Estimated Time:** 45–60 minutes
**Difficulty:** Intermediate
**Role Context:** You are the SRE lead. platform_lead has escalated a concern: the OpsBridge monthly cloud bill grew 22% over three months with no single change to explain it. You are asked to investigate, identify waste, and produce a prioritized remediation plan with supporting evidence.

---

## Background

OpsBridge is a cloud-hosted platform running on Kubernetes with managed PostgreSQL, object storage, a CDN, and supporting cloud services. Costs were stable through February 2026, then began climbing:

| Month | Total Bill | Change |
|-------|-----------|--------|
| March 2026 | $773 | baseline |
| April 2026 | $858 | +$85 (+11.0%) |
| May 2026   | $943 | +$85 (+9.9%) |

**Three-month cumulative growth: +$170/month (+22%)**

Traffic during this period grew approximately 4%. Cost growth outpaced traffic growth by roughly 5.5x. That gap requires explanation.

In parallel, the SRE team has identified recurring manual tasks that consume significant on-call hours each month. These toil items are in scope for this review alongside the cost analysis.

---

## Current State

- **May 2026 total cloud bill:** $943
- **Three-month cost growth:** +22% (+$170/month)
- **Traffic growth over same period:** ~4%
- **Cost-to-traffic growth ratio:** ~5.5x (cost growing much faster than usage)
- **Known toil tasks consuming engineer time this month:** manual secret rotation, manual deployment validation, manual certificate renewal

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|----------|------|-----------------|
| Cost report | `data/costs.csv` | Monthly cost by service, category, and resource for March–May 2026 |
| Change records | `data/change-records.md` | All change tickets for the review period including SYN-CHANGE-001, SYN-CHANGE-004, SYN-CHANGE-007, SYN-CR-009 |
| Cloud inventory | `data/cloud-inventory.csv` | All cloud resources with size, tags, utilization notes, and encryption status |
| Metrics | `data/metrics.csv` | CPU and memory utilization by service, May 2026 average and p95 |

**costs.csv rolled-up totals (May 2026):**

| Category | Monthly Cost | % of Bill |
|----------|-------------|-----------|
| Compute (Kubernetes nodes) | $475 | 50.4% |
| Database (PostgreSQL) | $265 | 28.1% |
| Network / CDN | $53 | 5.6% |
| Observability | $22 | 2.3% |
| Object storage | $10 | 1.1% |
| Other | $118 | 12.5% |
| **Total** | **$943** | **100%** |

**Compute detail:**
- Production API nodes (3 × standard): $285/month (justified by prod traffic)
- Production frontend node (1 × standard): $95/month (justified)
- Staging cluster (3 × standard): $285/month — **flag for review**

**Database detail:**
- Production PostgreSQL primary: $95/month (justified)
- Production PostgreSQL replica: $115/month (justified; added for read scaling SYN-CHANGE-004)
- Staging PostgreSQL: $55/month — **flag for review** (no encryption noted)

**CDN detail:**
- CDN data transfer: $31/month at 38% cache hit rate

**Relevant change records:**
- **SYN-CHANGE-001** (2026-03-14): Staging cluster scaled from 1 node to 3 nodes for Q2 load test. Load test completed 2026-03-31. No scale-down change record exists.
- **SYN-CHANGE-004** (2026-04-02): Production DB replica added for read scaling.
- **SYN-CHANGE-007** (2026-04-18): CDN enabled for frontend assets.
- **SYN-CR-009** (2026-05-01): Secret rotation deferred; manual process requires engineer to schedule and execute rotation for 6 secrets across 3 services.

**Known toil items:**

| Toil Task | Frequency | Estimated Engineer Time | Current Process |
|-----------|-----------|------------------------|-----------------|
| Manual secret rotation | Monthly | 2 hours/month | Engineer manually updates 6 secrets across 3 services |
| Manual deployment validation | Per deploy | 45 min/deploy (~4 deploys/month = 3 hrs/month) | Engineer manually checks health endpoints post-deploy |
| Manual certificate renewal | Every 90 days | 1.5 hours/cycle (~0.5 hrs/month amortized) | Manual cert request and deployment |

**Total estimated toil: ~5.5 engineer-hours/month**

---

## Learner Task

Work through the following in order:

1. **Build a cost breakdown table** from costs.csv. Identify the top two cost categories and their percentage of the May bill.

2. **Identify waste candidates.** For each candidate resource, state: monthly cost, specific evidence of waste (from costs.csv and change-records.md), whether it is safe to act on immediately or requires investigation first, and why.

3. **Analyze operational toil.** For each toil item in the evidence, state: current monthly engineer cost (in hours), a specific automation approach using tools already present in the platform, and the risk of that automation.

4. **Produce a prioritized remediation plan** with at least three line items. Each item must include: action, estimated monthly savings, risk level (low/medium/high), and recommended timeline.

5. **Calculate total recoverable cost** from your plan. Express as both a dollar range and a percentage of the May bill.

6. **Write an executive narrative paragraph** (3–5 sentences) suitable for inclusion in the monthly platform briefing.

Complete your output in `labs/evidence/015-cost-review.md` using the `COST_REVIEW_TEMPLATE.md`.

---

## Required Output

| Output | File Location | Template |
|--------|--------------|----------|
| Cost and toil review | `labs/evidence/015-cost-review.md` | `labs/templates/COST_REVIEW_TEMPLATE.md` |

The completed review must contain: cost breakdown table, waste candidate analysis (minimum: staging cluster, staging DB, CDN), toil inventory with automation proposals, prioritized remediation plan, total recoverable savings estimate, and executive narrative.

---

## Decision Required

**Which cost optimizations deliver the most value with the least disruption?**

The answer must distinguish between:
- Resources safe to act on immediately (low disruption, evidence clear)
- Resources requiring investigation before action (medium disruption, data classification or load testing needed)
- Resources to monitor but not touch yet (insufficient evidence)

---

## Hints

1. The staging cluster was scaled up for a load test (SYN-CHANGE-001, 2026-03-14). The load test completed on 2026-03-31. Search change-records.md for a corresponding scale-down ticket. If none exists, that is the finding.

2. Compute at 50% of the bill is the dominant category, but not all compute is equal. Staging compute serving 10% of the load at production capacity is a different problem than over-provisioned production compute.

3. CDN cache hit rate of 38% is below the typical 60%+ baseline for static assets. Before estimating savings, identify *why* the hit rate is low — cache-control headers and TTL configuration are the most common causes.

4. The staging DB (SYN-CR-009 context: no encryption noted) should not be decommissioned without data classification first. The correct action is: classify data, then decide. Never recommend decommission of a database you have not classified.

5. Toil and cost interact. Manual deployment validation (45 min/deploy) is both engineer time and a reliability risk — the SYN-INC-001 incident happened partly because there was no automated readiness check. Automation addresses both concerns simultaneously.

6. Express savings as a range when the data does not support precision. A range is more credible than false precision.

---

## Expected Reasoning Path

**Step 1 — Build the cost table.**
Read costs.csv. Compute category totals. Identify compute ($475, 50.4%) and database ($265, 28.1%) as the top two categories, together representing 78.5% of the bill.

**Step 2 — Investigate compute.**
Drill into compute detail: production API ($285) + frontend ($95) = $380 justified. Staging cluster = $285. Staging cluster is 3 nodes at the same per-node cost as production. Check change-records.md: SYN-CHANGE-001 shows scale-up on 2026-03-14 for a load test that ended 2026-03-31. No scale-down record found. Finding: staging cluster is over-provisioned by at least 2 nodes since April 2026. Conservative saving: reduce to 1 node = 2 nodes × $95 = $190/month gross. Adjusted for headroom for CI/CD and integration tests: recommend 1-node staging for a saving of ~$60–95/month depending on test concurrency requirements.

**Step 3 — Investigate database.**
Production replica ($115) is justified by SYN-CHANGE-004. Staging DB ($55) has no encryption noted and no traffic growth justification. Cross-reference cloud-inventory.csv for data classification tags — if untagged or tagged as potentially holding anonymized production samples, do not decommission. Action: classify, then decide. Do not claim $55 as immediate savings.

**Step 4 — Investigate CDN.**
CDN is $31/month at 38% cache hit rate on estimated 365 GB/month transfer. If hit rate improves to 50%, transfer volume drops: 365 × (1 − 0.50) = 182.5 GB vs current 365 × (1 − 0.38) = 226 GB, a reduction of 43.5 GB × $0.085/GB = ~$3.70/month at the margin. More precisely: cache miss volume at 38% = 226 GB × $0.085 = $19.21; at 50% = 182 GB × $0.085 = $15.47. Savings ≈ $3.74/month. Rounded conservatively to ~$4–9/month depending on exact transfer mix.

**Step 5 — Compile toil inventory.**
- Secret rotation: 2 hrs/month. Automatable with secrets manager auto-rotation (near-zero cost). Risk: low if rotation is tested before enabling auto-rotation.
- Deployment validation: 3 hrs/month. Automatable with readiness probes + CI/CD smoke test. Risk: low; this also addresses reliability gaps from SYN-INC-001.
- Certificate renewal: 0.5 hrs/month. Automatable with cert-manager. Risk: low.

**Step 6 — Build remediation plan.**
Prioritize by: savings magnitude × confidence ÷ disruption level.
1. Resize staging cluster to 1 node: $60–95/month savings, low risk, actionable this sprint.
2. Review CDN cache-control headers and increase TTL: ~$4–9/month, low risk, actionable this sprint.
3. Classify staging DB data; add encryption; re-evaluate retention: $0 immediate savings, up to $55/month after investigation, medium risk (data classification required).
4. Enable automated secret rotation: $0 direct cost saving, 2 hrs/month toil recovered, low risk.
5. Add readiness probes and CI/CD smoke tests for deployment validation: $0 direct cost saving, 3 hrs/month toil recovered, also improves reliability posture.

**Step 7 — Calculate total recoverable.**
Conservative: $60 (staging compute) + $4 (CDN) = $64/month.
Optimistic: $95 (staging compute) + $9 (CDN) + $55 (staging DB after investigation) = $159/month.
Published range: $70–120/month recoverable (7.4–12.7% of May bill).

**Step 8 — Write executive narrative.**
Summarize findings, actions, and savings without jargon. Three to five sentences. Actionable and specific.

---

## Solution Reference

**Top waste candidates:**

| Resource | Monthly Cost | Evidence of Waste | Safe to Act Immediately? |
|----------|-------------|------------------|-------------------------|
| Staging cluster (3 nodes) | $285 | SYN-CHANGE-001 shows scale-up for load test ending 2026-03-31; no scale-down record | Yes — resize to 1 node, saving $60–95/month |
| Staging DB | $55 | No encryption; possibly holds anonymized prod data | No — classify data first |
| CDN (low cache hit rate) | $31 | 38% cache hit rate; review cache-control headers | Yes — policy review, saving ~$4–9/month |

**Prioritized remediation plan:**

| Priority | Action | Est. Monthly Savings | Risk | Timeline |
|----------|--------|---------------------|------|----------|
| 1 | Resize staging cluster from 3 nodes to 1 | $60–95 | Low | This sprint |
| 2 | Review CDN cache-control headers; increase TTL for static assets | $4–9 | Low | This sprint |
| 3 | Classify staging DB; add encryption; re-evaluate retention | $0 now; up to $55 after | Medium | 2 weeks |
| 4 | Enable auto-rotation for 6 secrets (SYN-CR-009) | $0 direct; 2 hrs/mo toil | Low | Next sprint |
| 5 | Add readiness probes + CI/CD smoke tests for deployment validation | $0 direct; 3 hrs/mo toil | Low | Next sprint |

**Total recoverable (conservative): $70–104/month (7.4–11.0% of May bill)**
**Total recoverable (optimistic, post DB investigation): up to $120–159/month**

**Executive narrative:**

> The May OpsBridge cloud bill of $943 represents a 22% increase over three months against only 4% traffic growth. Analysis of costs.csv and change-records.md identified the primary waste driver: the staging cluster was scaled to three production-capacity nodes for a March load test (SYN-CHANGE-001) and was never scaled back down, adding approximately $190/month in unnecessary compute. Immediate actions — resizing the staging cluster and reviewing the CDN cache policy — are expected to recover $70–104/month with low disruption risk. A staging database flagged for missing encryption requires data classification before decommission is considered. Additionally, 5.5 engineer-hours of monthly toil (secret rotation, deployment validation) are automatable using existing platform tooling, improving both efficiency and reliability posture.

---

## Common Mistakes

- **Recommending immediate staging DB decommission** without data classification. The absence of encryption is a concern — it is not a safe decommission trigger. Classify first, then decide.
- **Claiming the production DB replica is waste.** It was added for read scaling (SYN-CHANGE-004) and is justified by production workload. Do not flag it without utilization evidence.
- **Overstating CDN savings.** A jump from 38% to 80% cache hit rate requires understanding why the rate is low and what TTL changes are feasible. Use conservative estimates.
- **Omitting toil from the review.** The scenario explicitly includes toil in scope. A cost-only review misses half the assignment and misses the connection between manual deployment validation and the SYN-INC-001 incident.
- **False precision in savings estimates.** Reporting "$87.43/month savings" when the data supports only a range is less credible than "$70–95/month." Use ranges when the data warrants them.
- **Treating compute resize as high-risk without checking staging traffic.** Staging carries approximately 10% of load-test-era traffic. A 3-to-1 node reduction on a staging cluster that runs integration tests is low risk if tested in off-hours and validated against test suite runtime.

---

## Portfolio Artifact Produced

`labs/evidence/015-cost-review.md` — A cost and toil analysis document demonstrating:

- Structured cost breakdown from billing data
- Evidence-based waste identification (not speculation — grounded in change records)
- Data-driven prioritization distinguishing immediate actions from investigation-required items
- Toil quantification with concrete automation proposals
- Executive-ready narrative connecting cost findings to reliability posture

This artifact maps to the SRE competency: **"Manages platform operational health including cost visibility and toil reduction."**
