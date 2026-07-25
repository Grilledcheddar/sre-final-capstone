# Module 03 Troubleshooting — Service and Dependency Mapping

Each entry describes a realistic problem a learner might encounter during the Module 03 lab, what it looks like, why it happens, how to diagnose it, and how to fix it.

---

## Problem 1 — `capstoneops.py dependencies` reports a different number of shared failure domains than my manual count

### Symptom

After running `python tools/capstoneops.py dependencies`, the tool reports, for example, two shared failure domains. The learner's manual analysis identified three. Or the tool names a different highest-blast-radius service than the learner expected.

### Likely Cause

The most common cause is a counting error in the manual analysis. Specifically, learners often miss the `ticket-service → opsbridge-db` dependency row because ticket-service appears to be a terminal node in some user journeys and learners stop tracing before reaching its database dependency. A second common cause is confusing the direction of dependencies — a row where `source=metrics-collector` and `target=log-ingestion` is sometimes read as log-ingestion depending on metrics-collector rather than the other way around.

### Inspection Step

Open `labs/sample-data/dependencies.csv` and count every row where the target column matches each candidate shared failure domain service. For opsbridge-db, count every row where `target_service` equals `opsbridge-db` or `opsbridge-db` appears in the target_service_id or target_service columns. Count: three rows should appear (opsbridge-api→db, reporting-pipeline→db, ticket-service→db). If you counted only two, you missed ticket-service. Run the same count for opsbridge-api (target) and log-ingestion (target).

### Fix

Reopen `dependencies.csv` and read it row by row, writing down the target service for each row. Group rows by target service. Count the group sizes. The group with the most rows is the highest blast-radius service. Correct your manual analysis before updating your evidence documents.

### Prevention

When building a dependency map from CSV data, always tally dependents by target first before drawing any conclusions about blast radius. A systematic count from the raw data is more reliable than reading the dependency graph visually.

---

## Problem 2 — My service inventory has only seven services, but the lesson says there are eight

### Symptom

The learner's `service-inventory.md` has only seven rows (or fewer), and the reviewer's count or the validator check indicates that one or more services are missing.

### Likely Cause

The most common missing service is SYN-SVC-008 (reporting-pipeline). It is the only tier-3 service, and some learners skip it because the lesson's tier table example focuses on tier-1 and tier-2 services. A second possibility is that the learner created the inventory from the lesson's component table rather than from `services.csv`, and the lesson example does not list all eight services in one place.

### Inspection Step

Open `labs/sample-data/services.csv` and count the data rows (excluding the header). The correct count is eight rows, with service IDs SYN-SVC-001 through SYN-SVC-008. Compare the IDs in the CSV to the IDs in your inventory. The missing ID will be obvious.

### Fix

Add the missing service row to your `service-inventory.md`. All column values must come from `services.csv`, not from memory. For SYN-SVC-008: service name is `reporting-pipeline`, owner is `platform_lead`, tier is `tier-3`, criticality is `low`, SLO target is `95.0%`, status is `healthy`.

### Prevention

Always count the rows in the source CSV before declaring the inventory complete. A quick `wc -l labs/sample-data/services.csv` (or equivalent on Windows: `(Get-Content labs/sample-data/services.csv | Measure-Object -Line).Lines`) tells you how many rows including the header. Subtract one for the header. That number is how many service rows your inventory must have.

---

## Problem 3 — I cannot figure out which direction a dependency runs

### Symptom

The learner is reading `dependencies.csv` and cannot determine whether Service A depends on Service B or Service B depends on Service A. The dependency map ends up with arrows pointing in the wrong direction.

### Likely Cause

The CSV uses `source_service` and `target_service` column names that can be read in opposite ways depending on how the learner thinks about dependencies. Some learners read "source calls target" while others read "source receives from target." There is also an asymmetric row in the file: `SYN-SVC-005,metrics-collector,SYN-SVC-002,opsbridge-api,synchronous,high,...` which means metrics-collector scrapes the api's `/metrics` endpoint — metrics-collector depends on api, not the other way around. This confuses learners who expect the api to be the source of all relationships.

### Inspection Step

Read the `notes` column in `dependencies.csv` for the confusing row. The notes column contains a plain-English description of each relationship that clarifies direction. For the metrics-collector→api row, the notes say: "Metrics-collector scrapes api /metrics endpoint for RED metrics." This confirms that metrics-collector is the consumer (source) and api is the provider (target). Source depends on target.

### Fix

For any confusing dependency row, read the notes column and restate the relationship as: "[source service] depends on [target service] for [what]." Verify this statement makes sense operationally. Then draw the arrow from source to target in your dependency map. If the note says the source "calls," "scrapes," "reads from," "writes to," or "ships to" the target, the arrow goes from source to target.

### Prevention

When building the dependency map, translate every CSV row into a plain-English sentence before drawing it. If the sentence does not make operational sense, re-read the notes column. Never draw a dependency arrow without being able to state in plain English what the source service gets from or sends to the target service.

---

## Problem 4 — The blast-radius analysis for log-ingestion looks the same as for opsbridge-db

### Symptom

The learner writes identical blast radius consequences for a log-ingestion failure and an opsbridge-db failure, describing all dependent services as "failed" in both cases. The reviewer notes that this conflates synchronous and async failures.

### Likely Cause

The learner is not distinguishing between synchronous and async dependency types when computing blast radius. Both opsbridge-db and log-ingestion have three direct dependents, but the nature of those dependencies differs fundamentally. opsbridge-db has synchronous critical dependencies that cause immediate hard failures. log-ingestion has only async dependencies, which cause degradation but not hard failure.

### Inspection Step

For each service in your blast radius analysis, look up the `dependency_type` column in `dependencies.csv` for that specific dependency relationship. A `synchronous` dependency type means the source service blocks on the target — failure is immediate and hard. An `async` dependency type means the source service operates independently — failure in the target causes the source to accumulate unsent data or lose visibility, but it continues processing requests.

### Fix

Revise the blast radius analysis for log-ingestion. Instead of marking dependent services as "failed," mark them as "degraded — log gaps accumulating." The affected services (opsbridge-api, reporting-pipeline, metrics-collector) continue to operate but lose log delivery to the ingestion pipeline. This is a meaningful operational impact — compliance logs are not captured, post-mortem timelines become incomplete — but it is not a hard failure of those services.

### Prevention

Create two categories in every blast radius analysis: "Hard impact" (synchronous required dependency fails → source service fails) and "Soft impact" (async dependency fails → source service continues but loses a capability). The distinction is operationally critical: hard impacts require immediate escalation, soft impacts require investigation and monitoring.

---

## Problem 5 — My user journey trace for dashboard-load shows log-ingestion as a synchronous step

### Symptom

The learner's journey trace for the dashboard-load journey includes log-ingestion as a required synchronous step, making the conclusion that a log-ingestion failure breaks dashboard loading for users.

### Likely Cause

The learner is not distinguishing between the sync path (frontend→api→db, which is the data path for loading dashboard state) and the async path (api→log-ingestion, which is logging side-channel only). The log-ingestion relationship is shown in `dependencies.csv` as async, but learners sometimes include it in the journey trace because they see "log-ingestion" referenced in the api's dependency list.

### Inspection Step

Return to `dependencies.csv` and find the row `SYN-SVC-002,opsbridge-api,SYN-SVC-004,log-ingestion,async,high`. The `dependency_type` is `async`. The notes confirm: "degradation causes log gaps not outages." Log-ingestion is not in the synchronous data path for the dashboard-load journey.

### Fix

Remove log-ingestion from the synchronous path of the dashboard-load journey trace. The synchronous path is: opsbridge-frontend → opsbridge-api → opsbridge-db. The dashboard also loads metrics via the metrics-collector relationship (api exposes /metrics, metrics-collector scrapes it asynchronously). Log-ingestion appears only as an async side-channel for structured log delivery, not as a required step for loading the dashboard.

### Prevention

When tracing a user journey, use only synchronous critical dependency rows to build the "hard path" of the journey. Async dependencies are observability and operational side-channels, not user-visible steps. Build the sync path first, then annotate the async side-channels separately as "supporting infrastructure — failure degrades observability but does not break the journey."
