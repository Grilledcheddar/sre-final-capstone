# Module 01 Quiz — System Architecture Review

Save your answers in `labs/evidence/01-architecture-review/quiz-answers.md`.

---

## Questions

**1.** (Multiple choice) Which of the following best describes the purpose of identifying failure domains in a system architecture review?

A. To prove that the system has redundancy and will never go down.
B. To understand which components fail together so that blast radius can be predicted and mitigated.
C. To identify which team is responsible for each part of the system for billing purposes.
D. To satisfy a compliance requirement for financial systems.

**2.** (Multiple choice) In the OpsBridge architecture, which component is identified as a shared single point of failure across the largest number of application services?

A. SYN-SVC-001 (auth-service)
B. SYN-SVC-003 (ops-gateway)
C. ops-db (primary database)
D. ops-cache (cache layer)

**3.** (Multiple choice) A trust boundary in a system architecture refers to:

A. The maximum number of requests per second a service can handle before it throttles.
B. The line between system components that operate under different levels of trust, requiring explicit authorization to cross.
C. The boundary between services owned by different teams within the same company.
D. The geographic boundary within which data must be stored for compliance purposes.

**4.** (Multiple choice) Which of the following user journeys has the longest dependency chain in OpsBridge, based on the architecture described in the lesson?

A. User views the dashboard landing page.
B. User logs out.
C. User creates an alert rule (which must be activated in SYN-SVC-004 via async queue).
D. User updates their profile display name.

**5.** (Short answer) Explain the difference between data flow direction and dependency direction in an architecture, and why both matter for SRE work. Use a specific example from the OpsBridge architecture.

**6.** (Short answer) `SYN-SVC-006` (queue-worker) is classified as Tier 2. Explain what this means operationally and give one example of a user-facing impact and one example of a non-user-facing impact if SYN-SVC-006 were unavailable for 30 minutes.

**7.** (Short answer) The reference architecture shows three trust boundaries. A new SRE asks why the boundary between the API gateway and internal services matters if all services are inside the same private network. Write a response that explains the security and reliability rationale.

**8.** (Scenario) `sre_oncall` receives an alert at 3 a.m. that `SYN-SVC-001` is returning 503 errors. Using only the architecture review you produced in this lab, describe the first three diagnostic steps you would take and explain why, based on the architecture.

**9.** (Scenario) `platform_lead` proposes adding a new service, `SYN-SVC-009`, that will serve user notification preferences. It will read from `ops-db` and write preference changes to `ops-queue`. Based on your architecture review, identify at least two architectural concerns this change raises.

**10.** (Evidence interpretation) A learner's architecture review has the following entry in the component inventory: "SYN-SVC-004: alert router. Tier 1. Handles alerts." Rate this entry on a scale of 1 to 5 and identify exactly what is missing.

**11.** (Decision justification) Your architecture review identifies that `ops-cache` is a dependency for session token storage, but the reference architecture does not specify whether `ops-cache` is deployed with redundancy. Describe how you would record this uncertainty in your review and what operational risk it creates.

**12.** (Multiple choice) An architecture diagram was last updated 18 months ago. During your review, you notice that the diagram shows SYN-SVC-007 as a direct dependency of SYN-SVC-003, but a configuration file you examine shows SYN-SVC-007 sends data to a dedicated metrics endpoint, not to SYN-SVC-003. What should you do?

A. Trust the diagram and ignore the configuration file — the diagram is the authoritative source.
B. Trust the configuration file and update the diagram immediately.
C. Record the discrepancy in your architecture review, note which source is more likely current, and flag it for verification with the system owner.
D. Assume the configuration file is misconfigured and file a bug report.

---

## Answer Key

**1. B**

Explanation: Failure domains are a reliability tool, not a redundancy proof or a billing tool. Understanding which components fail together allows an SRE to predict the blast radius of a failure before it happens and to design mitigations (redundancy, circuit breakers, fallback paths) accordingly.

**2. C**

Explanation: ops-db is explicitly described as a shared dependency for SYN-SVC-001, SYN-SVC-002, SYN-SVC-003, SYN-SVC-005, and SYN-SVC-008. SYN-SVC-001 is also a broad SPOF, but its scope is "all authenticated requests" rather than "all data persistence." ops-db failure would cause SYN-SVC-001 to fail as well, making it the deeper root SPOF.

**3. B**

Explanation: A trust boundary is the line between components with different trust levels that require explicit authorization to cross. It is not a performance boundary, an ownership boundary, or a data residency boundary (though those may also exist in a system).

**4. C**

Explanation: Creating an alert rule involves: browser → DNS → TLS → API gateway → SYN-SVC-001 (token check) → SYN-SVC-003 → ops-db (write) → ops-queue (publish) → SYN-SVC-006 (consume) → SYN-SVC-004 (activate). This is at least nine hops, making it the longest chain of the options listed.

**5.** Strong answers will include:

Data flow direction: where data moves. In OpsBridge, the browser sends a login request to the API gateway, which sends it to SYN-SVC-001. Data flows browser → gateway → SYN-SVC-001.

Dependency direction: what component needs what other component to function. The API gateway depends on SYN-SVC-001 (it needs it to validate tokens). SYN-SVC-001 depends on ops-db (it needs it to look up credentials). Dependency arrows go in the opposite direction from data flow in some cases.

Why both matter: data flow tells you what path a request takes. Dependency direction tells you what will break if a component is unavailable. An SRE needs both maps: the data flow map for tracing incidents, and the dependency map for impact assessment.

**6.** SYN-SVC-006 at Tier 2 means its failure degrades experience but does not block core synchronous user workflows.

User-facing impact: Alert rules created during the 30-minute outage are written to ops-db but not activated in SYN-SVC-004. Users will not receive alerts for events that occur during this window.

Non-user-facing impact: Background jobs queued in ops-queue accumulate and are not processed. Depending on queue depth and TTL settings, some jobs may expire. When SYN-SVC-006 recovers, it may face a large backlog that causes processing delays.

**7.** Even inside a private network, a network perimeter is not the only protection needed. Internal services may have vulnerabilities that, if exploited, would allow lateral movement. The API gateway to internal services boundary enforces: that only authenticated and authorized requests reach internal services, that internal service APIs are not accidentally exposed to non-gateway callers (which could happen if network policy is misconfigured), and that request routing is controlled and auditable. mTLS between the gateway and internal services also ensures that a compromised internal service cannot impersonate the gateway to other services.

**8.** Step 1: Check whether ops-db is healthy. SYN-SVC-001 depends on ops-db for credential lookups. A database failure would cause SYN-SVC-001 to return 503 on all credential validation requests. Check the ops-db metrics and connection pool status.

Step 2: Check whether ops-cache is healthy. SYN-SVC-001 writes session tokens to ops-cache. If ops-cache is unavailable, token issuance may be failing even if credential validation succeeds.

Step 3: Check the SYN-SVC-001 pod/process logs for the specific error. Is it a connection timeout (pointing to ops-db or ops-cache), an internal application error, or a resource exhaustion error (memory, file descriptors)?

All three steps derive directly from the dependency graph in the architecture review.

**9.** Concern 1: ops-db contention. SYN-SVC-009 adds another reader to ops-db, which is already a shared SPOF. Increased read load on ops-db during peak periods could degrade all existing ops-db consumers. A read replica should be considered.

Concern 2: ops-queue contention. SYN-SVC-009 writes to ops-queue, which is currently used by SYN-SVC-006. Adding another writer without adding a dedicated queue topic or namespace means SYN-SVC-009's messages could compete with existing messages. SYN-SVC-006 must be updated to not process preference change messages, or a separate queue must be used.

**10.** Rating: 1 out of 5.

Missing: Owner (who is responsible for this service), SPOF assessment (is it a single point of failure and why), tier rationale (why is it Tier 1 specifically), operational detail (what kind of alerts, what happens if it fails), and dependency information (what does it consume from and what depends on it).

**11.** Record it as: "ops-cache deployment configuration: UNCERTAIN. Reference architecture does not specify whether ops-cache is deployed as a single instance or a cluster. If deployed as a single instance, it is a SPOF for session token storage. A failure of a single-instance ops-cache during peak hours would cause all new logins to fail until ops-cache recovers or SYN-SVC-001 falls back to an alternative session storage mechanism (not documented). Verification needed: inspect deployment manifest for ops-cache, confirm replication factor."

The operational risk is that an SRE responding to a SYN-SVC-001 degradation incident would not know whether to try restarting ops-cache (safe for a cluster, potentially disruptive for a single instance under load) without this information.

**12. C**

Explanation: Architecture diagrams become stale. Configuration files reflect the currently deployed state. The right action is to record the discrepancy, note that the configuration file is more likely current (since it was deployed), and flag it for the system owner to verify and update the diagram. Updating the diagram yourself without verification risks introducing incorrect information if the configuration file itself was a temporary or incorrect state.
