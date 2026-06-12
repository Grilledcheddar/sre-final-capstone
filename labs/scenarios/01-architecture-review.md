# Scenario 01 — Architecture Review

**Scenario ID:** SYN-SCEN-001  
**Estimated Time:** 60–90 minutes  
**Difficulty:** Foundational  
**Role Context:** You are an SRE joining the OpsBridge platform team for the first time.

---

## Background

OpsBridge is an internal observability and log-routing platform used by 14 engineering teams. It collects metrics, logs, and traces from all production services, processes them through a multi-stage pipeline, and delivers them to downstream consumers including dashboards, alerting, and long-term storage. The platform serves approximately 4,200 requests per minute at peak and is depended upon by both the on-call rotation and the executive dashboard.

You have been handed the `REFERENCE_ARCHITECTURE.md` and a system overview document. No onboarding session has been scheduled. Your task is to make sense of the architecture on your own, document it, and identify where the platform is most fragile.

---

## Current State

- **Platform version:** OpsBridge v3.4.1  
- **Deployment target:** Kubernetes cluster `prod-us-east-1` (3 node pools, 18 nodes)  
- **Environments:** production, staging, dev  
- **Last architecture review date:** 2025-08-14  
- **Known issues:** SYN-SVC-004 (log-ingestion) is under-resourced; SYN-SVC-007 (alertmanager-router) has no replica redundancy  

---

## Synthetic Evidence Provided

You have access to the following artifacts in this capstone:

| Artifact | File | What It Contains |
|---|---|---|
| Reference Architecture | `data/REFERENCE_ARCHITECTURE.md` | Full service descriptions, port map, dependency notes |
| Service Inventory | `data/service-inventory.csv` | All 9 services with owner, tier, SLO |
| Kubernetes Objects | `data/k8s-objects.yaml` | Deployments, Services, ConfigMaps for all workloads |
| Alerts Config | `data/alerts.json` | Current alerting rules by service |
| Incidents History | `data/incidents.csv` | All incidents from 2025-11-01 to 2026-05-31 |

---

## Learner Task

1. Read all provided evidence artifacts.
2. Produce a complete **Service Inventory** using `labs/templates/SERVICE_INVENTORY_TEMPLATE.md`.
3. Produce a complete **Dependency Map** using `labs/templates/DEPENDENCY_MAP_TEMPLATE.md`. Include both the table and the text-based graph.
4. Produce a completed **Architecture Review** using `labs/templates/ARCHITECTURE_REVIEW_TEMPLATE.md`. All sections must be filled.
5. Identify the **top 3 failure domains** — groups of services whose simultaneous failure would cause the most widespread customer impact.

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Service Inventory | `evidence/01-service-inventory.md` | `SERVICE_INVENTORY_TEMPLATE.md` |
| Dependency Map | `evidence/01-dependency-map.md` | `DEPENDENCY_MAP_TEMPLATE.md` |
| Architecture Review | `evidence/01-architecture-review.md` | `ARCHITECTURE_REVIEW_TEMPLATE.md` |

All three files must be complete. No section may be left blank.

---

## Decision Required

**Which single service has the highest blast radius if it fails completely?**

State your answer in the Architecture Review under the Failure Domains section. Your answer must include:
- The service name and ID
- All downstream services that would be affected
- The estimated user-facing impact (percentage of journeys broken)
- Whether current redundancy is sufficient to absorb the failure

---

## Hints

1. Start with the service inventory before drawing dependencies — you cannot map what you have not listed.
2. "Blast radius" is not just about how many services depend on something. It is about which *user journeys* break. A service no user journey touches has near-zero blast radius.
3. Synchronous dependencies are more dangerous than asynchronous ones. If Service A calls Service B synchronously, Service B's failure immediately fails A. If the call is async via a queue, A may degrade gracefully.
4. Single-replica services with no redundancy are a special class of risk — they are not just failure-prone, they also have no failover path.
5. Trust boundaries matter. Services that cross a trust boundary (e.g., from internal cluster traffic to a third-party API) have an external dependency risk that is not visible in the internal dependency graph alone.

---

## Expected Reasoning Path

1. **Inventory first:** Read `service-inventory.csv` and `REFERENCE_ARCHITECTURE.md`. List all 9 services. Note tier and owner for each.
2. **Map synchronous dependencies:** From the architecture doc and `k8s-objects.yaml`, trace which services call which. Tag each edge as synchronous or asynchronous.
3. **Identify user journeys:** OpsBridge has 4 critical user journeys. Map which services each journey touches.
4. **Rank failure domains:** Score each service by (number of journeys it breaks) × (absence of redundancy). The product of high journey impact and no redundancy = highest blast radius.
5. **Check for hidden dependencies:** ConfigMaps and environment variables in `k8s-objects.yaml` sometimes reveal dependencies not documented in the architecture doc. Cross-check them.
6. **Make the call:** Select the service with the highest blast-radius score. Justify with evidence from at least two artifacts.

---

## Solution Reference

**Expected answer:** `SYN-SVC-002` (metric-aggregator) has the highest blast radius.

**Reasoning:**
- 3 of 4 critical user journeys depend on metric-aggregator in their synchronous path.
- metric-aggregator has 2 replicas but no pod disruption budget and no circuit breaker to its downstream consumers.
- If metric-aggregator fails, the executive dashboard (Journey 1), the on-call alert pipeline (Journey 2), and the SLO burn-rate calculation (Journey 4) all fail simultaneously.
- log-ingestion (SYN-SVC-004) is a close second, but its failure only directly breaks Journey 3 (log search) and degrades Journey 2 (alerts may lag, not fail).
- alertmanager-router (SYN-SVC-007) with its single replica is the highest-severity *availability* risk, but its failure only breaks Journey 2.

**Top 3 failure domains:**
1. metric-aggregator (SYN-SVC-002) — breaks 3 journeys
2. api-gateway (SYN-SVC-001) — entry point; failure breaks all inbound traffic
3. alertmanager-router (SYN-SVC-007) — single replica; no redundancy for on-call pipeline

---

## Common Mistakes

- **Listing services without mapping journeys.** A service list alone cannot answer the blast-radius question. You must connect services to what users actually do.
- **Treating all dependencies as equal.** Synchronous HTTP calls fail immediately; async queue consumers degrade. The distinction changes the blast-radius calculation.
- **Ignoring the architecture doc's "Known Limitations" section.** It contains explicit notes about missing redundancy that should directly inform the failure domain analysis.
- **Selecting api-gateway as the highest blast radius without qualification.** While technically correct that api-gateway affects all traffic, the question asks about a *service failure* — and api-gateway has 3 replicas and an ingress-level circuit breaker. metric-aggregator has weaker protections at a deep dependency layer.
- **Leaving the dependency graph text-only with no table.** The template requires both. Reviewers will check for the table.

---

## Portfolio Artifact Produced

Completing this scenario produces three evidence files that demonstrate:
- Ability to independently read and synthesize multi-source architecture documentation
- Structured service enumeration and dependency mapping
- Risk-prioritization reasoning (blast radius, redundancy, trust boundaries)
- Communication of technical risk in a format a team lead can review

These artifacts map directly to the SRE competency: **"Understands the systems they are responsible for."**
