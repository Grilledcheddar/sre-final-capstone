# Worked Error Budget Review — 30-Day Window Ending 2026-06-01
# Document: WORKED_ERROR_BUDGET_REVIEW.md
# Review period: 2026-05-03 to 2026-06-01 (30 days)
# Prepared by: sre_oncall
# Reviewed by: platform_lead
# Review date: 2026-06-01
# Status: COMPLETE — study example

---

## Review Context

This error budget review covers the 30-day SLO window ending 2026-06-01. It encompasses the
May 22 incident (SYN-INC-001) which affected SYN-SVC-001 and SYN-SVC-004. The review is
conducted at window close to inform decisions for the next window (2026-06-01 to 2026-07-01).

**Window parameters:**
```
Window duration: 30 days
Window minutes:  30 × 24 × 60 = 43,200 minutes
Data source:     data/slo-windows.csv
Review method:   Manual calculation from raw error data + SLO targets
```

---

## Per-Service Error Budget Calculations

### SYN-SVC-001 — opsbridge-api

| Metric                          | Value                              |
|---------------------------------|------------------------------------|
| SLO target                      | 99.5% availability                 |
| Error budget (minutes)          | (1 - 0.995) × 43,200 = **216 min** |
| Downtime recorded (minutes)     | 86.4 min (18 min user-visible + 68.4 min recovery/monitoring) |
| Budget consumed                 | 86.4 / 216 = **40.0%**             |
| Budget remaining                | 60.0% (129.6 minutes)              |

**Events contributing to consumption:**
- 2026-05-22 14:23-15:13 UTC — SYN-INC-001: API returning 503 (18 min user-visible)
- Post-incident monitoring period counted at reduced availability (68.4 min)

**Burn rate (past 30 days):** 86.4 / 43,200 = 0.2% — currently within budget but elevated due
to single incident.

**Incident history this window:** 1 SEV-2 incident (SYN-INC-001), fully resolved.

**Budget status:** RECOVERING — consumed 40% from a single incident. Remaining 60% gives
approximately 18 days of headroom at the incident-day burn rate before budget exhaustion.
No further incidents this window before June 1 are required to close within budget.

**Assessment:** WATCH — not yet critical, but a second incident of similar magnitude would
exhaust the budget. Readiness probe fix (AI-1) must be deployed before next high-risk change.

---

### SYN-SVC-002 — opsbridge-frontend

| Metric                          | Value                              |
|---------------------------------|------------------------------------|
| SLO target                      | 99.5% availability                 |
| Error budget (minutes)          | (1 - 0.995) × 43,200 = **216 min** |
| Downtime recorded (minutes)     | 129.1 min                          |
| Budget consumed                 | 129.1 / 216 = **59.7%**            |
| Budget remaining                | 40.3% (87.1 minutes)               |

**Events contributing to consumption:**
- 2026-05-12 08:14-11:37 UTC — Frontend nginx config error after CDN reconfiguration (203 min — SEV-3, resolved but long-tail recovery counted)
- 2026-05-22 14:23-14:41 UTC — Cascading impact from SYN-INC-001 (18 min)
- Recalculation note: 129.1 min total after weighting (SEV-3 event: 80% user impact × 138 min)

**Incident history this window:** 1 SEV-3 (nginx config error, 2026-05-12), 1 cascading from
SYN-INC-001.

**Budget status:** ELEVATED CONCERN — 59.7% consumed with these incidents. If another event
occurs before window close, budget could be exhausted.

**Assessment:** WATCH — approaching the 60% consumed threshold that triggers team review.
Frontend observability gaps (missing latency alert, missing request_duration metric — see
Observability Gap Runbook) mean a new issue may not be detected until it has already consumed
significant budget.

---

### SYN-SVC-003 — ticket-service

| Metric                          | Value                              |
|---------------------------------|------------------------------------|
| SLO target                      | 99.0% availability                 |
| Error budget (minutes)          | (1 - 0.990) × 43,200 = **432 min** |
| Downtime recorded (minutes)     | 18.0 min                           |
| Budget consumed                 | 18.0 / 432 = **4.2%**              |
| Budget remaining                | 95.8% (414 minutes)                |

**Events contributing to consumption:**
- 2026-05-22 14:23-14:41 UTC — Cascading from SYN-INC-001 (ticket creation failed during API
  outage: 18 min)

**Incident history this window:** 0 own incidents; 1 cascading impact from SYN-INC-001.

**Budget status:** HEALTHY — 95.8% remaining.

**Assessment:** GREEN — ticket-service is within SLO with significant margin. The 432-minute
budget reflects its Tier-2 classification with a 99.0% SLO. Cascading impact is contained.

---

### SYN-SVC-004 — log-ingestion

| Metric                          | Value                              |
|---------------------------------|------------------------------------|
| SLO target                      | 99.0% availability                 |
| Error budget (minutes)          | (1 - 0.990) × 43,200 = **432 min** |
| Downtime recorded (minutes)     | 310.2 min                          |
| Budget consumed                 | 310.2 / 432 = **71.8%**            |
| Budget remaining                | 28.2% (121.8 minutes)              |

**Events contributing to consumption:**
```
2026-05-08: gRPC cert timeout — 47 min
2026-05-14: OOMKill restart loop — 83 min
2026-05-18: PostgreSQL slow query dependency — 31 min
2026-05-22: Degraded during SYN-INC-001 — 149.2 min
Total: 310.2 min
```

**Burn rate (observed):** 310.2 / 29 days elapsed = 10.7 min/day
**Projected at current rate:** 10.7 × 9 days remaining = 96.3 min additional consumption
**Projected end-of-window consumed:** 310.2 + 96.3 = 406.5 min (94.1% of budget — within budget
but very tight)

**Incident history this window:** 3 own incidents + 1 cascading from SYN-INC-001.

**Budget status:** CRITICAL — SLO ADR filed (WORKED_SLO_DECISION.md). Burn rate alert
being implemented. 28.2% remaining with 9 days to go. Any further degradation will exhaust
budget.

**Assessment:** YELLOW-CRITICAL — addressed in ADR-2026-004. Active monitoring required.

---

### SYN-SVC-005 — alert-manager

| Metric                          | Value                              |
|---------------------------------|------------------------------------|
| SLO target                      | 99.9% availability                 |
| Error budget (minutes)          | (1 - 0.999) × 43,200 = **43.2 min** |
| Downtime recorded (minutes)     | 3.4 min                            |
| Budget consumed                 | 3.4 / 43.2 = **7.9%**              |
| Budget remaining                | 92.1% (39.8 minutes)               |

**Events contributing to consumption:**
- 2026-05-22 14:25-14:28 UTC — Brief webhook processing delay during SYN-INC-001 (3.4 min)

**Incident history this window:** 0 own incidents; 1 brief cascading impact.

**Budget status:** HEALTHY — 92.1% remaining despite having the tightest SLO (99.9%).

**Note:** Alert-manager's 43.2-minute total budget means any significant outage immediately
threatens SLO compliance. Its current health is good, but this service should be protected with
the highest operational care. The 99.9% SLO is appropriate given that alert-manager failure
means monitoring goes dark.

**Assessment:** GREEN — within SLO. Maintain vigilance given narrow budget.

---

## Budget Summary Table

| Service ID   | Service Name       | SLO   | Budget (min) | Consumed (min) | Consumed % | Remaining % | Status   |
|--------------|--------------------|-------|-------------|----------------|------------|-------------|----------|
| SYN-SVC-001  | opsbridge-api      | 99.5% | 216         | 86.4           | 40.0%      | 60.0%       | WATCH    |
| SYN-SVC-002  | opsbridge-frontend | 99.5% | 216         | 129.1          | 59.7%      | 40.3%       | WATCH    |
| SYN-SVC-003  | ticket-service     | 99.0% | 432         | 18.0           | 4.2%       | 95.8%       | GREEN    |
| SYN-SVC-004  | log-ingestion      | 99.0% | 432         | 310.2          | 71.8%      | 28.2%       | CRITICAL |
| SYN-SVC-005  | alert-manager      | 99.9% | 43.2        | 3.4            | 7.9%       | 92.1%       | GREEN    |

---

## Burn Rate Assessment

### Definition
Burn rate = (error budget consumed per day) / (error budget per day at exactly-meeting SLO pace)

A burn rate of 1.0 means the service is consuming its budget at exactly the rate that would
exhaust it at window close — sustainable. A burn rate of 6.0 means the budget will be exhausted
in 1/6 of the window (5 days for a 30-day window).

| Service ID   | Daily consumption (min) | Sustainable daily rate (min) | Burn Rate | Alert threshold |
|--------------|------------------------|------------------------------|-----------|-----------------|
| SYN-SVC-001  | 2.88 (86.4 / 30 days)  | 7.2 (216 / 30)               | 0.40      | < 6.0 — OK      |
| SYN-SVC-002  | 4.30                   | 7.2                          | 0.60      | < 6.0 — OK      |
| SYN-SVC-003  | 0.60                   | 14.4                         | 0.04      | < 6.0 — OK      |
| SYN-SVC-004  | 10.34 (310.2 / 30 days) | 14.4 (432 / 30)             | 0.72      | < 6.0 — OK (but 3 separate incidents is concerning) |
| SYN-SVC-005  | 0.11                   | 1.44                         | 0.08      | < 6.0 — OK      |

All services are below the 6x burn rate alert threshold for the full window. However, the
day-of-incident burn rate for SYN-SVC-004 on 2026-05-22 was 149.2 minutes / 1 day = 103x
the sustainable rate — which is why burn rate alerts are being added (see ADR-2026-004).

---

## Services Needing Attention

### SYN-SVC-004 (log-ingestion) — CRITICAL

**Why it needs attention:**
- 71.8% budget consumed with 9 days remaining
- 3 separate incidents of own failures this window (not just cascading)
- OOMKill incident (memory sizing) and cert timeout (dependency) suggest systemic reliability
  gaps rather than random events
- No dead-letter queue — events are lost when service is down
- ADR filed; burn rate alert being implemented

**Recommended actions:**
1. Implement burn rate alert (ADR-2026-004 — due 2026-06-05)
2. Schedule Q3 reliability investment: memory limits, circuit breaker, DLQ
3. Monitor daily until window closes 2026-06-01

---

### SYN-SVC-002 (opsbridge-frontend) — WATCH

**Why it needs attention:**
- 59.7% budget consumed — highest consumption among Tier-1 services
- Incident history shows frontend has had own reliability issues (nginx config error 2026-05-12)
  separate from the API cascade
- Missing observability (no latency alert, no request_duration metric) means future issues
  may be slower to detect

**Recommended actions:**
1. Add missing latency alert and request_duration metric (Observability Gap Runbook — GAP-004)
2. Review CDN → frontend → API dependency chain for circuit breaking opportunities
3. Post-window review: assess whether 99.5% SLO target is appropriate for frontend

---

### SYN-SVC-001 (opsbridge-api) — RECOVERING

**Why it warrants mention:**
- 40% consumed from a single incident — the May 22 event was significant
- Readiness probe fix (AI-1 from postmortem) has not yet been deployed
- Re-deployment of v2.1.4 with probe fix is scheduled but not complete

**Recommended actions:**
1. Deploy AI-1 (readiness probe) before next release (due 2026-06-07)
2. Add manifest linting to CI (AI-2, due 2026-06-12)
3. No further incidents this window — maintain vigilance

---

## Overall Reliability Health

**Status: YELLOW**

**Assessment:** The OpsBridge platform is operationally stable but showing reliability stress
in two services. The May 22 incident was the primary driver of budget consumption across
multiple services, and the post-incident response was effective (18-minute user-visible impact,
rollback completed in 12 minutes). The underlying conditions that caused the incident are being
addressed through a structured action item process.

Log-ingestion is the primary reliability concern: it has its own history of incidents beyond the
May 22 cascade and is at risk of budget exhaustion. Its ADR has been filed and a burn rate alert
is being implemented.

**What "YELLOW" means:** One service is in a critical budget position. No services have missed
their SLO this window yet. The platform is functioning and user-visible. Active monitoring and
specific actions are in progress.

**What would make it RED:** If SYN-SVC-004 exhausts its budget before window close, or if a
new SEV-1/SEV-2 incident occurs for SYN-SVC-001 or SYN-SVC-002 in the remaining 9 days.

**What would make it GREEN:** SYN-SVC-004 closes within budget; readiness probe deployed to
SYN-SVC-001; observability gaps closed for SYN-SVC-002.

---

## Executive One-Liner

OpsBridge API has consumed 40% of its 30-day error budget due to the May 22 incident; no further
incidents this window before June 1 are required, and log-ingestion remains the highest-risk
service with 71.8% budget consumed and a burn rate alert being implemented.

---

## Validation Checklist

- [x] All 5 services from slo-windows.csv covered
- [x] Budget calculation shown for each service (formula + numbers)
- [x] Consumed vs. remaining documented per service
- [x] Burn rate assessed per service
- [x] Services needing attention called out specifically
- [x] Recommendations per service
- [x] Overall health status with rationale (YELLOW)
- [x] Executive one-liner provided
