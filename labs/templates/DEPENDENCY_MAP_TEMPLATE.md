# Dependency Map Template

**Synthetic Data Notice:** All service names, dependency relationships, and example data in this template are fabricated for training purposes only. They do not represent real infrastructure, real systems, or real organizations.

---

## Purpose

Document all dependencies between platform services so that blast-radius analysis, failure domain identification, and incident impact assessment can be performed accurately. A dependency map must show both the direction of calls and the type of dependency (synchronous vs. asynchronous).

## When to Use This Template

- After completing the service inventory (Scenario 01)
- When preparing a blast-radius analysis
- When onboarding a new engineer to the platform
- When evaluating the impact of a proposed architectural change
- At the start of a major incident to identify what else may be affected

## Required Inputs

- Completed Service Inventory (SERVICE_INVENTORY_TEMPLATE.md)
- Architecture documentation or reference architecture
- Kubernetes Service and ConfigMap definitions
- Network policy definitions (if available)
- Any API contract documentation or service mesh configuration

## Required Outputs

- Completed dependency table (all services, all dependencies, typed)
- Completed text-based dependency graph
- List of external dependencies (third-party APIs, managed services)
- Trust boundary annotations

## Evidence Required

- Architecture documentation
- `kubectl get services`, `kubectl get configmaps` output or equivalent
- Service mesh or ingress configuration (if applicable)

## Assumptions

- A dependency exists when Service A will fail or degrade if Service B is unavailable.
- Dependencies are directional: "A depends on B" means A calls B, not the reverse.
- External managed services (databases, queues) count as dependencies.
- Asynchronous dependencies (queue consumers) degrade gracefully; synchronous dependencies fail immediately.

## Risks

- Missing a dependency means your blast-radius and failure-domain analysis is incomplete.
- Misclassifying async as sync (or vice versa) leads to incorrect severity assessments during incidents.
- Not documenting external dependencies creates blind spots for third-party outage impact.

## Decision

Use the completed dependency map to answer: which services have the most inbound dependencies (are most "depended upon")? These are your highest blast-radius services.

## Owner

Assigned SRE. In production, the platform SRE team owns this document with quarterly reviews.

## Review Cadence

Quarterly, or whenever a service is added, removed, or significantly refactored.

---

## Section 1: Dependency Table

List every dependency between services. Each row represents one directional relationship.

| from_service_id | from_service_name | to_service_id | to_service_name | dependency_type | protocol | notes |
|---|---|---|---|---|---|---|
| | | | | | | |

**Column Definitions:**

| Column | Description | Valid Values |
|---|---|---|
| from_service_id | The service that initiates the call | SYN-SVC-NNN |
| from_service_name | Human-readable name of calling service | lowercase-hyphenated |
| to_service_id | The service being called | SYN-SVC-NNN or EXTERNAL |
| to_service_name | Human-readable name of callee | lowercase-hyphenated or external name |
| dependency_type | How the dependency is consumed | sync / async / data-store / config |
| protocol | Communication protocol | HTTP / gRPC / AMQP / TCP / SQL / etc. |
| notes | Circuit breaker? Retry policy? SLA? | Free text |

**Dependency Type Definitions:**

- `sync` — Caller blocks and waits for response. Callee failure immediately fails the caller.
- `async` — Caller publishes to a queue or topic. Callee failure causes lag or data loss, not immediate caller failure.
- `data-store` — Dependency is a database or object store. Failure causes data unavailability.
- `config` — Dependency is a config file or service; failure at startup prevents the service from starting.

---

## Section 2: Text-Based Dependency Graph

Render the dependency relationships as an indented text graph. Use arrows to show direction of dependency. Group by tier.

**Format:**

```
[Tier 1 — Critical Path]
  service-a (SYN-SVC-NNN)
    --> service-b (SYN-SVC-NNN)  [sync, HTTP]
    --> service-c (SYN-SVC-NNN)  [async, AMQP]

[Tier 2 — Supporting Services]
  service-d (SYN-SVC-NNN)
    --> service-e (SYN-SVC-NNN)  [data-store, SQL]

[External Dependencies]
  service-a (SYN-SVC-NNN)
    --> external-auth-provider      [sync, HTTPS]
```

**Your Dependency Graph:**

```
[Tier 1 — Critical Path]
  (fill in)

[Tier 2 — Supporting Services]
  (fill in)

[External Dependencies]
  (fill in)
```

---

## Section 3: Trust Boundaries

List any points where traffic crosses a trust boundary (internal cluster to external, or between security zones).

| from_zone | to_zone | services_involved | boundary_type | controls_in_place |
|---|---|---|---|---|
| | | | | |

**Boundary Types:** internal-to-external / zone-to-zone / cluster-to-managed-service / public-to-internal

---

## Final Review Checklist

Before submitting this map:

- [ ] Every service in the Service Inventory has at least one row in the dependency table (even if it is only a data-store dependency)
- [ ] All external dependencies are documented (managed databases, queues, third-party APIs)
- [ ] Every dependency is typed as sync, async, data-store, or config
- [ ] The text graph is readable and consistent with the table
- [ ] Trust boundaries are identified for any cross-zone dependency
- [ ] Services with zero inbound dependencies are verified — they may be genuine leaf nodes or may indicate a missing dependency

---

## Example Rows (Synthetic Data)

**Dependency Table Example:**

| from_service_id | from_service_name | to_service_id | to_service_name | dependency_type | protocol | notes |
|---|---|---|---|---|---|---|
| SYN-SVC-001 | api-gateway | SYN-SVC-002 | metric-aggregator | sync | HTTP | 3s timeout, no circuit breaker configured |
| SYN-SVC-004 | log-ingestion | EXTERNAL | ops-log-archive-prod (S3) | data-store | HTTPS | Writes log batches every 60 seconds |

**Text Graph Example:**

```
[Tier 1 — Critical Path]
  api-gateway (SYN-SVC-001)
    --> metric-aggregator (SYN-SVC-002)  [sync, HTTP]
    --> alertmanager-router (SYN-SVC-007) [async, AMQP]

[External Dependencies]
  log-ingestion (SYN-SVC-004)
    --> ops-log-archive-prod (S3 bucket)  [data-store, HTTPS]
```
