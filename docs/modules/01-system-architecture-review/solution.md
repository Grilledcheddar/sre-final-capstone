# Module 01 Solution — System Architecture Review

## Complete Answer

The lab produces five documents. What follows is the reasoning path a strong learner takes, annotated examples of key sections, and notes on common divergences between strong and weak answers.

---

## Reasoning Path

**Start with the reference architecture, not the templates.**

A learner who opens the template first and fills it in by guessing will write generic architecture-review language that does not reflect the actual OpsBridge architecture. Read the reference architecture completely before touching any template. Take rough notes. Then open the template.

**Categorize before you detail.**

Before writing prose, categorize every component: what tier is it, is it a SPOF, is it internal or external? Getting the categories right gives you the skeleton. The prose fills in the reasoning.

**Trace journeys from the outside in.**

User journeys start at the browser, not at the API. A common mistake is starting the journey trace from the API gateway and forgetting that the user's DNS lookup, TLS handshake, and browser rendering are all part of the journey and all have failure modes.

**Map failure domains by asking "what shares a failure condition?"**

Failure domains group components that fail together when a shared dependency fails. Ask: "If ops-db goes down, what list of components can no longer serve requests?" That list is a failure domain. Then ask: "If SYN-SVC-001 goes down, what list of components are affected?" That is a different domain. The overlap between domains is particularly important — it reveals amplified risk.

---

## Annotated Example: Component Inventory (selected rows)

```markdown
| ID | Name | Role | Tier | Owner | SPOF? | Notes |
|---|---|---|---|---|---|---|
| SYN-SVC-001 | auth-service | Authentication and token issuance | 1 | platform_lead | Yes | All authenticated requests pass through this service. No secondary instance noted in reference architecture. |
| SYN-SVC-006 | queue-worker | Async job processing | 2 | platform_lead | Partial | Failure delays async processing (alert activation, background jobs) but does not block synchronous user requests. Queue messages accumulate. |
| ops-db | Primary database | Persistent storage for all application services | 1 | platform_lead | Yes | Shared by SYN-SVC-001, SYN-SVC-002, SYN-SVC-003, SYN-SVC-005, SYN-SVC-008. Single point of failure for the entire application layer. |
| External ticketing | Ticketing integration | Receives incident and change tickets from SYN-SVC-005 | 3 | External vendor | Partial | Failure prevents ticket creation but does not affect user-facing operations. SYN-SVC-005 should queue failed ticket creation attempts. |
```

**What makes these rows strong:**

- SPOF assessments include reasoning, not just Yes/No.
- Notes column captures operational implications, not just descriptions.
- "Partial" SPOFs are explained with the specific scope of the failure.

---

## Annotated Example: User Journey Trace (Login)

```markdown
# Journey 1 — User Login

Starting point: User navigates to dashboard.opsbridge.example.test in browser.

Step 1: DNS resolution for dashboard.opsbridge.example.test (external DNS — not under OpsBridge control)
Step 2: TLS handshake with dashboard frontend server
Step 3: Dashboard frontend served to browser (static assets)
Step 4: Browser submits login credentials via POST to api.opsbridge.example.test/auth/login
Step 5: API gateway receives request, routes to SYN-SVC-001
Step 6: SYN-SVC-001 validates credentials against ops-db (users table)
Step 7: SYN-SVC-001 issues session token, stores session record in ops-cache
Step 8: API gateway returns token to browser
Step 9: Browser stores token, requests dashboard data via GET api.opsbridge.example.test/dashboard
Step 10: API gateway validates token (SYN-SVC-001 token check), forwards to SYN-SVC-002 and SYN-SVC-003
Step 11: Response assembled and returned to browser
Step 12: Dashboard rendered

Critical path components (failure blocks login):
- DNS (Step 1) — external, no OpsBridge control
- TLS infrastructure (Step 2) — external certificate authority dependency
- API gateway (Steps 4, 8, 9) — single entry point
- SYN-SVC-001 (Steps 5, 10) — required for credential validation and token check
- ops-db (Step 6) — required for credential lookup
- ops-cache (Step 7) — required for session storage; if unavailable, token cannot be issued

Non-critical path components (failure degrades but does not block login):
- SYN-SVC-006, SYN-SVC-007, SYN-SVC-008 — not involved in login journey
```

---

## Annotated Example: Trust Boundary Analysis (External to API Gateway)

```markdown
# Trust Boundary 1: External (Internet) to API Gateway

Boundary name: Public API boundary

What crosses it:
- HTTPS requests from browsers (dashboard users)
- HTTPS requests from external API clients
- TLS-encrypted responses

What is protected:
- All internal service endpoints (not directly reachable from the internet)
- Internal service-to-service communication
- Data layer (ops-db, ops-cache, ops-queue)

Controls in place:
- TLS encryption required (HTTP not accepted)
- Authentication token required for all non-login endpoints
- Rate limiting applied at the gateway level
- Request validation (malformed requests rejected before routing)

What would happen if bypassed:
- An attacker could reach internal service APIs directly without authentication
- Internal services that trust network adjacency (not token-based auth) would be vulnerable
- Data layer could be directly queried if service accounts use IP-based rather than token-based auth

Monitoring and alerting:
- 401 and 403 response rate monitored by SYN-SVC-004
- Alert fires if 401 rate exceeds threshold (credential stuffing indicator)
- TLS certificate expiry monitoring required (noted as gap — not confirmed in reference architecture)
```

---

## Annotated Example: Failure Domain Map (excerpt)

```markdown
# Domain 1: Authentication Domain

Components: SYN-SVC-001, ops-cache (session storage), ops-db (user credentials)

Trigger failure: SYN-SVC-001 becomes unavailable OR ops-db becomes unavailable for auth queries

Blast radius: ALL authenticated user sessions fail. No new logins possible. All requests requiring token validation fail.

Blast radius scope: user_alpha, user_beta, platform_lead — all user roles.
sre_oncall access via non-browser tooling (CLI, API keys) may be separately configured and unaffected — depends on whether those paths bypass the web auth flow.

Recovery dependency: SYN-SVC-001 must recover. If ops-db was the cause, it must recover first. Existing valid tokens in ops-cache may allow short-term operation if SYN-SVC-001 can serve cached token validations — depends on implementation.

# Cross-Domain Failure: ops-db Failure

If ops-db fails, multiple domains fail simultaneously:
- Authentication Domain (credential lookup fails)
- Core Operations Domain (ops-gateway cannot read or write operational data)
- Ticketing Domain (ticket service loses persistence)
- Reporting Domain (report service cannot generate reports)

This is the highest-severity single-component failure scenario in OpsBridge. ops-db is effectively a shared SPOF across all application domains.
```

---

## Evidence References

Strong Module 01 evidence will reference:
- Specific sections or line numbers from `docs/REFERENCE_ARCHITECTURE.md`.
- Specific service IDs and their relationships.
- Explicit uncertainty notes where the reference architecture is ambiguous.

---

## Common Wrong Approaches

**Wrong approach 1:** Listing failure domains as individual services ("Domain 1: SYN-SVC-001, Domain 2: SYN-SVC-002"). Failure domains group services that fail together, not one service per domain.

**Wrong approach 2:** Describing trust boundaries in abstract security terms without connecting them to specific OpsBridge components. ("A trust boundary protects sensitive data" — this is true of all trust boundaries and tells a reviewer nothing about OpsBridge specifically.)

**Wrong approach 3:** Tracing user journeys only from the API gateway inward. Missing the external DNS and TLS steps means the journey trace understates the number of external dependencies.

---

## What a Strong Portfolio Answer Looks Like

At the portfolio defense, the reviewer may ask:

"If ops-db went down right now, what would break for users?"

Strong answer: "Based on my architecture review, ops-db is a shared dependency for SYN-SVC-001, SYN-SVC-002, SYN-SVC-003, SYN-SVC-005, and SYN-SVC-008. An ops-db failure would immediately break user login (SYN-SVC-001 loses credential lookup), all dashboard data reads (SYN-SVC-003 serves no operational data), and report generation (SYN-SVC-008 cannot query report data). Ticket creation via SYN-SVC-005 would also fail. The only application tier component that could remain partially functional is SYN-SVC-006, since it reads from ops-queue rather than ops-db directly — though it would eventually fail too if the jobs it processes require ops-db writes. This is documented in my failure domain map under 'Cross-Domain Failure: ops-db Failure.'"

That answer is specific, derives from documented evidence, and references where the evidence lives.
