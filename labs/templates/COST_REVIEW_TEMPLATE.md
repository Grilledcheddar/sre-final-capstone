# Cost Review Template

**Synthetic Data Notice:** All data in this template is synthetic. Cost figures, resource names, and trends reference the OpsBridge simulation platform and do not represent real infrastructure costs.

---

## Review Metadata

| Field | Value |
|---|---|
| Review Date | 2026-06-12 |
| Reviewer | platform_lead |
| Period | June 2026 (month-to-date, projected to month-end) |
| Environment | opsbridge.example.test (synthetic) |

---

## Total Monthly Cost

**$943 / month** (projected, based on 12-day actuals)

Month-over-month trend: +6% vs May 2026 ($889). The increase is driven by an unplanned scale-up of opsbridge-api replicas following SYN-INC-001 that has not yet been reverted to baseline.

---

## Cost by Category

| Category | Monthly Cost | % of Total | Trend |
|---|---|---|---|
| Compute (production) | $428 | 45.4% | +4% MoM |
| Compute (staging) | $312 | 33.1% | Flat |
| Database (production) | $124 | 13.2% | Flat |
| Database (staging) | $51 | 5.4% | Flat |
| Object storage | $18 | 1.9% | Flat |
| Network egress | $10 | 1.1% | +10% MoM |

---

## Top 5 Cost Drivers

| Resource | Category | Cost Monthly | Trend | Notes |
|---|---|---|---|---|
| opsbridge-prod-cluster (compute) | Compute (production) | $428 | +4% MoM | Increased replica count on opsbridge-api post-SYN-INC-001 not yet reverted. Production compute is appropriately sized otherwise. |
| opsbridge-staging-cluster (compute) | Compute (staging) | $312 | Flat | Staging cluster runs continuously at full capacity including nights and weekends. No scheduled shutdown or scale-down is configured. |
| opsbridge-db (production) | Database (production) | $124 | Flat | Single-replica RDS equivalent. Cost is appropriate for current configuration. HA upgrade would increase this by ~$90/month. |
| opsbridge-staging-db (database) | Database (staging) | $51 | Flat | Staging database runs continuously. Could be stopped outside business hours for significant savings. |
| Network egress | Network | $10 | +10% MoM | Trend bears watching. No significant change in traffic patterns identified; may be related to increased logging verbosity after SYN-INC-001. |

---

## Waste Candidates

Resources with identifiable cost waste and a recommended action.

| Resource | Cost Monthly | Waste Reason | Potential Saving | Risk of Action | Recommended Action | Owner |
|---|---|---|---|---|---|---|
| opsbridge-staging-cluster | $312 | Staging cluster runs 24/7 including nights (22:00–07:00) and weekends when no development activity occurs. Estimated idle time: 50% of hours. | $156/month (50% reduction via scheduled shutdown) | Low — development teams must be notified and update their schedules to account for the shutdown window. No production impact. | Implement scheduled shutdown during nights and weekends. Use cloud scheduler or Kubernetes cluster autoscaler to scale to zero outside business hours. | platform_lead |
| opsbridge-staging-db | $51 | Staging database runs continuously but is unused outside business hours and during the staging cluster shutdown window. | $25/month (estimated 50% reduction) | Low — schedule database stop/start to coincide with staging cluster shutdown window. | Configure automated start/stop schedule to match the staging cluster schedule. | platform_lead |
| opsbridge-api replica over-provisioning | ~$31/month incremental | Post-incident scale-up added 2 replicas to opsbridge-api that have not been reverted. Current replica count is 5; pre-incident baseline was 3. | ~$31/month (reverting 2 replicas at post-incident scale-up pricing) | Low — revert to 3 replicas after confirming SYN-INC-001 postmortem action items are complete and service is stable. | Review current replica count and revert to 3 after stability is confirmed. | sre_oncall |

**Total identified potential saving:** $212/month (22.5% of total spend)

---

## Operational Toil Inventory

Recurring manual work with cost implications (engineer time spent on preventable tasks).

| Toil Item | Frequency | Estimated Hours per Month | Automation Potential |
|---|---|---|---|
| Manual staging cluster shutdown/startup reminders to development team | Daily | 1.5 hrs | High — scheduled automation eliminates this entirely |
| Manual review of replica counts post-incident | Per incident | 0.5 hrs/incident | Medium — automate replica count audit as part of incident resolution checklist |
| Manual secret rotation for SEC-001, SEC-002, SEC-005 | Quarterly (if implemented) | 1 hr | High — secrets manager automation eliminates manual rotation |
| Manual cost report generation | Monthly | 2 hrs | High — cloud cost management tooling can automate this report |

---

## Risk of Inaction

If the identified cost optimizations are not implemented:

- The staging cluster continues to cost $312/month for an estimated $156/month of useful work
- Month-over-month cost increases from the post-incident replica over-provisioning will persist
- Engineering time spent on manual toil (staging reminders, manual rotation, manual reports) continues to accumulate

At the current trend, total platform cost will exceed $1,000/month by July 2026 without optimization action.

---

## Recommended Actions

1. **Implement staging cluster scheduled shutdown** — Owner: platform_lead — Timeline: 2026-06-26 — Potential saving: $156/month
2. **Configure staging database scheduled stop** — Owner: platform_lead — Timeline: 2026-06-26 — Potential saving: $25/month
3. **Revert opsbridge-api replica count to 3** — Owner: sre_oncall — Timeline: after SYN-INC-001 postmortem action items confirmed complete (target: 2026-06-19) — Potential saving: $31/month
4. **Configure automated cost report generation** — Owner: platform_lead — Timeline: 2026-07-10 — Benefit: 2 hours/month toil reduction

---

## Final Review Checklist

Before submitting this review:

- [ ] Total monthly cost and MoM trend are stated
- [ ] Cost by category table covers all major spending areas
- [ ] Top 5 cost drivers are identified with specific resource names
- [ ] Every waste candidate entry has a potential saving estimate and a risk of action assessment
- [ ] Recommended actions have owners and timelines
- [ ] Toil inventory is present with at least 3 entries
- [ ] Risk of inaction section explains consequences of doing nothing
- [ ] The review date and reviewer are named
- [ ] The file is saved to `labs/evidence/15-cost-review/`
