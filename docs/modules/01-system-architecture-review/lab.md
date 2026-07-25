# Module 01 Lab — System Architecture Review

## Goal

Read the OpsBridge reference architecture, work through the architecture review template, and produce five evidence documents that demonstrate your understanding of the system structure, dependencies, trust boundaries, and failure domains.

---

## Prerequisites

- Module 00 lab completed and evidence saved.
- `labs/evidence/01-architecture-review/` directory created.
- `docs/REFERENCE_ARCHITECTURE.md` accessible and unmodified.
- The architecture review templates in `labs/templates/` are accessible.

---

## Synthetic Data Notice

All architecture components, service identifiers (SYN-SVC-001 through SYN-SVC-008), hostnames (opsbridge.example.test, api.opsbridge.example.test, dashboard.opsbridge.example.test), and user handles are synthetic. They exist only within the capstone scenario and do not represent any real system.

---

## Step-by-Step Lab

### Step 1 — Create your evidence directory

```
mkdir labs/evidence/01-architecture-review
```

### Step 2 — Read the reference architecture

Open `docs/REFERENCE_ARCHITECTURE.md`. Read it from start to finish before filling in any template. Do not skim.

As you read, note on paper or in a scratch document:
- Every component name you encounter.
- Every connection between components.
- Every mention of a trust boundary, authentication mechanism, or encryption requirement.
- Every external dependency (anything outside the opsbridge.example.test domain).

### Step 3 — Complete the component inventory

Copy the component inventory template:

```
cp labs/templates/component-inventory-template.md labs/evidence/01-architecture-review/component-inventory.md
```

Open the file and fill in the table. The table has the following columns:

| ID | Name | Role | Tier | Owner | SPOF? | Notes |

Fill in one row for each of the following:
- SYN-SVC-001 through SYN-SVC-008
- ops-db (primary database)
- ops-cache (cache layer)
- ops-queue (message queue)
- ops-metrics-store (telemetry)
- External paging integration
- External ticketing system

For the SPOF (Single Point of Failure) column, write "Yes," "No," or "Partial" and a brief justification.

For "Tier," use the tier definitions from the reference architecture:
- Tier 1: Failure causes immediate user-facing impact.
- Tier 2: Failure degrades experience but does not prevent core workflows.
- Tier 3: Failure affects operational visibility or reporting, not end-user workflows.

### Step 4 — Trace user journeys

Copy the user journey template:

```
cp labs/templates/user-journey-template.md labs/evidence/01-architecture-review/user-journey-traces.md
```

Open the file and trace the following three journeys, listing each component touched in order:

**Journey 1 — User login**
Starting point: browser at `dashboard.opsbridge.example.test`
Ending state: authenticated session established, dashboard loaded

**Journey 2 — Create alert rule**
Starting point: authenticated user clicks "Create Alert" in dashboard
Ending state: new alert rule active in `SYN-SVC-004`

**Journey 3 — View generated report**
Starting point: `platform_lead` navigates to Reports section of dashboard
Ending state: report rendered in browser, usage event logged to `ops-metrics-store`

For each journey, note:
- Which components are on the critical path (failure stops the journey).
- Which components are on a non-critical path (failure degrades but does not stop the journey).

### Step 5 — Document trust boundaries

Copy the trust boundary template:

```
cp labs/templates/trust-boundary-template.md labs/evidence/01-architecture-review/trust-boundary-analysis.md
```

Open the file. For each of the three trust boundaries, complete the following fields:

1. Boundary name
2. What crosses it (traffic types, protocols)
3. What is protected by it
4. What controls are in place
5. What would happen if the boundary were bypassed or failed
6. What monitoring or alerting is associated with it

The three boundaries to document are:
- External (internet) to API gateway
- API gateway to internal services
- Internal services to data layer

### Step 6 — Build the failure domain map

Create the file `labs/evidence/01-architecture-review/failure-domain-map.md` from scratch (no template — this one you write yourself).

Structure it as follows:

```markdown
# Failure Domain Map — OpsBridge

## Domain 1: Authentication Domain
Components: [list components]
Trigger failure: [what would cause this domain to fail]
Blast radius: [what stops working for users]
Blast radius scope: [which user roles are affected]
Recovery dependency: [what must happen for this domain to recover]

## Domain 2: Core Operations Domain
...

## Domain 3: Async Processing Domain
...

## Domain 4: Observability Domain
...

## Cross-Domain Failures
Describe at least one scenario where a failure in one domain cascades to another.
```

Identify at least four distinct failure domains in the OpsBridge architecture. Use the component inventory you built in Step 3 to inform your domain groupings.

### Step 7 — Complete the full architecture review

Copy the main review template:

```
cp labs/templates/architecture-review-template.md labs/evidence/01-architecture-review/architecture-review.md
```

Open the file and complete all sections. The template includes:
- System overview
- Component inventory reference
- User journey reference
- Trust boundary reference
- Failure domain reference
- Key risks identified
- Outstanding questions
- Reviewer sign-off (your name and date)

Every section must be filled in. Sections that you cannot complete must include an explicit note explaining why and what information would be needed to complete them.

### Step 8 — Validate your work

Run:

```
python tools/validator.py --module 01
```

The validator confirms:
1. The `labs/evidence/01-architecture-review/` directory exists.
2. All five required files are present.
3. No sample data files were modified.

### Step 9 — Self-review

Before closing your evidence files, read through the architecture review you wrote and ask yourself:

1. Could a new SRE who has never seen OpsBridge understand the system from this document alone?
2. Did you note any discrepancies between the reference architecture and any other documents you consulted?
3. Did you record at least three specific risks or concerns identified during the review?
4. Is every component accounted for — including external ones?
5. Are all findings dated and attributed?

If any answer is "no," fix the corresponding section before saving.

---

## Evidence to Save

| File | Location | Required |
|---|---|---|
| `architecture-review.md` | `labs/evidence/01-architecture-review/` | Yes |
| `component-inventory.md` | `labs/evidence/01-architecture-review/` | Yes |
| `trust-boundary-analysis.md` | `labs/evidence/01-architecture-review/` | Yes |
| `user-journey-traces.md` | `labs/evidence/01-architecture-review/` | Yes |
| `failure-domain-map.md` | `labs/evidence/01-architecture-review/` | Yes |

---

## Validation

A passing validator run confirms file presence. A strong evidence review additionally confirms:
- All 13 components in the inventory (8 services + 5 infrastructure components including externals).
- All 3 trust boundaries analyzed.
- All 3 user journeys traced with critical path identified.
- At least 4 failure domains mapped.
- At least 3 risks identified in the full review.

---

## Cleanup

No cleanup required. All evidence is permanent.

---

## Production Translation

| Lab Step | Production Equivalent |
|---|---|
| Reading REFERENCE_ARCHITECTURE.md | Reading the team's architecture documentation, runbooks, and design documents |
| Completing the component inventory | Maintaining a service catalog in your CMDB or internal wiki |
| Tracing user journeys | Running distributed traces in your observability platform to understand request flow |
| Documenting trust boundaries | Reviewing network policy, IAM policies, and mTLS configuration |
| Building the failure domain map | Running chaos engineering experiments or tabletop exercises to validate failure assumptions |
| Completing the full review | Writing the onboarding architecture review that you hand off to your replacement when you rotate off the system |
