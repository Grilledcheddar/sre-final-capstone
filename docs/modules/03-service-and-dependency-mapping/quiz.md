# Module 03 Quiz — Service and Dependency Mapping

Answer all questions in writing. For multiple-choice questions, write the letter of your answer and a one-sentence justification. For short-answer and scenario questions, write at least two complete sentences.

Save your answers in `labs/evidence/03-service-dependency-mapping/quiz-answers.md`.

---

## Questions

**1.** (Multiple choice) According to `services.csv`, which service has the highest SLO target in the OpsBridge platform?

A. SYN-SVC-001 (opsbridge-frontend), at 99.5%
B. SYN-SVC-002 (opsbridge-api), at 99.5%
C. SYN-SVC-003 (opsbridge-db), at 99.9%
D. SYN-SVC-006 (alert-manager), at 99.0%

**2.** (Multiple choice) The `dependencies.csv` row `SYN-SVC-002,opsbridge-api,SYN-SVC-004,log-ingestion,async,high,...` means which of the following?

A. log-ingestion must be healthy for opsbridge-api to process any request.
B. opsbridge-api ships logs asynchronously to log-ingestion; a log-ingestion failure degrades observability but does not stop api from serving requests.
C. log-ingestion calls opsbridge-api to retrieve log data on demand.
D. The two services share the same database instance and must be updated together.

**3.** (Multiple choice) Which service is the highest blast-radius single point of failure in the OpsBridge platform?

A. SYN-SVC-001 (opsbridge-frontend), because it is the user-facing entry point.
B. SYN-SVC-002 (opsbridge-api), because it is depended on by two services.
C. SYN-SVC-003 (opsbridge-db), because opsbridge-api, ticket-service, and reporting-pipeline all depend on it.
D. SYN-SVC-004 (log-ingestion), because three services depend on it asynchronously.

**4.** (Multiple choice) What does "tier-1" classification mean for an SRE on-call response to an alert about a tier-1 service?

A. The service can wait until business hours to investigate because it is well-monitored.
B. The service must be investigated immediately because its failure causes widespread, immediate user-facing impact, and its SLO scope is mandatory.
C. The service is owned by the security team and requires a security review before any remediation.
D. The service has a lower SLO target because it is expected to be less reliable.

**5.** (Short answer) Explain the difference between a synchronous dependency and an async dependency. Using a specific example from `dependencies.csv`, describe what would happen to the source service if the target service failed in each case.

**6.** (Short answer) SYN-SVC-004 (log-ingestion) is currently in a `degraded` health status according to `services.csv`. Using the dependency map, identify every service that is affected by this degradation and classify each as: directly degraded (depends on log-ingestion async) or unaffected. Explain your classification.

**7.** (Multiple choice) In the alert-to-ticket user journey, what happens if log-ingestion (SYN-SVC-004) fails completely?

A. All alerts stop firing because alert-manager cannot evaluate rules without log-ingestion.
B. The ticket-service stops accepting new tickets because it depends on log-ingestion for persistence.
C. The alert-manager continues to evaluate rules and create tickets, but metrics-collector and reporting-pipeline lose log shipping, creating observability gaps.
D. The entire alert-to-ticket journey fails because all services in the path have a synchronous dependency on log-ingestion.

**8.** (Scenario) `sre_oncall` receives a page at 03:15 that `opsbridge-frontend` is returning 502 errors for all users. Before looking at any logs, `sre_oncall` should check the health of which other service first, and why? Use the dependency map to support your answer.

**9.** (Multiple choice) A service's "blast radius" is correctly defined as which of the following?

A. The number of users who are directly impacted when a service is down.
B. The set of services that are degraded or failed as a result of a specific service failing, computed by traversing the dependency graph upstream.
C. The cost-per-minute of downtime for a given service, calculated from revenue and user count.
D. The number of downstream services that share the same database instance.

**10.** (Evidence interpretation) A learner's dependency map shows the following entry for `opsbridge-db`:

```
opsbridge-db (SYN-SVC-003)
Upstream: none
Downstream: opsbridge-api (sync), reporting-pipeline (async)
```

Identify at least one error in this entry and explain what the correct entry should show.

---

## Answer Key

**1. C**

Explanation: `services.csv` shows SYN-SVC-003 (opsbridge-db) with `slo_target` of 99.9%, the highest in the file. opsbridge-frontend and opsbridge-api are at 99.5%. Tier-2 and tier-3 services are at 99.0% and 95.0% respectively.

**2. B**

Explanation: The dependency type is `async`, which means opsbridge-api publishes logs asynchronously to log-ingestion independently of request processing. The notes column in the CSV confirms this: "API ships structured logs to log-ingestion pipeline; degradation causes log gaps not outages." Option A describes a synchronous critical dependency. Option C reverses the direction. Option D is unrelated to the dependency type.

**3. C**

Explanation: opsbridge-db (SYN-SVC-003) has three direct dependents: opsbridge-api (synchronous critical), reporting-pipeline (async medium), and ticket-service (synchronous medium). Because opsbridge-api is a synchronous critical dependent, a db failure cascades to opsbridge-frontend as well, making the total blast radius four services plus all user journeys that traverse the API. Option D is incorrect because log-ingestion's three dependents are all async, limiting the failure to degradation rather than hard failure.

**4. B**

Explanation: The lesson and lesson's tier table both define tier-1 services as causing "immediate, widespread user-facing impact" when they fail, and SLO scope is mandatory. Option A is wrong — tier-1 services require immediate response precisely because their failure has wide user impact. Options C and D misrepresent the meaning of tier classification.

**5.** Strong answers will include:

A synchronous dependency is a blocking call — the source service cannot complete a request without a successful response from the target service. If the target fails, the source fails or times out on that request. Example from `dependencies.csv`: `SYN-SVC-001,opsbridge-frontend,...SYN-SVC-002,opsbridge-api,synchronous,critical` — if opsbridge-api fails, opsbridge-frontend cannot serve any page, because every UI interaction proxies through the api.

An async dependency is non-blocking — the source service publishes messages or events independently and does not wait for the target to confirm processing. If the target fails, the source continues to operate (possibly with degraded functionality). Example: `SYN-SVC-002,opsbridge-api,...SYN-SVC-004,log-ingestion,async,high` — if log-ingestion fails, opsbridge-api continues serving requests normally; the only consequence is that structured logs are not forwarded, creating observability gaps.

**6.** Strong answers will include:

Services that depend on log-ingestion (SYN-SVC-004) — consulting `dependencies.csv`:
- opsbridge-api (SYN-SVC-002) has an async high dependency on log-ingestion — directly degraded (log gaps)
- reporting-pipeline (SYN-SVC-008) has an async low dependency on log-ingestion — directly degraded (compliance reports may be incomplete)
- metrics-collector (SYN-SVC-005) has an async low dependency on log-ingestion — directly degraded (metrics-collector's own operational logs not shipped)

Services unaffected: opsbridge-frontend (no direct dependency on log-ingestion), opsbridge-db (no dependency on log-ingestion), alert-manager (no direct dependency on log-ingestion), ticket-service (no dependency on log-ingestion).

Note: This matches the current real state — log-ingestion is in `degraded` status in services.csv, and the platform continues to function for user journeys while observability is reduced.

**7. C**

Explanation: alert-manager (SYN-SVC-006) has synchronous dependencies on metrics-collector (for rule evaluation) and ticket-service (for ticket creation). Neither of those services has a synchronous dependency on log-ingestion. The alert-to-ticket journey's core function — evaluate rule, fire alert, create ticket — continues to work. However, metrics-collector has an async dependency on log-ingestion for shipping its own operational logs, so observability of the alerting pipeline is degraded. Options A, B, and D are incorrect because they assume synchronous dependencies that do not exist in the dependency map.

**8.** Strong answers will include:

`sre_oncall` should immediately check the health of `opsbridge-api` (SYN-SVC-002), because opsbridge-frontend has a synchronous critical dependency on opsbridge-api. A 502 error from the frontend almost always indicates that the upstream service the frontend is proxying to — opsbridge-api — is returning errors or is unreachable. The health check endpoint for opsbridge-api is `/api/health` on port 8080, as shown in `kubernetes-objects.yaml`. If opsbridge-api is unhealthy, the next check is opsbridge-db, because the api has a synchronous critical dependency on the database. This top-down traversal of the dependency chain is the standard first-responder approach: start at the layer closest to the user, confirm it is receiving the failure from upstream, then move upstream.

**9. B**

Explanation: The lesson defines blast radius as the set of services degraded or failed when a specific service fails, computed by traversing the dependency graph upstream (finding all services that depend, directly or indirectly, on the failed service). Option A describes user impact, which is a downstream consequence of blast radius but not the definition. Option C describes financial impact. Option D is a subset of blast radius for a specific case (shared database) but is not the general definition.

**10.** The entry is missing at least one downstream dependent. According to `dependencies.csv`, `ticket-service` (SYN-SVC-007) has a synchronous dependency on `opsbridge-db`. The correct downstream list should be:

- opsbridge-api (SYN-SVC-002) — synchronous, critical
- reporting-pipeline (SYN-SVC-008) — async, medium
- ticket-service (SYN-SVC-007) — synchronous, medium

The learner's entry omitted ticket-service, which is a significant error: ticket-service's synchronous dependency means it fails when the database fails, affecting the alert-to-ticket user journey. A corrected entry would list all three downstream dependents with dependency types noted.
