# Worked Architecture Review — OpsBridge Platform
# Document: WORKED_ARCHITECTURE_REVIEW.md
# Prepared by: sre_oncall
# Review date: 2026-06-01
# Status: COMPLETE — study example

---

## Purpose of This Document

This is a fully worked example of an architecture review for the OpsBridge platform. It shows
the reasoning process at each step, what strong evidence looks like, and explicitly calls out
what a weak answer looks like so you can distinguish between them.

---

## Section 1 — Service Inventory

### Input
Query the service registry and infrastructure manifests to enumerate all running services.

### Evidence Captured

| Service ID   | Service Name       | Tier   | Technology          | Owner        | Port(s)   | Namespace   |
|--------------|--------------------|--------|---------------------|--------------|-----------|-------------|
| SYN-SVC-001  | opsbridge-api      | 1      | Go / REST           | platform_lead | 8080      | ops-prod    |
| SYN-SVC-002  | opsbridge-frontend | 1      | React / Nginx       | platform_lead | 443/80    | ops-prod    |
| SYN-SVC-003  | ticket-service     | 2      | Python / FastAPI    | sre_oncall   | 8081      | ops-prod    |
| SYN-SVC-004  | log-ingestion      | 2      | Go / gRPC           | sre_oncall   | 9090      | ops-prod    |
| SYN-SVC-005  | alert-manager      | 2      | Python / Celery     | platform_lead | 8082      | ops-prod    |
| SYN-SVC-006  | auth-service       | 1      | Node.js / Express   | security_reviewer | 8443 | ops-prod   |
| SYN-SVC-007  | metrics-collector  | 2      | Go / Prometheus     | sre_oncall   | 9091      | ops-prod    |
| SYN-SVC-008  | notification-svc   | 3      | Python / Celery     | user_beta    | 8083      | ops-prod    |

### Completeness Check
- Total services found: 8
- Services with defined owners: 8/8
- Services with tier classification: 8/8
- Services with documented ports: 8/8
- Missing: SYN-SVC-004 has no documented backup/replica path — flagged as risk

### Reasoning
All 8 services were found by cross-referencing:
1. Kubernetes namespace manifest: `kubectl get deployments -n ops-prod`
2. Service registry YAML at `infra/services/registry.yaml`
3. Terraform resource definitions at `infra/terraform/services.tf`

No orphaned services were found (no services in namespace without registry entry). One discrepancy:
SYN-SVC-008 notification-svc runs in ops-prod but its Terraform definition lives in the staging
module — this is flagged as a configuration drift risk.

---

## Section 2 — Network Boundaries

### Input
Review network policies, ingress definitions, and security group rules.

### Evidence Captured

```
External (Internet)
        |
   [CDN / WAF]  — cdn.opsbridge.example.test
        |
   [Ingress Controller]  — api.opsbridge.example.test, opsbridge.example.test
        |
   ┌────────────────────────────────────────┐
   │          ops-prod namespace             │
   │                                        │
   │  [SYN-SVC-002 frontend] ──────────────►│──► SYN-SVC-001 api (8080)
   │                                        │
   │  [SYN-SVC-001 api] ───────────────────►│──► SYN-SVC-003 ticket-service (8081)
   │                                    │   │──► SYN-SVC-004 log-ingestion (9090)
   │                                    │   │──► SYN-SVC-006 auth-service (8443)
   │                                    │   │
   │  [SYN-SVC-005 alert-manager] ─────►│   │──► SYN-SVC-007 metrics-collector (9091)
   │                                        │──► SYN-SVC-008 notification-svc (8083)
   │                                        │
   └────────────────────────────────────────┘
        |                         |
   [PostgreSQL]            [Object Storage]
   (single replica)        (SYN-CR-006 — public read OPEN)
```

### Network Policy Gaps Identified
1. SYN-SVC-008 notification-svc has no NetworkPolicy — it can reach all services in namespace
2. SYN-SVC-007 metrics-collector is reachable from outside namespace (no egress restriction)
3. Object storage SYN-CR-006 has public read enabled — external access without authentication

### Reasoning
Network boundaries were documented by:
1. Running `kubectl get networkpolicies -n ops-prod` — 5 policies found, 3 services uncovered
2. Reviewing ingress rules at `infra/k8s/ingress.yaml`
3. Running Terraform plan output to check security group rules
4. Reviewing cloud console for object storage bucket policies

---

## Section 3 — User Journey Mapping

### Journey 1: user-login

**Steps:**
1. User navigates to `opsbridge.example.test` — hits CDN, routed to SYN-SVC-002 (frontend)
2. Frontend makes POST to `api.opsbridge.example.test/auth/login`
3. API (SYN-SVC-001) forwards to SYN-SVC-006 (auth-service) for credential validation
4. Auth-service queries PostgreSQL users table
5. On success, auth-service returns JWT; API returns session token to frontend
6. Frontend stores session token; UI renders dashboard shell

**Services on critical path:** SYN-SVC-002, SYN-SVC-001, SYN-SVC-006, PostgreSQL
**Single points of failure:** PostgreSQL (no HA), SYN-SVC-006 (single replica in observed config)
**Failure mode:** If auth-service is down, all logins fail. If PostgreSQL is down, all logins fail.

---

### Journey 2: dashboard-load

**Steps:**
1. Authenticated user loads dashboard — frontend (SYN-SVC-002) requests data from API (SYN-SVC-001)
2. API queries metrics-collector (SYN-SVC-007) for current service health metrics
3. API queries ticket-service (SYN-SVC-003) for open incident count
4. API queries alert-manager (SYN-SVC-005) for active alert list
5. API assembles response and returns to frontend
6. Frontend renders dashboard with live data

**Services on critical path:** SYN-SVC-002, SYN-SVC-001, SYN-SVC-007, SYN-SVC-003, SYN-SVC-005
**Single points of failure:** SYN-SVC-001 (API is the aggregation hub — all data flows through it)
**Failure mode:** If metrics-collector is down, dashboard shows stale data with no alert to user.
If API is down, dashboard is completely blank — no graceful degradation observed.

---

### Journey 3: alert-to-ticket

**Steps:**
1. Alert fires in monitoring system (external) — webhook POST to alert-manager (SYN-SVC-005)
2. Alert-manager evaluates routing rules, creates alert record
3. Alert-manager calls API (SYN-SVC-001) to create ticket via ticket-service (SYN-SVC-003)
4. Ticket-service writes ticket to PostgreSQL
5. Ticket-service triggers notification-svc (SYN-SVC-008) to send PagerDuty/Slack notification
6. Log-ingestion (SYN-SVC-004) receives event logs from alert-manager and ticket-service

**Services on critical path:** SYN-SVC-005, SYN-SVC-001, SYN-SVC-003, SYN-SVC-008, PostgreSQL
**Single points of failure:** PostgreSQL (ticket write fails if DB is down), SYN-SVC-001 (routing hub)
**Failure mode:** If notification-svc is down, alert fires but no one is paged — silent failure.
If log-ingestion is degraded, alert-to-ticket events are not captured — audit trail gap.

---

## Section 4 — Failure Domain Analysis

### Failure Domain 1: PostgreSQL (Single Replica)

**Evidence:**
- `infra/terraform/database.tf` shows `replica_count = 1`
- No read replica defined
- No automated failover configuration found
- RTO estimated at 15-30 minutes for manual failover

**Impact if failed:**
- user-login: TOTAL FAILURE (auth cannot validate credentials)
- dashboard-load: PARTIAL (metrics/alerts still load; ticket count fails)
- alert-to-ticket: TOTAL FAILURE (ticket writes fail; notifications may still fire)

**Blast radius:** Tier-1 and Tier-2 operations all affected within 30 seconds of DB unavailability.

**Risk rating:** CRITICAL
**Classification:** Single Point of Failure

---

### Failure Domain 2: Log-Ingestion Degradation (Observability Impact)

**Evidence:**
- SYN-SVC-004 log-ingestion consumed 71.8% of 30-day error budget in current window
- When log-ingestion is degraded, no structured logs flow to central store
- Alert-manager and ticket-service emit events to log-ingestion — if it is slow, event queue backs up
- No dead-letter queue or fallback log path defined in `infra/k8s/log-ingestion-deployment.yaml`

**Impact if failed:**
- Incident investigation becomes manual (no structured log queries)
- Audit trail gaps accumulate — compliance risk
- Alert-to-ticket events may be delayed or lost

**Blast radius:** All services that log to central store have degraded observability. Incidents take
longer to investigate. SLO burn may go undetected until user-visible impact.

**Risk rating:** HIGH
**Classification:** Observability Single Point of Failure

---

### Failure Domain 3: API as Critical Path for All User Journeys

**Evidence:**
- All 3 user journeys route through SYN-SVC-001 (opsbridge-api)
- API is the only entry point from frontend to all backend services
- No circuit breaker or fallback defined for API downstream calls
- API deployment had a readiness probe absence (root cause of SYN-INC-001)
- Current replica count: 2 (improved from 1 after SYN-INC-001)

**Impact if failed:**
- user-login: TOTAL FAILURE
- dashboard-load: TOTAL FAILURE
- alert-to-ticket: TOTAL FAILURE (alert-manager calls API to create ticket)

**Blast radius:** Complete platform outage for all user-facing operations.

**Risk rating:** HIGH
**Classification:** Architectural Single Point of Failure — no API redundancy pattern implemented

---

## Section 5 — Risk Register

| Risk ID      | Description                            | Severity | Likelihood | Priority | Owner        |
|--------------|----------------------------------------|----------|------------|----------|--------------|
| SYN-RISK-001 | PostgreSQL single replica — no HA      | CRITICAL | MEDIUM     | P1       | platform_lead |
| SYN-RISK-002 | API as sole routing hub — no fallback  | HIGH     | MEDIUM     | P1       | platform_lead |
| SYN-RISK-003 | Log-ingestion degraded — no DLQ        | HIGH     | HIGH       | P1       | sre_oncall   |
| SYN-RISK-004 | notification-svc — no NetworkPolicy    | MEDIUM   | LOW        | P2       | user_beta    |
| SYN-RISK-005 | Object storage public read enabled     | HIGH     | CONFIRMED  | P1       | security_reviewer |
| SYN-RISK-006 | Config drift: notification-svc in prod | LOW      | CONFIRMED  | P3       | platform_lead |

---

## Section 6 — Decision

### Decision: Escalate DB HA to P1 Risk

**Input to decision:**
- PostgreSQL is a single point of failure for Tier-1 services (auth, ticket writes)
- No automated failover exists
- RTO of 15-30 minutes is unacceptable for a platform with 99.5% SLO target on Tier-1 services
- The May 22 incident (SYN-INC-001) exposed the API critical path risk; DB risk is of equal severity

**Reasoning:**
A single-replica database with no read replica and no automated failover means any DB failure
triggers an immediate, complete outage of all login and ticket operations. The blast radius affects
all three documented user journeys. The current architecture has no compensating controls.

**Decision:** Escalate SYN-RISK-001 (PostgreSQL single replica) to P1. Add to the reliability
roadmap for Q3 2026. Owner: platform_lead. Target: PostgreSQL read replica + automated failover
by 2026-07-31.

**Validation of this decision:**
- Decision is backed by: failure domain analysis, user journey mapping, infra manifest review
- Decision is owned: platform_lead
- Decision has a deadline: 2026-07-31
- Decision has a success criterion: automated failover test passes with RTO < 60 seconds

---

## Section 7 — Completeness and Quality Assessment

### What a WEAK Architecture Review Looks Like

A weak review lists services without mapping dependencies:

> "Services found: API, Frontend, Auth, Tickets, Logs, Alerts, Metrics, Notifications. All services
> are running. No issues found."

**Problems with this:**
- No dependency mapping — reader cannot understand what depends on what
- No failure domain analysis — reader cannot assess blast radius
- No evidence cited — assertions are unverifiable
- "No issues found" without evidence is not a finding, it is an absence of analysis
- No user journeys — impossible to understand real-world impact of failures
- No risk register — no actionable output for engineers or leadership

### What a STRONG Architecture Review Looks Like

This document. Specifically:

1. Every service is inventoried with owner, tier, port, and namespace
2. Dependencies are mapped with directionality (what calls what)
3. Network boundaries are documented with gaps explicitly called out
4. User journeys trace the actual request path end-to-end
5. Failure domains are named, evidenced, and blast-radius quantified
6. Risks are registered with severity, likelihood, priority, and owner
7. The decision is explicit, reasoned, owned, and has a success criterion
8. All evidence cites the specific file or command that produced it

---

## Validation Checklist

- [x] All 8 services inventoried with owner and tier
- [x] Network boundaries documented with gap analysis
- [x] 3 user journeys mapped end-to-end
- [x] 3 failure domains identified with blast radius
- [x] Risk register populated with 6 entries
- [x] Decision made and owned: DB HA escalated to P1
- [x] Weak vs. strong example shown
- [x] No placeholder data — all synthetic identifiers used throughout
