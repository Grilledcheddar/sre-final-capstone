# Module 03 Solution — Service and Dependency Mapping

## Complete Answer

Module 03 requires four evidence documents: a completed service inventory, a completed dependency map, a blast-radius analysis, and validation tool output. What follows is the reasoning path, the key factual findings, and annotated examples of strong versus weak evidence for each required document.

---

## Reasoning Path

**Step 1: Read services.csv before touching any template.**

Every value in your service inventory must come from `labs/sample-data/services.csv`. Engineers who fill in the inventory from memory or from the lesson's tier table introduce errors. The CSV is authoritative.

The correct answers from services.csv are:

- Tier-1 services (3): SYN-SVC-001 (opsbridge-frontend), SYN-SVC-002 (opsbridge-api), SYN-SVC-003 (opsbridge-db)
- Tier-2 services (4): SYN-SVC-004 (log-ingestion), SYN-SVC-005 (metrics-collector), SYN-SVC-006 (alert-manager), SYN-SVC-007 (ticket-service)
- Tier-3 services (1): SYN-SVC-008 (reporting-pipeline)
- Owner `platform_lead` (5): SYN-SVC-001, SYN-SVC-002, SYN-SVC-003, SYN-SVC-007, SYN-SVC-008
- Owner `sre_oncall` (3): SYN-SVC-004, SYN-SVC-005, SYN-SVC-006
- Degraded service: SYN-SVC-004 (log-ingestion)
- Highest SLO (99.9%): SYN-SVC-003 (opsbridge-db)

**Step 2: Read dependencies.csv and count correctly.**

The CSV has twelve dependency rows. Counting from the file:

- Synchronous dependencies: 6 (opsbridge-frontend→api, api→db, alert-manager→metrics-collector, alert-manager→ticket-service, metrics-collector→api, ticket-service→db)
- Async dependencies: 6 (api→log-ingestion, api→metrics-collector, reporting-pipeline→db, reporting-pipeline→log-ingestion, metrics-collector→log-ingestion, log-ingestion→metrics-collector)

Services that `opsbridge-api` depends on:
- opsbridge-db (synchronous, critical)
- log-ingestion (async, high)
- metrics-collector (async, high — via the /metrics scrape relationship, note this is listed as metrics-collector→api in the CSV)

Services that depend on `opsbridge-api`:
- opsbridge-frontend (synchronous, critical)
- metrics-collector (synchronous, high — scrapes /metrics endpoint)

**Step 3: Identify shared failure domains correctly.**

The highest blast-radius single point of failure is `opsbridge-db` (SYN-SVC-003). Three services depend on it: opsbridge-api (synchronous critical), reporting-pipeline (async medium), and ticket-service (synchronous medium). Because opsbridge-api is a synchronous critical dependent, a db failure causes opsbridge-api to fail, which in turn causes opsbridge-frontend to fail. The cascading blast radius of a db failure therefore includes effectively the entire user-facing platform.

The second shared failure domain is `opsbridge-api` (SYN-SVC-002). Two services depend on it directly: opsbridge-frontend (synchronous critical) and metrics-collector (synchronous high — scrape target). If the API fails, the frontend fails and metric scraping for the API's RED metrics is lost.

The third shared failure domain is `log-ingestion` (SYN-SVC-004). Three services async-depend on it: reporting-pipeline, metrics-collector, and opsbridge-api. Because all three dependencies are async, a log-ingestion failure causes observability and reporting degradation rather than hard failures. This is why log-ingestion is classified as the second-largest failure domain by service count but is less severe in immediate user impact than an opsbridge-db failure.

**Step 4: Trace user journeys accurately.**

Journey 1 (user-login): opsbridge-frontend → opsbridge-api → opsbridge-db. All hops synchronous, all critical. If any hop in this chain fails, the login journey is completely broken for all users.

Journey 2 (dashboard-load): Same synchronous chain as user-login for persistent state, plus async path through metrics-collector for metrics display. A metrics-collector failure degrades the dashboard (missing metrics widgets) but does not break login or core state loading.

Journey 3 (alert-to-ticket): Two paths. Path A (alert evaluation): alert-manager → metrics-collector (synchronous). Path B (ticket creation): alert-manager → ticket-service → opsbridge-db (synchronous chain). If log-ingestion fails, the alert-to-ticket journey itself is not broken — neither alert-manager nor ticket-service has a synchronous dependency on log-ingestion. However, the metrics-collector's operational logs are not shipped, reducing observability of the alerting pipeline itself.

---

## Evidence References

Strong Module 03 evidence will reference the following specific data points:

- The exact row counts from services.csv (8 services, 3 tier-1, 4 tier-2, 1 tier-3)
- The exact dependency count from dependencies.csv (12 rows)
- The specific services that constitute each shared failure domain
- The blast radius of opsbridge-db expressed as a count of affected services and which user journeys are broken
- The validation tool output from `python tools/capstoneops.py dependencies`
- The date and time of the lab session

---

## Common Wrong Approaches

**Wrong approach 1: Listing blast radius by service tier instead of by dependency graph.**

A common mistake is to write: "If opsbridge-db fails, all tier-1 services are affected." This is imprecise. Blast radius must be derived from the actual dependency graph, not from tier classification. Tier-2 services that have synchronous dependencies on a tier-1 service are also in the blast radius. Tier-3 services with only async dependencies may be degraded but not failed. Tier classification is a useful shortcut, but the dependency map is the authoritative source.

**Wrong approach 2: Treating all async dependencies as harmless.**

An async dependency means the source service will not immediately fail when the target fails. It does not mean the failure is without consequence. A failure of log-ingestion means that logging gaps accumulate in opsbridge-api, reporting-pipeline, and metrics-collector. In a prolonged incident, these gaps become a post-mortem problem: the timeline of events cannot be reconstructed from logs because logs were not delivered. Strong answers acknowledge that async failures degrade observability and may violate compliance logging requirements.

**Wrong approach 3: Omitting the log-ingestion→metrics-collector dependency.**

The CSV includes a row where log-ingestion (SYN-SVC-004) is the source and metrics-collector (SYN-SVC-005) is the target, with dependency type async. This represents the fact that log-ingestion exposes its own pipeline metrics, which metrics-collector scrapes. Some learners miss this row because they think of log-ingestion as only a target, not a source. Every row in dependencies.csv represents a real relationship. Read all twelve.

**Wrong approach 4: Computing the blast radius of opsbridge-api without tracing through to opsbridge-frontend.**

If opsbridge-api fails, opsbridge-frontend also fails because the dependency is synchronous and critical. A blast radius analysis for opsbridge-api that stops at "opsbridge-frontend degrades" is incorrect. The dependency chain continues: opsbridge-frontend failure means the user-login and dashboard-load journeys are completely broken for all users of the OpsBridge platform. The full blast radius includes the user impact, not just the service list.

---

## What a Strong Portfolio Answer Looks Like

In the final portfolio defense, the reviewer may ask: "Walk me through your blast radius analysis for opsbridge-db."

A strong answer:

"My blast radius analysis for opsbridge-db is in `labs/evidence/03-service-dependency-mapping/blast-radius-analysis.md`. I found three direct dependents: opsbridge-api (synchronous critical), ticket-service (synchronous medium), and reporting-pipeline (async medium). Because opsbridge-api is a synchronous critical dependent, an opsbridge-db failure immediately causes opsbridge-api to fail as well. That in turn causes opsbridge-frontend to fail, since the frontend has a synchronous critical dependency on the api. The user impact is complete failure of the user-login and dashboard-load journeys for all users. The alert-to-ticket journey loses ticket persistence because ticket-service also has a synchronous dependency on opsbridge-db. The reporting-pipeline degrades rather than fails outright because its dependency on opsbridge-db is async. I verified this analysis against the capstoneops.py output, which confirmed opsbridge-db as the highest blast-radius single point of failure. I filed a finding in my dependency map noting that opsbridge-db has no HA configuration according to cloud-resources.csv (SYN-CR-002), which means there is no automatic failover if the database instance fails."

A weak answer:

"The database is very important. If it goes down, the API goes down too. This is because the API needs the database."

The difference is specificity: named services, named dependency types, named user journeys, filed findings, and cross-references to other data sources.
