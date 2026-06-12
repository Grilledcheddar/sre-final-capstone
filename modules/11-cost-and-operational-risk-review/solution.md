# Module 11 Solutions: Cost and Operational Risk Review

Do not read this until you have completed the lab and attempted all challenges independently.

---

## Reference Cost Breakdown

Total monthly cost: $943. Distribution:

| Resource | Name | Monthly Cost | % of Total | Classification |
|----------|------|-------------|-----------|----------------|
| SYN-CR-001 | Production Cluster (3 nodes) | $380 | 40.3% | Cost driver — expected |
| SYN-CR-002 | Managed Production Database | $210 | 22.3% | Cost driver — expected |
| SYN-CR-005 | Staging Cluster (3 nodes) | $95 | 10.1% | Waste candidate — over-provisioned |
| SYN-CR-008 | Staging Database | $55 | 5.8% | Waste candidate — investigate |
| SYN-CR-007 | CDN Delivery | $31 | 3.3% | Partial waste — cache policy |
| SYN-CR-003 | Load Balancer | $30 | 3.2% | Cost driver — expected |
| SYN-CR-004 | Object Storage | $29 | 3.1% | Cost driver — expected |
| SYN-CR-009 | Secrets Manager | $28 | 3.0% | Cost driver — expected |
| SYN-CR-006 | Backup Storage | $22 | 2.3% | Cost driver — expected |
| SYN-CR-010 | Monitoring Stack | $18 | 1.9% | Cost driver — expected |
| SYN-CR-011 | Dev Tools / CI/CD | $15 | 1.6% | Cost driver — expected |
| SYN-CR-012 | Log Aggregation | $14 | 1.5% | Cost driver — expected |
| SYN-CR-013 | DNS and CDN Config | $6 | 0.6% | Cost driver — expected |

---

## Intermediate Challenge: Reference Savings Calculation

| Optimization | Current Cost | Optimized Cost | Monthly Saving | Engineer Hours | Payback (months) |
|-------------|-------------|----------------|---------------|----------------|------------------|
| SYN-CR-005 staging cluster resize (3 → 1 node) | $95 | $35 | $60 | 2 hours | 0.8 months ($300 engineer cost / $60/month) |
| SYN-CR-007 CDN cache policy fix | $31 | $22 | $9 | 2 hours | 3.3 months ($300 / $9) |
| SYN-CR-008 staging DB decommission (if confirmed safe) | $55 | $0 | $55 | 4 hours investigation + 1 hour execution | 1.4 months ($750 / $55) |
| **Total** | **$181** | **$57** | **$124** | **9 hours** | |

**Payback calculation method:** Engineer hours × $150/hour loaded cost = engineer investment in dollars. Monthly saving = revenue of the optimization. Payback = investment / monthly saving.

**Priority recommendation:**

First: SYN-CR-005 staging cluster resize. Highest absolute saving ($60/month), lowest effort (2 hours), lowest risk (staging is not user-facing, resize is reversible). Payback in under 1 month. No investigation required.

Second: SYN-CR-008 staging database — but only after the 4-hour investigation. The investigation (audit database contents, check CI/CD pipeline dependencies, verify no active access) must happen before any decommission action. If the investigation is clean, decommission proceeds for $55/month saving. If the investigation reveals data, the team routes to an alternative plan.

Third: CDN cache policy fix. Lowest saving ($9/month), but lowest effort relative to the investigation overhead of SYN-CR-008. Can run in parallel with the SYN-CR-008 investigation. Payback at 3.3 months — acceptable for a 2-hour effort.

---

## Toil Reference Calculation

| Toil Source | Current Volume | Automation Approach | Implementation Effort | Annual Saving |
|-------------|---------------|--------------------|-----------------------|---------------|
| Manual secret rotation | 30 hours/year (4 rotations × 6 secrets × 75 min avg) | Secrets manager rotation policy (built-in feature) | 20 hours | 30 hours/year |
| Manual deployment manifest validation | 2.2 hours/month (8 deploys × 17 min avg) | kube-score in CI pipeline (from Module 09 action item) | 16 hours | 26 hours/year |
| Manual alert triage for SYN-SVC-005 flapping alert | 2.8 hours/month (34 events × 5 min avg) | Raise threshold or convert to warning-only | 1 hour | 34 hours/year |
| **Total** | | | **37 hours to implement** | **90 hours/year** |

**Total toil savings interpretation:** 90 engineer hours per year ≈ 2.25 engineer weeks per year on a team of one or two SREs. At $150/hour loaded rate, this represents $13,500/year in engineer time that can be redirected to reliability improvements, feature work, or reduced on-call burden.

---

## Cost Trend Analysis

The 22% increase from $773 to $943 over three months is not fully explained by the current resource list at steady-state costs. The increase is most likely attributable to one or more of:

1. **SYN-CR-005 staging cluster**: Was this at 1 node three months ago and scaled up to 3 nodes during a testing initiative that never scaled back? If so, the $60/month resize saves not just current cost but reverses the increase.
2. **SYN-CR-008 staging database**: Was this provisioned recently as a scratch environment and not decommissioned?
3. **CDN egress growth**: If traffic to `opsbridge.example.test` increased (even if cache misses are high), CDN egress cost grows with traffic volume.

A strong cost review documents the cause of the trend, not just the current state. Presenting "costs went up 22% and here is why" is more valuable than "costs went up 22% and here are the current optimization opportunities."

---

## What Distinguishes Strong and Weak Answers

**Strong answer — cost driver vs. waste candidate distinction:** Recognizes that SYN-CR-001 ($380) is a cost driver — it represents the production cluster that serves real users, and reducing it would directly risk reliability. A waste candidate is different: it costs money but its value is disproportionate to its cost. SYN-CR-005 costs $95/month but provides the same testing capability as a $35/month 1-node cluster for a workload handling 10% of production traffic.

**Weak answer:** Calls SYN-CR-001 a waste candidate because it is the biggest cost. The biggest cost is not the same as the most wasteful cost. Optimization should target disproportionate costs, not absolute costs.

**Strong answer — SYN-CR-008 (staging database) recommendation:** Explicitly states that decommission cannot happen immediately, describes the investigation steps, names an owner for the investigation, and identifies the condition under which decommission proceeds vs. an alternative action. Does not recommend decommission without investigation.

**Weak answer:** Says "delete the staging DB immediately, it has no encryption and no owner." This ignores the data risk and skips the investigation. A staging database with no documented owner is concerning precisely because no one has confirmed it is empty.

**Strong answer — Stretch Challenge staging case:** Makes the financial case for a right-sized staging environment by comparing its cost ($35/month = $420/year right-sized) against the cost of a single prevented incident. SYN-INC-001 consumed 18.8 minutes of SLO budget, required a postmortem, and took two engineers' time for 4+ hours on the incident day. At $150/hour, the incident response alone cost $900–$1,200 in engineering time — more than a year of right-sized staging costs. The case for retaining staging is not sentimental; it is economic.

**Weak answer:** Either agrees with `platform_lead` without pushback, or pushes back without any economic argument, or recommends keeping the staging environment at its current over-provisioned size (missing the right-sizing opportunity).
