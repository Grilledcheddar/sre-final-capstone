# Error Budget Review Template

**Synthetic Data Notice:** All data in this template is synthetic. Services, metrics, and cost figures reference the OpsBridge simulation platform and do not represent real infrastructure.

---

## Purpose

Document the SLO error budget state for a defined review period. Record how much budget was consumed, identify what consumed it, assess the burn rate trend, and produce a decision on whether to adjust SLO targets, invest in reliability, or accept the current state.

## When to Use This Template

- Monthly, as part of a recurring reliability review
- Immediately following any incident that consumed error budget
- When a burn rate alert fires and a post-alert assessment is required
- Before a quarterly reliability review meeting

---

## Review Metadata

| Field | Value |
|---|---|
| Review Date | 2026-06-12 |
| Reviewer | sre_oncall |
| Period | 2026-06-01 through 2026-06-30 (30 days) |
| Environment | opsbridge.example.test (synthetic) |
| Approved By | platform_lead |

---

## Required Inputs

- SLO target percentage per service
- Review window in days
- Total budget in minutes for the window
- Minutes consumed during the window (from monitoring data or incident logs)
- List of incidents that consumed budget

## Required Outputs

- Remaining budget in minutes and as a percentage
- Burn rate assessment (elevated / normal / healthy)
- Recommendation: watch / invest / adjust SLO / accept

---

## Assumptions

- A 30-day window is used for all services unless otherwise noted.
- Budget minutes are calculated as: `(1 - slo_target) * window_minutes`. For 99.5% over 30 days: `(1 - 0.995) * 43200 = 216 minutes`.
- Consumed minutes are sourced from incident duration records and monitoring downtime summaries.
- Synthetic pricing and uptime figures are approximations for learning purposes.

---

## Error Budget Review Table

| service_id | service_name | slo_target_pct | window_days | budget_minutes | consumed_minutes | remaining_minutes | remaining_pct | burn_rate_trend | incidents_consuming_budget | recommendation | decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SYN-SVC-001 | opsbridge-api | 99.5% | 30 | 216 | 87 | 129 | 59.7% | Elevated (SYN-INC-001) | SYN-INC-001 (87 min, SEV-2) | Watch: budget has margin but SYN-INC-001 represents 40% consumption in a single event. If recurrence, escalate to Invest. | Watch |
| SYN-SVC-002 | opsbridge-auth | 99.5% | 30 | 216 | 0 | 216 | 100% | Normal | None | Healthy: no budget consumed this period. | Accept |
| SYN-SVC-003 | opsbridge-gateway | 99.0% | 30 | 432 | 12 | 420 | 97.2% | Normal | Minor latency event, 2026-06-08 | Healthy. | Accept |
| SYN-SVC-004 | opsbridge-db | 99.9% | 30 | 43 | 0 | 43 | 100% | Normal | None | Healthy, but note: 99.9% target with no HA leaves very little margin. A single unplanned restart exhausts budget. | Watch |
| SYN-SVC-005 | opsbridge-cache | 99.0% | 30 | 432 | 22 | 410 | 94.9% | Normal | Cache eviction event, 2026-06-10 | Healthy. | Accept |

---

## Risk Assessment

**SYN-SVC-001 (opsbridge-api):** Budget is at 59.7% remaining with 18 days left in the window. If a second SEV-2 event of similar duration occurs, the budget will be exhausted before month end. The SYN-INC-001 postmortem action item (readiness probe gate in CI/CD) is the primary mitigation. Until that action item is closed, the burn rate risk for opsbridge-api remains elevated.

**SYN-SVC-004 (opsbridge-db):** The 99.9% SLO target gives only 43 minutes of budget for the month. A single unplanned database restart (typical duration: 3–8 minutes) consumes 7–19% of budget. The absence of high-availability configuration means this target cannot be defended by infrastructure design alone. Recommend reviewing whether 99.9% is an appropriate target for a single-replica database.

---

## Final Review Checklist

Before submitting this review:

- [ ] All services with active SLO targets have entries in the table
- [ ] Consumed minutes are sourced from incident logs or monitoring data, not estimated
- [ ] Every row has a recommendation and a decision
- [ ] The review date, reviewer, and approver are named
- [ ] Assumptions are stated
- [ ] Any service where remaining budget is below 25% has a watch or invest recommendation
- [ ] The file is saved to `labs/evidence/09-error-budget-review/`
