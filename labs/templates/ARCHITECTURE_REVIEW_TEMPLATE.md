# Architecture Review Template

**Synthetic Data Notice:** All service names, configurations, risks, and example data in this template are fabricated for training purposes only. They do not represent real infrastructure, real systems, or real organizations.

---

## Purpose

Provide a structured, reproducible format for reviewing a platform's architecture. An architecture review documents the current state of the system, identifies risks and gaps, and produces actionable recommendations.

## When to Use This Template

- During initial platform onboarding
- After major architectural changes
- As part of a pre-production readiness review
- When evaluating blast radius and failure domains
- On a scheduled cadence (quarterly or semi-annually)

## Required Inputs

- Completed Service Inventory
- Completed Dependency Map
- Architecture documentation or reference architecture
- Kubernetes cluster configuration
- Network topology or VPC/subnet design documentation
- Incident history (last 6 months)

## Required Outputs

- All sections completed with current-state documentation
- Failure domain ranking with justification
- Gap list with severity ratings
- Prioritized recommendation list

## Evidence Required

- `REFERENCE_ARCHITECTURE.md` or equivalent
- Service Inventory (SERVICE_INVENTORY_TEMPLATE.md)
- Dependency Map (DEPENDENCY_MAP_TEMPLATE.md)
- `k8s-objects.yaml` or equivalent cluster state

## Assumptions

- Architecture described reflects the current deployed state, not a proposed future state.
- "Failure domain" means a group of services whose simultaneous failure would cause meaningful user-facing impact.
- All risks are assessed against the current state — not mitigated by planned future work unless that work is already in progress with a target date.

## Risks

- An incomplete architecture review misses failure domains and gives false confidence.
- Architecture reviews that document without recommending action do not improve reliability.

## Decision Required

**Which single service has the highest blast radius if it fails completely?** Answer in Section 5.

## Owner

Assigned SRE (learner). In production, the platform SRE lead and a senior engineer should co-author this review.

## Review Cadence

Quarterly, or triggered by any major architectural change.

---

## Section 1: System Overview

**Platform name:**  
**Version / release:**  
**Review date:**  
**Reviewer(s):**  
**Environments in scope:**  
**Kubernetes cluster(s):**  
**Total services:**  
**Summary (2–3 sentences describing what this platform does and who depends on it):**

---

## Section 2: Component Inventory

Reference the completed Service Inventory. Summarize key observations here.

**Total services documented:**  
**Tier 1 services (critical):**  
**Tier 2 services (important):**  
**Tier 3 services (supporting):**  
**Services with undefined SLO:**  
**Services with unknown owner:**  

**Notable observations from the inventory (list up to 5):**

1.  
2.  
3.  
4.  
5.  

---

## Section 3: Network and Trust Boundaries

Summarize the network topology and trust model.

**Internal network segment(s):**  
**External-facing endpoints:**  
**Trust boundaries crossed:**  
**Network policies in place (yes/no, and brief description):**  
**Load balancer / ingress configuration:**  

**Trust boundary risks identified:**

| Boundary | Services Involved | Risk Description | Severity |
|---|---|---|---|
| | | | |

---

## Section 4: Critical User Journeys

Document each critical user journey and the services it touches.

| Journey ID | Journey Name | Services in Path | Synchronous Hops | Async Hops | SLO Target |
|---|---|---|---|---|---|
| | | | | | |

**Assessment:** Which journey is most at risk from a single-service failure? Why?

---

## Section 5: Failure Domains

Rank the top 3 failure domains. A failure domain is a service or group of services whose failure would cause significant user-facing impact.

**Blast Radius Decision:**

**Highest blast radius service:**  
**Reason:** (cite specific journeys affected, redundancy status, and evidence source)  

**Top 3 Failure Domains:**

| Rank | Service / Domain | Journeys Broken | Redundancy | Blast Radius Assessment |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

---

## Section 6: Identified Risks

List all architectural risks identified during this review.

| Risk ID | Description | Category | Severity | Services Affected | Current Mitigation |
|---|---|---|---|---|---|
| | | | | | |

**Risk Categories:** redundancy / single-point-of-failure / missing-probe / missing-circuit-breaker / trust-boundary / capacity / observability / data-loss

**Severity:** critical / high / medium / low

---

## Section 7: Gaps

List items that are missing or undocumented that prevent a complete assessment.

| Gap | Impact | Recommended Action |
|---|---|---|
| | | |

---

## Section 8: Recommendations

List all recommendations from this review, prioritized.

| Priority | Recommendation | Addresses Risk | Effort | Owner |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

**Effort:** low (hours) / medium (days) / high (weeks or more)

---

## Final Review Checklist

Before submitting this architecture review:

- [ ] All 8 sections are filled — no section is blank or marked "TBD"
- [ ] The service inventory and dependency map are referenced (not duplicated) in Sections 2 and 3
- [ ] At least 3 failure domains are ranked and justified in Section 5
- [ ] The highest blast radius service is named explicitly with supporting reasoning
- [ ] All identified risks have a severity rating
- [ ] All recommendations have a named owner and effort estimate
- [ ] The review is dated and signed by the reviewer(s)

---

## Example Row (Synthetic Data)

**Failure Domain Entry (Section 5):**

| Rank | Service / Domain | Journeys Broken | Redundancy | Blast Radius Assessment |
|---|---|---|---|---|
| 1 | metric-aggregator (SYN-SVC-002) | Journey 1, Journey 2, Journey 4 | 2 replicas, no PDB, no circuit breaker | Highest blast radius — 3 of 4 critical journeys depend on it synchronously; pod disruption would fail all three simultaneously |
