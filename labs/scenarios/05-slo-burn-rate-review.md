# Scenario 05 — SLO Burn Rate Review

**Scenario ID:** SYN-SCEN-005  
**Estimated Time:** 45–60 minutes  
**Difficulty:** Intermediate  
**Role Context:** You are the SRE lead conducting the monthly SLO review for May 2026. The review is scheduled for 2026-06-01. You have the full error budget status for all services.

---

## Background

OpsBridge runs monthly SLO reviews for all tracked services. The review compares error budget consumption against the remaining window and adjusts alerting, prioritization, or SLO targets as needed.

This month's review has surfaced a concern: SYN-SVC-004 (log-ingestion) has consumed 71.8% of its error budget with 9 days remaining in the 30-day window. The service's SLO is 99.5% availability, which translates to a 30-day error budget of 216 minutes. It has already burned 155.1 minutes.

The platform_lead has raised a question: log-ingestion is a tier-2 service. Should you keep the current SLO (and add a burn rate alert to give earlier warning next time), or relax the SLO to 99.0% since it is not on a critical user journey?

---

## Current State

- **Review date:** 2026-06-01 (end of May 2026 window)  
- **Service under review:** SYN-SVC-004 (log-ingestion)  
- **Current SLO target:** 99.5% availability (30-day window)  
- **Error budget (minutes):** 216 minutes  
- **Budget consumed:** 155.1 minutes (71.8%)  
- **Budget remaining:** 60.9 minutes (9 days left)  
- **Burn rate (last 7 days):** 3.2x baseline (consuming budget 3.2x faster than sustainable pace)  
- **Incidents contributing to budget consumption:** SYN-INC-003 (log-ingestion backpressure, 2026-05-09, 47 min), SYN-INC-001 indirectly (log delivery lag, 2026-05-14, 31 min), plus routine degradation events totaling 77.1 min  

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|---|---|---|
| SLO Windows | `data/slo-windows.csv` | All services, SLO targets, budget consumed, burn rates |
| Incidents Log | `data/incidents.csv` | All incidents, including those linked to SYN-SVC-004 |
| Service Inventory | `data/service-inventory.csv` | Service tier, owner, critical user journeys |
| Metrics | `data/metrics.csv` | Availability time-series for log-ingestion |
| Tickets | `data/tickets.csv` | Any open improvement tickets for log-ingestion |

---

## Learner Task

1. Review `slo-windows.csv` for all services. Identify any other services burning budget at concerning rates.
2. For SYN-SVC-004 specifically, reconstruct the budget consumption story: what events consumed the budget and when?
3. Evaluate the platform_lead's question: relax the SLO to 99.0%, or keep it at 99.5% and add a burn rate alert?
4. Make a recommendation. The recommendation must consider: the impact of log-ingestion failure on users, the feasibility of meeting 99.5% with current infrastructure, and the signaling effect of relaxing a service's SLO.
5. Complete an **Error Budget Review** using `labs/templates/ERROR_BUDGET_REVIEW_TEMPLATE.md`.
6. If you recommend keeping the SLO, write the burn rate alert rule (PromQL or equivalent) that would have given 24 hours of warning before the budget was exhausted.

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Error Budget Review | `evidence/05-error-budget-review.md` | `ERROR_BUDGET_REVIEW_TEMPLATE.md` |

The Error Budget Review must include: the full budget calculation, the incident breakdown, your recommendation, your decision, and (if keeping the SLO) the burn rate alert expression.

---

## Decision Required

**Keep current SLO and add burn rate alert, or relax SLO for log-ingestion from 99.5% to 99.0%?**

Your answer must address:
- What the SLO target actually represents for this service's users
- Whether the service can realistically meet 99.5% without infrastructure changes
- The precedent set by relaxing an SLO (does it signal acceptance of lower quality?)
- What burn rate alert would have changed the outcome this month

---

## Hints

1. An SLO is a commitment, not just a metric. Relaxing it should reflect a deliberate decision about what level of service is acceptable, not a way to avoid addressing reliability problems.
2. "Tier-2" does not mean "unimportant." Determine which user journeys depend on log-ingestion and what the impact is when it degrades. If log-ingestion is in the path of on-call alerting (even indirectly), its failure has tier-1 consequences.
3. A burn rate of 3.2x means the service is consuming budget 3.2 times faster than it can sustainably do. At this rate, the remaining budget would be exhausted in approximately 2.8 days (9 days × 1/3.2).
4. Burn rate alerts are calibrated to a time-to-exhaustion window. A common practice is to alert when the budget will be exhausted within 24 hours at the current burn rate, and again when within 6 hours.
5. The question "can the service meet 99.5%?" requires looking at the infrastructure: is log-ingestion under-resourced? Is there a known fix? Are there open tickets? If a fix exists and is in progress, keeping the SLO makes sense. If the service has structural issues with no near-term resolution, a temporary SLO relaxation may be honest.
6. A precedent argument matters: if you relax one tier-2 SLO, teams managing other tier-2 services will ask for the same treatment. Consider whether 99.0% is the right target for all tier-2 services or just this one.

---

## Expected Reasoning Path

1. **Survey all services in slo-windows.csv.** Are other services also burning budget rapidly? If SYN-SVC-004 is the only one, it may have a specific resource or reliability problem, not a systemic SLO-setting problem.
2. **Reconstruct the budget story.** Two incidents (SYN-INC-003 and SYN-INC-001 downstream effects) account for 78 of the 155.1 minutes. The remaining 77.1 minutes came from routine degradation. This split matters: incident-driven consumption suggests addressable causes; routine degradation suggests under-resourcing.
3. **Check service-inventory.csv.** Log-ingestion is tier-2, but the inventory shows it feeds the alert delivery pipeline. Alert delivery is a critical user journey dependency. This complicates the "just tier-2" framing.
4. **Check tickets.csv.** Is there an open ticket for log-ingestion capacity? Yes — SYN-TICK-022 (resource quota increase request, filed 2026-05-10, status: pending approval). The fix exists and is pending.
5. **Evaluate the SLO relaxation option.** If the capacity increase resolves the routine degradation, log-ingestion should be able to meet 99.5% next month. Relaxing the SLO now would be premature.
6. **Recommendation:** Keep the SLO at 99.5%. Escalate SYN-TICK-022 approval. Add a 6x burn rate alert (fires when budget will exhaust in 6 hours) and a 3x burn rate alert (fires when budget will exhaust in 24 hours).
7. **Burn rate alert expression:** `(sum(increase(log_ingestion_errors_total[1h])) / sum(increase(log_ingestion_requests_total[1h]))) / (1 - 0.995) > 6`

---

## Solution Reference

**Recommendation:** Keep the SLO at 99.5%. Do not relax it.

**Reasoning:**
- SYN-TICK-022 (capacity increase) is pending and expected to address the routine degradation component of budget consumption.
- Log-ingestion feeds the alert delivery pipeline, making it a de-facto tier-1 dependency despite its tier-2 classification. Relaxing its SLO could mask a reliability gap that affects on-call response times.
- Two incidents contributed 50% of the consumed budget. Both had addressable root causes (backpressure from SYN-INC-003, downstream lag from SYN-INC-001). Fixing these reduces future consumption independent of SLO target.
- Setting a precedent of relaxing SLOs when budgets are exceeded removes the accountability mechanism that SLOs are designed to provide.

**Burn rate alerts to add:**
- Alert 1: 6x burn rate, 5-minute evaluation window → fires when budget exhaustion within ~6 hours. Severity: critical. Pages on-call.
- Alert 2: 3x burn rate, 5-minute evaluation window → fires when budget exhaustion within ~24 hours. Severity: warning. Slack notification.

**Other services at risk this month:** SYN-SVC-007 (alertmanager-router) is at 58% budget consumed with 9 days remaining — elevated but not at the same risk level as SYN-SVC-004.

---

## Common Mistakes

- **Recommending SLO relaxation without checking whether a fix is already in flight.** If SYN-TICK-022 approves the capacity increase, the service can meet 99.5% next month — relaxing the SLO preemptively would be wrong.
- **Treating "tier-2" as "unimportant."** Always check the actual user journey dependencies, not just the tier label.
- **Not calculating time-to-exhaustion.** "71.8% consumed" is alarming but incomplete without "at current burn rate, budget exhausts in X days."
- **Recommending a burn rate alert without a specific expression.** The alert must be PromQL (or equivalent) — a description is not sufficient.
- **Ignoring other services in the review.** The scenario asks you to survey all services, not just SYN-SVC-004. Missing SYN-SVC-007's elevated burn rate is a gap in the review.

---

## Portfolio Artifact Produced

Completing this scenario produces one evidence file that demonstrates:
- Error budget calculation and remaining-budget analysis
- Burn rate understanding and time-to-exhaustion projection
- Principled SLO governance (when to relax vs. when to hold the line)
- Burn rate alert authoring in PromQL

These artifacts map directly to the SRE competency: **"Owns and maintains service level objectives and error budgets."**
