# Module 03 Lab — Service and Dependency Mapping

## Goal

Build a complete, evidence-backed service inventory and dependency map for the OpsBridge platform using the authoritative source data in `labs/sample-data/`. Identify shared failure domains, trace user journeys through the dependency graph, and produce filled templates ready for portfolio review.

---

## Prerequisites

- Module 02 completed and all evidence saved.
- `labs/sample-data/services.csv` readable in your text editor or terminal.
- `labs/sample-data/dependencies.csv` readable in your text editor or terminal.
- `labs/templates/SERVICE_INVENTORY_TEMPLATE.md` present and unmodified.
- `labs/templates/DEPENDENCY_MAP_TEMPLATE.md` present and unmodified.
- Python 3.8 or later installed and `tools/capstoneops.py` accessible.

---

## Synthetic Data Notice

All service names, identifiers, owners, and dependency relationships in this lab are fabricated for learning purposes only. SYN-SVC-001 through SYN-SVC-008 are fictional service identifiers that exist only within this capstone scenario. The users `platform_lead`, `sre_oncall`, `user_alpha`, and `user_beta` are synthetic personas. No real infrastructure, real credentials, or real organizations are represented here.

---

## Step-by-Step Lab

### Step 1 — Open and read services.csv in full

Open `labs/sample-data/services.csv` in read-only mode. Do not edit it.

Read every row carefully. The file has one header row and eight data rows (SYN-SVC-001 through SYN-SVC-008).

For each row, note:

- The `service_id` (SYN-SVC-001 through SYN-SVC-008)
- The `service_name`
- The `owner` (either `platform_lead` or `sre_oncall`)
- The `tier` (tier-1, tier-2, or tier-3)
- The `criticality` (critical, high, medium, or low)
- The `user_journey` field (which journey or journeys the service participates in)
- The `slo_target` and `status`

Answer the following questions in your notes before moving to Step 2:

1. How many services are tier-1?
2. How many services are owned by `platform_lead`? How many by `sre_oncall`?
3. Which service is in a `degraded` health status?
4. Which service has the highest SLO target (99.9%)?

Record your answers in a scratch notes section of your evidence document. You will need these answers to fill the SERVICE_INVENTORY_TEMPLATE.

### Step 2 — Open and read dependencies.csv in full

Open `labs/sample-data/dependencies.csv` in read-only mode.

Read every row. The file has one header row and twelve data rows.

For each row, note:

- `source_service` and `target_service` (which service depends on which)
- `dependency_type` (synchronous or async)
- `criticality` (critical, high, medium, or low)

Tally the following:

1. How many synchronous dependencies are there? How many async?
2. List every service that `opsbridge-api` (SYN-SVC-002) depends on.
3. List every service that depends on `opsbridge-api`.
4. List every service that depends on `opsbridge-db` (SYN-SVC-003).

Write these tallies in your scratch notes. The blast radius of `opsbridge-db` is the set of services you identified in point 4 — you will use this in Step 3.

### Step 3 — Trace the three user journeys

Using the data from Steps 1 and 2, trace the service path for each of the following user journeys. For each journey, write the chain of services in order, from the user entry point to the final dependency.

**Journey 1: user-login**

The user (`user_alpha` or `user_beta`) authenticates through the OpsBridge UI.

Trace: opsbridge-frontend → opsbridge-api → opsbridge-db

For each hop in the chain, note:
- Dependency type (synchronous or async)
- Criticality
- What happens to the journey if that hop fails

**Journey 2: dashboard-load**

The user loads the OpsBridge dashboard after logging in, which requires both database state and current metrics.

Trace the full path including both branches:
- Branch A (persistent state): opsbridge-frontend → opsbridge-api → opsbridge-db
- Branch B (metrics display): opsbridge-api → metrics-collector → (metrics-collector scrapes api, async dependency back from metrics-collector to log-ingestion)

Note which branch is synchronous and which is async.

**Journey 3: alert-to-ticket**

An automated alert fires and must be converted to a support ticket.

Trace both paths:
- Path A: alert-manager → metrics-collector (alert evaluation — synchronous)
- Path B: alert-manager → ticket-service → opsbridge-db (ticket creation — synchronous chain)
- Path C: metrics-collector → log-ingestion → (and metrics-collector also async ships logs to log-ingestion)

Identify: if `log-ingestion` (SYN-SVC-004) fails, which legs of the alert-to-ticket journey are degraded versus completely broken?

Record your journey traces in your scratch notes.

### Step 4 — Identify shared failure domains

A shared failure domain is a service that, if it fails, affects multiple other services simultaneously. Services with many dependents have the highest blast radius.

Using your dependency data, answer:

1. Which service is depended on by opsbridge-api, reporting-pipeline, and ticket-service? Name that service and count its dependent services. This service is the highest blast-radius single point of failure in the OpsBridge platform.

2. Which service is depended on by opsbridge-frontend and metrics-collector? Name that service and count its dependents.

3. Which service is depended on by reporting-pipeline, metrics-collector, and opsbridge-api (via async log shipping)? Name that service.

Construct a simple blast radius table in your scratch notes:

| Service | Direct Dependents | Type of Dependency | Blast Radius Impact |
|---|---|---|---|

Fill in one row for each of the three shared failure domain services you identified.

### Step 5 — Fill out SERVICE_INVENTORY_TEMPLATE.md

Copy the template to your evidence directory:

```
cp labs/templates/SERVICE_INVENTORY_TEMPLATE.md labs/evidence/03-service-dependency-mapping/service-inventory.md
```

Open `labs/evidence/03-service-dependency-mapping/service-inventory.md` and fill in the service inventory table.

Add one row for each of the eight services (SYN-SVC-001 through SYN-SVC-008). Every column must be filled. Do not leave any cell blank. If a value is unknown, write `unknown — finding logged` and add a corresponding finding note at the bottom of the document.

At the bottom of the document, add a section titled `## Findings` and write one entry for each gap or anomaly you found. At minimum, document:

- Which service is currently `degraded` and what tier it is
- Whether any services lack an SLO target
- Whether any services have no owner assigned

### Step 6 — Fill out DEPENDENCY_MAP_TEMPLATE.md

Copy the template to your evidence directory:

```
cp labs/templates/DEPENDENCY_MAP_TEMPLATE.md labs/evidence/03-service-dependency-mapping/dependency-map.md
```

Open `labs/evidence/03-service-dependency-mapping/dependency-map.md` and fill it in.

For each service, document:
- Its upstream dependencies (what it depends on)
- Its downstream dependents (what depends on it)
- The dependency type for each relationship

Then add a `## Shared Failure Domains` section and document the three shared failure domain services you identified in Step 4.

### Step 7 — Write a blast-radius analysis for three failure scenarios

Create the file `labs/evidence/03-service-dependency-mapping/blast-radius-analysis.md`.

Write one analysis section for each of the following three failure scenarios:

**Scenario A: SYN-SVC-003 (opsbridge-db) fails**

List every service that is degraded or failed as a result. Classify each affected service as: directly failed (synchronous critical dependency), degraded (async dependency), or unaffected.

**Scenario B: SYN-SVC-004 (log-ingestion) fails**

Same structure. Note that log-ingestion is depended on by three services, but the dependency types vary. A service with an async dependency on log-ingestion may degrade but not fail completely.

**Scenario C: SYN-SVC-002 (opsbridge-api) fails**

Trace the full blast radius. Note that opsbridge-api is both a dependency of opsbridge-frontend and a scrape target for metrics-collector. Identify which user journeys are completely broken versus which are only partially impacted.

### Step 8 — Run the validation tool

From the repository root, run:

```
python tools/capstoneops.py dependencies
```

The tool parses `labs/sample-data/dependencies.csv` and reports the shared failure domains it finds. Compare the tool's output to your manually computed blast radius table from Step 4.

If the tool reports failure domains that differ from your manual analysis, revisit Steps 2 and 4. The tool is authoritative for the shared-failure-domain count.

Record the exact tool output in your evidence document under a heading `## Validation Tool Output`.

---

## Evidence to Save

Create the directory `labs/evidence/03-service-dependency-mapping/` before saving files.

| File | Location | Required |
|---|---|---|
| `service-inventory.md` | `labs/evidence/03-service-dependency-mapping/` | Yes |
| `dependency-map.md` | `labs/evidence/03-service-dependency-mapping/` | Yes |
| `blast-radius-analysis.md` | `labs/evidence/03-service-dependency-mapping/` | Yes |
| `validation-output.md` (or inline in dependency-map.md) | `labs/evidence/03-service-dependency-mapping/` | Yes |

---

## Validation

After completing all steps, run the validator for this module:

```
python tools/capstoneops.py dependencies
```

The output should list:
- Three shared failure domains identified
- The highest blast-radius service named correctly
- Dependency counts matching what is in `dependencies.csv`

A passing validator run confirms your source data was read correctly. It does not evaluate the quality of your written analysis — that is assessed by a reviewer reading your evidence documents.

---

## Cleanup

Do not modify or delete any files in `labs/sample-data/`. If the validator reports a sample-data integrity failure after this lab, run `git checkout labs/sample-data/` to restore the files.

Your evidence files in `labs/evidence/03-service-dependency-mapping/` are permanent. Do not delete them after this lab. Later modules (especially Module 09 — Incident Response Drill) will reference the dependency map you produced here.

---

## Production Translation

In a real SRE environment, the work you did in this lab maps to:

**Step 1 (reading services.csv):** Pulling the service catalog from a configuration management database (CMDB), a service registry (Consul, Kubernetes service discovery), or a maintained wiki. Most real platforms do not have a single clean CSV — the SRE must synthesize information from multiple sources and resolve conflicts between them.

**Step 2 (reading dependencies.csv):** Reading network maps, reviewing API gateway routing configs, and interviewing service owners. Real dependency data is often implicit — inferred from traffic patterns, not from a maintained file. The habit of making dependencies explicit is the point of this exercise.

**Steps 3–4 (journey tracing, blast radius):** Running a pre-incident blast radius analysis. SRE teams at mature organizations maintain service dependency graphs in tools like Backstage or rely on distributed tracing data (Jaeger, Zipkin, Honeycomb) to generate these maps automatically. The manual analysis you did here builds the mental model that makes automated tools interpretable.

**Step 5–6 (filling templates):** Updating a service catalog entry or a runbook's "dependencies" section after a review. At many organizations, this is a pull request to an internal wiki or a CMDB update that goes through a change approval workflow.

**Step 7 (blast radius analysis):** Writing the "blast radius" section of a change request or an incident communication. Before a high-risk change, the engineer on-call must be able to say: "If this goes wrong, here is every service that will be affected and how." The blast radius analysis you wrote here is that document.
