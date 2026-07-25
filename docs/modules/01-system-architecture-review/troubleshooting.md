# Module 01 Troubleshooting — System Architecture Review

---

## Issue 1 — Reference architecture document is missing or incomplete

**Symptom:**

`docs/REFERENCE_ARCHITECTURE.md` either does not exist or contains placeholder text that does not describe the OpsBridge components.

**Likely Cause:**

The repository scaffold was generated without populating the reference architecture document, or the document was accidentally deleted or truncated.

**Inspection Step:**

Run `git log --all -- docs/REFERENCE_ARCHITECTURE.md` to check the file's history. If it appears in the log, restore it. If it has never existed, check whether there is a `docs/` directory at all and whether any architecture documents are present under a different name.

**Fix:**

If the file exists in git history:
```
git checkout HEAD -- docs/REFERENCE_ARCHITECTURE.md
```

If the file has never been committed, check the `docs/` directory for any file with "architecture" in the name:
```
ls docs/
```

If no architecture document exists, use the component table provided in the Module 01 lesson (`lesson.md`) as a substitute reference and note this in your evidence document. The lesson contains the complete component inventory needed to complete the lab.

**Prevention Note:**

Before starting any lab, confirm all referenced source documents are present. The Module 00 orientation checklist includes a step to verify that key documentation files are accessible.

---

## Issue 2 — Component inventory has fewer than 13 rows

**Symptom:**

After completing the component inventory template, the learner realizes they have only eight rows (one per SYN-SVC-* service) and the validator flags the inventory as incomplete.

**Likely Cause:**

The learner focused on the application services and did not include the infrastructure components (ops-db, ops-cache, ops-queue, ops-metrics-store) or the external integrations (paging integration, external ticketing system).

**Inspection Step:**

Count the rows in your `component-inventory.md`. Compare to the list in the lab instructions under Step 3, which specifies all 13 required entries.

**Fix:**

Add a row for each missing component. Infrastructure components can be found in the reference architecture under the "Data Layer" and "Telemetry and Alerting" sections. External integrations appear under "External Dependencies" or "Ticketing Integration."

For each new row, fill in all seven columns. For external components where tier and owner are not specified in the reference architecture, write "External — N/A" for owner and "3 (operational impact only, no user-facing SLO)" for tier, with a note explaining the reasoning.

**Prevention Note:**

When building a component inventory, always ask: "Are there any components that are not services — databases, queues, caches, external APIs?" and add them explicitly. A component inventory that only lists microservices is always incomplete.

---

## Issue 3 — User journey trace skips the external network steps

**Symptom:**

The user journey trace for "Login" starts at the API gateway rather than at the user's browser. The learner's chain shows six hops, but the strong answer shows nine or more.

**Likely Cause:**

The learner focused on the internal architecture and implicitly assumed that the external network (DNS, TLS, internet routing) is not part of the journey.

**Inspection Step:**

Read through your journey trace for Login. Does it mention:
- DNS resolution for `dashboard.opsbridge.example.test`?
- TLS handshake at the public endpoint?
- The browser making the initial request?

If not, the trace is incomplete.

**Fix:**

Prepend the external steps to the beginning of each journey trace. Add a note for each external step specifying whether it is inside or outside OpsBridge's operational control.

External steps (outside OpsBridge control):
- DNS resolution
- TLS certificate chain validation
- Internet routing to the public IP

Internal steps (inside OpsBridge control):
- API gateway processing
- All internal service calls
- Data layer interactions

**Prevention Note:**

Always start user journey traces from the perspective of the actual user, not from the perspective of the first internal component. Incidents frequently involve external dependencies (DNS outages, certificate expirations, ISP routing changes) that a trace starting at the API gateway would never reveal.

---

## Issue 4 — Failure domain map groups by team ownership rather than shared failure condition

**Symptom:**

The failure domain map lists domains like "Platform Team Services" and "SRE Team Services" rather than grouping by shared dependencies or shared failure conditions.

**Likely Cause:**

The learner applied an organizational model to the architecture instead of a technical failure model. Team ownership and failure domains are different concepts.

**Inspection Step:**

For each domain in your map, ask: "Is there a single technical event (a specific component failing, a network partition, a database outage) that would cause all components in this domain to fail simultaneously?" If the answer is "no" or "not really," the domain is probably an organizational grouping, not a failure domain.

**Fix:**

Rebuild the failure domain map starting from the shared dependencies:

1. Find shared single points of failure: ops-db, ops-cache, API gateway, SYN-SVC-001.
2. For each, list all components that depend on it.
3. Name the domain by its trigger failure, not by team ownership.

Example: "ops-db Failure Domain" contains all components that would fail if ops-db became unavailable. This is a technical grouping, not an organizational one.

**Prevention Note:**

Read the lesson section on failure domains again. The key phrase is "components that fail together when a shared dependency fails." If your domains could be described by organizational chart rather than by technical dependency, they are the wrong grouping.

---

## Issue 5 — Trust boundary analysis is too generic

**Symptom:**

The trust boundary analysis contains entries like: "Boundary 1: External to internal. This boundary protects internal services. TLS is used. It is important for security."

The validator does not flag this (it checks file presence, not content), but the portfolio defense reviewer will flag it as insufficient.

**Likely Cause:**

The learner described trust boundaries in abstract security terms without connecting them to OpsBridge's specific components, controls, or failure modes.

**Inspection Step:**

Read through your trust boundary analysis. For each boundary, check:
- Does it name the specific OpsBridge components on each side?
- Does it describe what would happen specifically in OpsBridge if the boundary were bypassed?
- Does it reference a specific monitoring or alerting mechanism (or note its absence)?

If any of these is missing, the entry needs expansion.

**Fix:**

For each boundary, rewrite it by answering these questions with OpsBridge-specific details:

1. What are the named components on each side of this boundary?
2. What type of traffic crosses it and with what protocol?
3. What would an attacker be able to access if they bypassed this boundary?
4. What is the specific control that enforces the boundary (TLS, mTLS, token check, service account)?
5. What monitoring confirms the boundary is functioning?

Use the lesson's "Annotated Example" in the solution for reference on what a strong trust boundary entry looks like.

**Prevention Note:**

Generic security language is a red flag in SRE documentation. Any claim like "security is important" or "this protects sensitive data" that does not name specific data, specific controls, and specific failure consequences is not evidence — it is decoration.
