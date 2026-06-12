# Service Inventory Template

**Synthetic Data Notice:** All service names, IDs, owners, and metrics in this template and any example rows are fabricated for training purposes only. They do not represent real infrastructure, real people, or real organizations.

---

## Purpose

Document every service running in the platform so that dependency mapping, SLO review, incident response, and architecture reviews have a reliable, up-to-date source of truth for what exists.

## When to Use This Template

- During initial onboarding to a new platform
- During architecture reviews (Scenario 01)
- When preparing a dependency map
- At the start of any incident review where scope of impact must be assessed
- During SLO review cycles to confirm which services are tracked

## Required Inputs

- Platform architecture documentation or reference architecture
- Kubernetes namespace and deployment listings
- SLO configuration files or SLO tracking spreadsheet
- Service owner information (team roster, on-call schedule)
- Health status (from monitoring dashboard or recent incident history)

## Required Outputs

- Completed service inventory table with all columns filled for every service
- No service in the cluster or architecture doc left undocumented

## Evidence Required

- `REFERENCE_ARCHITECTURE.md` or equivalent
- `kubectl get deployments --all-namespaces` output or equivalent
- Service-level SLO definitions
- On-call ownership roster

## Assumptions

- A "service" is any independently deployable unit with its own SLO or reliability expectation.
- Health status reflects the current state at the time of review, not historical average.
- If SLO target is unknown, mark as `undefined` — do not leave blank.

## Risks

- Incomplete inventory leads to missed dependencies during incident response.
- Stale ownership information causes delayed escalations during incidents.
- Missing tier classification leads to miscalibrated alerting priority.

## Decision

This template itself does not require a decision. The completed inventory feeds downstream decisions in dependency mapping and blast-radius analysis.

## Owner

Assigned SRE (the learner completing the capstone). In production, the platform SRE team owns this document.

## Review Cadence

Monthly, or whenever a new service is added or removed.

---

## Service Inventory Table

| service_id | service_name | owner | tier | criticality | user_journey | slo_target | health_status | notes |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
| | | | | | | | | |

**Column Definitions:**

| Column | Description | Valid Values |
|---|---|---|
| service_id | Unique identifier for the service | Format: SYN-SVC-NNN |
| service_name | Human-readable name | lowercase-hyphenated |
| owner | Team or person responsible | team name or username |
| tier | Service tier by criticality | 1 (critical), 2 (important), 3 (supporting) |
| criticality | Business criticality description | critical / high / medium / low |
| user_journey | Which critical user journey(s) this service is part of | Journey 1, Journey 2, etc. or "none" |
| slo_target | Availability or latency SLO target | Percentage (e.g., 99.5%) or latency (e.g., p95 < 500ms) |
| health_status | Current health at time of review | healthy / degraded / down / unknown |
| notes | Any known issues, limitations, or context | Free text |

---

## Final Review Checklist

Before submitting this inventory:

- [ ] Every service in the architecture documentation has a row
- [ ] Every Kubernetes Deployment has a corresponding service row
- [ ] No row has a blank `owner` field — escalate to team lead if owner is unknown
- [ ] No row has a blank `slo_target` — mark `undefined` if not yet defined
- [ ] `health_status` reflects the current state, not historical
- [ ] All tier assignments are consistent with the SLO and alerting priority assigned to each service
- [ ] At least one user journey is documented per tier-1 and tier-2 service

---

## Example Row (Synthetic Data)

| service_id | service_name | owner | tier | criticality | user_journey | slo_target | health_status | notes |
|---|---|---|---|---|---|---|---|---|
| SYN-SVC-001 | api-gateway | platform-team | 1 | critical | Journey 1, Journey 2, Journey 3, Journey 4 | 99.9% availability | healthy | Entry point for all inbound traffic; 3 replicas with ingress-level circuit breaker |
