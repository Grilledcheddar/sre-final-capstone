# Worked Architecture Decision Record — SLO Decision for log-ingestion
# Document: WORKED_SLO_DECISION.md
# Service: SYN-SVC-004 (log-ingestion)
# ADR Number: ADR-2026-004
# Prepared by: sre_oncall
# Reviewed by: platform_lead
# Decision date: 2026-06-01
# Review date: 2026-07-01
# Status: ACCEPTED

---

## Context

### Service Background

SYN-SVC-004 (log-ingestion) is a Tier-2 service responsible for receiving, validating, and
storing structured log events from all other OpsBridge services. It operates on port 9090 (gRPC)
in the ops-prod namespace.

Log-ingestion is classified Tier-2 rather than Tier-1 because a brief outage does not immediately
prevent users from using the platform. However, its failure has significant secondary effects:

- Incident investigations rely on centralized logs — degraded log-ingestion makes root cause
  analysis harder and slower
- Audit trail for security events passes through log-ingestion — gaps create compliance risk
- SLO burn rate visibility depends on log data feeding into dashboards

### Current SLO

Current agreed SLO for SYN-SVC-004: **99.0% availability** over a 30-day rolling window.

This means the error budget for a 30-day window is:
```
Window minutes = 30 * 24 * 60 = 43,200 minutes
Error budget    = (1 - 0.990) * 43,200 = 432 minutes of allowed downtime
```

### Error Budget Status as of 2026-06-01 (9 days remaining in window)

| Metric                    | Value                              |
|---------------------------|------------------------------------|
| Window start              | 2026-05-03                         |
| Window end                | 2026-06-01                         |
| Days elapsed              | 29 days (21 days completed)        |
| Total error budget        | 432 minutes                        |
| Budget consumed           | 310.2 minutes (71.8%)              |
| Budget remaining          | 121.8 minutes (28.2%)              |
| Days remaining in window  | 9                                  |
| Burn rate (observed)      | 14.8 minutes/day                   |
| Projected budget remaining at window end | -11.4 minutes (budget exhaustion projected) |

**Status: CRITICAL** — At the current burn rate, log-ingestion will exhaust its error budget
before the window closes on 2026-06-01. This constitutes an SLO miss.

### Events Contributing to Budget Consumption

| Date       | Duration  | Description                                   |
|------------|-----------|-----------------------------------------------|
| 2026-05-08 | 47 min    | gRPC connection timeout — upstream cert issue |
| 2026-05-14 | 83 min    | Memory pressure — OOMKilled, pod restart loop |
| 2026-05-18 | 31 min    | Dependency failure — PostgreSQL slow queries  |
| 2026-05-22 | 149.2 min | Degraded during SYN-INC-001 (API incident)   |

Total: 310.2 minutes

---

## Problem Statement

The team must decide: should we keep the 99.0% SLO, relax it, or invest in reliability
improvements? This decision must be made before the window closes on 2026-06-01 and before
the next window is set.

The decision has implications for:
- What error budget is available for planned maintenance in Q3
- How aggressive the burn rate alert thresholds should be
- What engineering investment is justified for log-ingestion reliability

---

## Options Considered

### Option A — Keep 99.0% SLO and Add Burn Rate Alert

**Description:** Maintain the current 99.0% SLO. Add a burn rate alert that fires when the
error budget is being consumed faster than a sustainable rate for the window.

**Burn rate alert configuration (1-hour window, 6x burn rate threshold):**
```yaml
- alert: LogIngestionBurnRateHigh
  expr: |
    sum(rate(service_errors_total{service="log-ingestion"}[1h]))
    /
    sum(rate(service_requests_total{service="log-ingestion"}[1h]))
    > (1 - 0.990) * 6
  for: 5m
  labels:
    severity: warning
    service: log-ingestion
  annotations:
    summary: "log-ingestion error budget burning 6x faster than sustainable rate"
```

**Pros:**
- Preserves signal that 99.0% is the accepted floor for this service
- Early warning via burn rate alert allows proactive response before budget exhaustion
- No change to stakeholder expectations or SLO documentation

**Cons:**
- Burn rate alert will likely fire given current consumption trajectory
- Team must be prepared to respond — requires operational readiness
- Does not fix the underlying reliability issues

**Estimated cost:** 1-2 engineer-hours to implement burn rate alert. No infrastructure cost.

---

### Option B — Relax SLO to 98.0%

**Description:** Lower the SLO from 99.0% to 98.0%, giving the service more error budget.

**Recalculated error budget at 98.0%:**
```
Error budget = (1 - 0.980) * 43,200 = 864 minutes
Current consumption: 310.2 minutes (35.9% — well within budget)
```

**Pros:**
- Immediately resolves the budget exhaustion crisis for this window
- Reduces operational noise from burn rate alerts in the near term
- Reflects the observed reality of the service's current reliability

**Cons:**
- Sends the wrong signal: log-ingestion is observability infrastructure. An 864-minute error
  budget allows 14.4 hours of downtime per month — this would mean 14.4 hours of degraded
  incident investigation capability per month, which is unacceptable
- Relaxing SLO without reliability improvement is a technical debt increase, not a solution
- Stakeholders would interpret the SLO relaxation as acceptance of degraded observability
- Masks the problem: the service needs investment, not a lower bar

**Estimated cost:** 0 implementation cost, but high organizational cost (wrong signal).

---

### Option C — Invest in Reliability Improvements

**Description:** Keep 99.0% SLO. Immediately invest in reliability improvements to reduce
the incidents causing budget consumption.

**Proposed improvements:**
1. Add dead-letter queue for log events during ingestion outages (prevent event loss)
2. Increase memory limit to prevent OOMKill events (root cause of 2026-05-14 incident)
3. Add circuit breaker for PostgreSQL slow query dependency (root cause of 2026-05-18 incident)
4. Add readiness probe (post-SYN-INC-001 lesson)

**Pros:**
- Addresses root causes directly
- Sustainable path to budget compliance

**Cons:**
- 3-5 engineer-days of implementation — not achievable before window close on 2026-06-01
- Does not resolve the current budget exhaustion crisis
- Risk of introducing new issues during implementation

**Estimated cost:** 3-5 engineer-days. Q3 roadmap item.

---

## Decision

**Decision: Option A — Keep 99.0% SLO and add burn rate alert.**

For this window: accept the budget exhaustion as a documented SLO miss. The miss is partially
attributable to SYN-INC-001 (149.2 minutes), which was a cross-service incident — log-ingestion
was degraded as a consequence of the API failure, not due to its own reliability issues.

For subsequent windows: implement the burn rate alert before the next window opens (2026-06-01).
Schedule Option C reliability improvements for Q3 2026 as a tracked roadmap item.

---

## Rationale

**Why not Option B (relax to 98.0%):**

Log-ingestion is not a convenience service — it is observability infrastructure. The ability to
investigate incidents, maintain audit trails, and track SLO compliance depends on logs flowing
reliably. Relaxing the SLO to 98.0% would signal to the organization that 14.4 hours per month
of degraded observability is acceptable. This is not acceptable.

Furthermore, the primary consumption event (SYN-INC-001 — 149.2 minutes) was caused by an
API failure, not a log-ingestion failure. Relaxing the SLO of log-ingestion in response to an
API incident would be addressing the wrong service's SLO.

**Why Option A over Option C alone:**

Option C is the right long-term path, but it cannot be implemented before this window closes.
Option A provides an immediate operational improvement (burn rate alert) that enables proactive
response in future windows while Option C is delivered in Q3.

**Why keep 99.0%:**

The service achieved 99.0%+ availability in 4 of the 6 prior 30-day windows. The current
window is an outlier driven by two external causes (API incident, PostgreSQL dependency). The
99.0% target is achievable and appropriate for this service tier.

---

## Risks of This Decision

| Risk                                    | Likelihood | Mitigation                                    |
|-----------------------------------------|------------|-----------------------------------------------|
| Burn rate alert fires in next window    | HIGH       | Team briefed; runbook ready; response < 30 min |
| SLO miss recorded for current window   | CONFIRMED  | Documented in incident record; postmortem item |
| Option C delivery slips past Q3        | MEDIUM     | Tracked in roadmap; owner: platform_lead       |
| Future incident depletes budget faster | MEDIUM     | Burn rate alert at 6x provides ~5 days warning |

---

## Consequences

1. **Immediate (by 2026-06-05):** Burn rate alert implemented and validated
2. **This window:** SLO miss formally recorded; postmortem item references this ADR
3. **Q3 2026:** Reliability improvements (Option C) scoped and delivered
4. **Review at 2026-07-01:** Assess whether burn rate alert is sufficient or whether SLO requires
   revision based on observed reliability in the new window

---

## Approval

| Role              | Name              | Decision      | Date       |
|-------------------|-------------------|---------------|------------|
| Author            | sre_oncall        | PROPOSED      | 2026-06-01 |
| Technical review  | platform_lead     | ACCEPTED      | 2026-06-01 |
| Next review date  | sre_oncall        | —             | 2026-07-01 |

---

## Validation — Is This ADR Complete?

A complete ADR must have:
- [x] Context with quantitative data (error budget numbers, dates, events)
- [x] At least 2 options considered (we considered 3)
- [x] Explicit decision stated
- [x] Rationale that explains why rejected options were rejected
- [x] Risks of the chosen decision
- [x] Consequences with timelines and owners
- [x] Review date
- [x] Approval record

**What a weak ADR looks like:**

> "We decided to keep the SLO the same because changing it would be bad. We'll add some alerts."

Problems: No quantitative context, no options analyzed, no rationale for rejecting alternatives,
no risk assessment, no review date, no owner. An engineer reading this in 3 months would have
no idea why the decision was made or whether it should be revisited.
