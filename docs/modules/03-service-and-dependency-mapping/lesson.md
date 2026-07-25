# Module 03 — Service and Dependency Mapping

## Learning Objectives

By the end of this module you will be able to:

1. Build a structured service inventory from raw service data, assigning name, role, tier, owner, and criticality to each service.
2. Construct a dependency map from raw dependency data, showing upstream and downstream relationships for each service.
3. Define and apply blast radius analysis to identify how far a failure propagates.
4. Classify services by service tier and explain the operational implications of each tier.
5. Identify ownership gaps — services with no clear owner — and explain why they are a reliability risk.
6. Read and interpret CSV-formatted service and dependency data.
7. Produce a service inventory and dependency map template that is suitable for operational use.

---

## Plain-English Explanation

A service inventory is a structured catalog of every service in a system. A dependency map shows how those services depend on each other. Together, they are the operational map of your infrastructure.

Without a service inventory, an on-call engineer answering an alert does not know:
- What the affected service is supposed to do.
- Who owns it and can be escalated to.
- What other services will be affected if it is down.

Without a dependency map, an SRE assessing a change does not know:
- Whether the change will break services downstream of the modified component.
- How far a failure in the modified service will propagate.
- Whether there is a circular dependency that could cause cascading failures.

Both documents are living artifacts. They must be updated when services are added, removed, or modified. A stale service inventory is not just useless — it is dangerous, because it gives engineers false confidence in a map that no longer reflects reality.

---

## Why This Matters for SRE Work

Service inventory and dependency mapping are foundational to:

**Incident response:** When `SYN-SVC-001` is down, the on-call SRE needs to know in seconds what other services are affected. The dependency map provides that answer.

**Change management:** Before deploying a change to `SYN-SVC-003`, the release engineer needs to know what depends on it. The dependency map provides the downstream impact list.

**Capacity planning:** If `SYN-SVC-008` traffic grows 3x, the capacity planner needs to know whether `ops-db` can absorb the additional read load. The dependency map identifies the shared dependency.

**SLO design:** The SLO for the OpsBridge platform must account for all Tier 1 services in the critical path. The service inventory and tier classification determine which services are in scope.

**Runbook authoring:** Every runbook for a service should list its upstream and downstream dependencies. The dependency map is the source of that information.

---

## Capstone Context

The OpsBridge service data is stored in two files:

- `labs/sample-data/services.csv` — One row per service, with fields for ID, name, description, tier, owner, and health check endpoint.
- `labs/sample-data/dependencies.csv` — One row per dependency relationship, with fields for source service, target service, dependency type, and whether the dependency is required or optional.

**Service tier definitions:**

| Tier | Definition | Example in OpsBridge |
|---|---|---|
| Tier 1 | Failure causes immediate, widespread user-facing impact. SLO scope is mandatory. | SYN-SVC-001 (auth), SYN-SVC-003 (ops-gateway), SYN-SVC-004 (alert-router) |
| Tier 2 | Failure degrades experience or delays async operations. SLO scope is recommended. | SYN-SVC-002 (user-service), SYN-SVC-005 (ticket-service), SYN-SVC-006 (queue-worker) |
| Tier 3 | Failure affects observability or reporting. SLO scope is optional. | SYN-SVC-007 (metrics-collector), SYN-SVC-008 (report-service) |

**Dependency type definitions:**

| Type | Definition |
|---|---|
| synchronous | The source service makes a blocking call to the target service during request processing. |
| asynchronous | The source service publishes to a queue; the target service consumes independently. |
| data | The source service reads from or writes to a data store operated by the target. |
| external | The source service calls an external system outside the OpsBridge boundary. |

**Blast radius concept:**

Blast radius is the set of services that are degraded or failed when a specific service fails. It is computed by traversing the dependency graph upstream: find all services that depend (directly or indirectly) on the failed service.

For example: If `ops-db` fails, blast radius includes all services that have a `data` dependency on `ops-db` — which in OpsBridge is a large fraction of the application tier.

---

## Mental Model

Think of the dependency map as a road map of a city, where each service is a neighborhood and each dependency is a road connecting two neighborhoods.

If a major highway closes (a Tier 1 service fails), all traffic that was using that highway is blocked. The blast radius is every neighborhood that has no alternative route to its destination.

Service tiers are like road classifications. A Tier 1 service is a freeway: many routes depend on it and there is no easy detour. A Tier 2 service is a major arterial road: important, but there are alternative routes for some traffic. A Tier 3 service is a local street: traffic on it serves a specific purpose, and its closure affects only nearby neighborhoods.

Ownership is the equivalent of knowing which department is responsible for each road. If a road is broken and no one knows who owns it, the repair is delayed. If a service has no owner, incident response for that service is delayed while the team figures out who is responsible.

---

## Beginner Example

**Reading a dependency CSV row:**

```
source,target,dependency_type,required
SYN-SVC-003,ops-db,data,true
```

This row means: `SYN-SVC-003` (ops-gateway) has a `data` dependency on `ops-db`. The dependency is `required`, meaning `SYN-SVC-003` cannot function if `ops-db` is unavailable.

**Reading a services CSV row:**

```
id,name,description,tier,owner,health_endpoint
SYN-SVC-001,auth-service,Handles authentication and token issuance,1,platform_lead,/health/auth
```

This row means: service ID `SYN-SVC-001` is named `auth-service`, is a Tier 1 service, is owned by `platform_lead`, and its health check can be reached at `/health/auth`.

**Computing blast radius for SYN-SVC-001:**

Find all rows in `dependencies.csv` where `target = SYN-SVC-001`:

```
API gateway → SYN-SVC-001 (synchronous, required)
```

Then find all services that depend on the API gateway — which is all external traffic. So the blast radius of a SYN-SVC-001 failure is: all authenticated user sessions fail, all API requests that require authentication fail.

---

## Operational Example

`sre_oncall` is paged at 11:47 p.m. with the alert: "SYN-SVC-006 is not processing jobs. Queue depth is 47,000 and growing."

Using the service inventory and dependency map, `sre_oncall` immediately knows:

1. **What SYN-SVC-006 is:** queue-worker, Tier 2. Async job processing. Owner: `platform_lead`.
2. **What depends on SYN-SVC-006:** SYN-SVC-004 (alert-router) receives notifications from SYN-SVC-006 when new alert rules are activated. If SYN-SVC-006 is not processing, new alert rules will not be activated.
3. **What SYN-SVC-006 depends on:** ops-queue (message broker). If ops-queue is healthy, the problem is in SYN-SVC-006 itself. If ops-queue is failing, SYN-SVC-006 is a victim, not the root cause.
4. **Blast radius:** Tier 2 impact. Existing alert rules continue to fire (SYN-SVC-004 is not directly affected). New alert rules created during the outage will not activate until SYN-SVC-006 recovers. No direct user-facing impact reported yet.
5. **Escalation:** `platform_lead` is the owner. For a Tier 2 issue at 11:47 p.m., the escalation policy for Tier 2 services applies (may not require immediate escalation).

This analysis, which takes a knowledgeable SRE about 30 seconds, would take an SRE without a service inventory and dependency map potentially 10-15 minutes of digging through documentation — during which the queue continues to grow.

---

## Common Mistakes

### Mistake 1: Building the inventory from memory rather than from the source data

The `services.csv` file is the authoritative source for this module. Building the inventory from the lesson or from memory risks introducing errors (wrong tier, wrong owner, missing service). Always read from the source data.

**Prevention:** Complete the lab by reading each CSV row explicitly and transcribing it. Do not rely on the lesson's component table as a substitute for the CSV.

### Mistake 2: Confusing upstream and downstream dependencies

"Upstream" means: a service that your service depends on (it is upstream in the dependency chain; its failure affects you). "Downstream" means: a service that depends on your service (it is downstream; your failure affects it).

In conversations and documentation, these terms are often used ambiguously. Be explicit. When documenting a dependency, state: "SYN-SVC-003 depends on ops-db" (ops-db is upstream of SYN-SVC-003) and "SYN-SVC-006 is downstream of ops-queue" (SYN-SVC-006 depends on ops-queue).

**Prevention:** For each dependency in your map, write it in both directions: "X depends on Y" and "Y is upstream of X." This redundancy catches confusion early.

### Mistake 3: Treating optional dependencies as if they were required

The `dependencies.csv` file has a `required` field. An optional dependency (`required=false`) means the source service can continue to function (possibly in a degraded mode) without the target. A required dependency (`required=true`) means the source service fails if the target is unavailable.

Blast radius calculations must account for this distinction. A failure of an optional dependency degrades services that use it; a failure of a required dependency fails services that require it.

**Prevention:** Create two blast radius categories: "Hard impact" (required dependencies fail → service fails) and "Soft impact" (optional dependencies fail → service degrades).

### Mistake 4: Leaving ownership gaps undocumented

If a service has no owner in `services.csv`, the right response is to document that as a finding in your service inventory, not to skip the row or invent an owner.

**Prevention:** For every row in your inventory, the owner field must be filled. If the source data shows no owner, write "OWNER NOT ASSIGNED — finding logged" and add an entry to your findings section.

### Mistake 5: Not checking for circular dependencies

A circular dependency occurs when Service A depends on Service B, which depends on Service C, which depends on Service A. Circular dependencies can cause cascading failures and make root cause analysis extremely difficult.

**Prevention:** After building the dependency map, do a visual or logical check for cycles. If Service X appears as both an upstream and downstream dependency of the same service, flag it for investigation.

---

## Evidence You Must Produce

For Module 03, produce the following in `labs/evidence/03-service-dependency-mapping/`:

1. `service-inventory.md` — Completed service inventory template with all eight services plus data layer components, owner assignments, tier classifications, and health endpoints.
2. `dependency-map.md` — Completed dependency map showing all dependency relationships from `dependencies.csv`, organized by source service with upstream and downstream notation.
3. `blast-radius-analysis.md` — Blast radius analysis for at least three failure scenarios: SYN-SVC-001 down, ops-db down, and one scenario of your choice.
4. `ownership-and-gap-findings.md` — A findings document listing any ownership gaps, tier disagreements, or other issues found during the inventory and mapping exercise.

---

## Summary

Service inventory and dependency mapping are the operational backbone of SRE practice. Without them, every other SRE activity — incident response, change management, SLO design, capacity planning — is done with partial information.

The OpsBridge scenario gives you a bounded, manageable inventory: eight services, a handful of data components, and a set of dependency relationships that you can map in a single lab session. The habits you build here — reading from authoritative source data, distinguishing required from optional dependencies, documenting ownership gaps, computing blast radius — are the same habits you will apply to much larger and more complex systems in production.

The CSV files in `labs/sample-data/` are your source of truth for this module. Read them carefully before touching any template.
