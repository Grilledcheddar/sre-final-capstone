# Module 03 Challenges — Service and Dependency Mapping

Complete these challenges after finishing the lab. Each challenge builds on the previous one. Do not skip to a later challenge without completing the earlier ones.

---

## Beginner Challenge

**Title:** Annotate every dependency with a failure consequence

**What to do:**

Open your completed `dependency-map.md` from `labs/evidence/03-service-dependency-mapping/`. For each of the twelve dependency relationships in `dependencies.csv`, add a one-sentence "failure consequence" annotation.

The annotation must state: "If [target service] fails, [source service] will [specific behavior]."

Examples of acceptable annotations:
- "If opsbridge-db fails, opsbridge-api will be unable to serve any authenticated requests because all reads and writes require the database."
- "If log-ingestion fails, opsbridge-api will continue serving requests normally but structured logs will not be forwarded, creating observability gaps."

Examples of unacceptable annotations:
- "If the database fails, the API will break." (too vague — which API? what does "break" mean?)
- "Failure is bad." (not a consequence)

Write your annotations in a new section of your `dependency-map.md` titled `## Dependency Failure Annotations`. One entry per dependency relationship, twelve entries total.

**Why this matters:**

In production, the dependency map is most useful during an incident when an SRE needs to know immediately what is affected. Pre-written failure consequence annotations turn a static map into an operational guide. Many runbooks include this information for exactly that reason.

**Minimum acceptable answer:**

All twelve dependency relationships annotated. Each annotation names both services and describes a specific behavior — not a generic "it will fail." Annotations distinguish between synchronous (immediate failure) and async (degradation, not failure) dependencies.

---

## Intermediate Challenge

**Title:** Build a reverse dependency index

**What to do:**

The `dependencies.csv` file is organized by source (what depends on what). Build a reverse index organized by target (who depends on me?).

Create the file `labs/evidence/03-service-dependency-mapping/reverse-dependency-index.md`.

Structure it as one section per service. For each service, list:
- Every service that directly depends on it (direct dependents)
- The dependency type for each direct dependent
- A count of total dependents

Then, for the three services with the most dependents, add an "escalation priority" note: if this service shows signs of trouble, who should be paged first and why?

Format example (one section):

```
### opsbridge-db (SYN-SVC-003)
Direct dependents: 3
- opsbridge-api (SYN-SVC-002) — synchronous, critical
- reporting-pipeline (SYN-SVC-008) — async, medium
- ticket-service (SYN-SVC-007) — synchronous, medium
Escalation priority: Page platform_lead immediately — synchronous dependents opsbridge-api and ticket-service will fail within seconds of db unavailability.
```

**Why this matters:**

During an incident, you are looking up a failing service and asking "what is this breaking?" The forward dependency map (source → target) answers "what does this service need?" The reverse index answers "who needs this service?" Both directions matter, and most teams only document one of them.

**Minimum acceptable answer:**

All eight services have a section. Dependent counts are correct. The three highest-blast-radius services have an escalation priority note that names the owner and explains the time sensitivity.

---

## Advanced Challenge

**Title:** Map a hypothetical cascading failure

**What to do:**

A cascading failure occurs when the failure of one service causes a chain of failures in dependent services, which then cause further failures. This challenge asks you to model a realistic cascading failure scenario for the OpsBridge platform.

Scenario: At 14:03, `sre_oncall` receives an alert that `opsbridge-db` (SYN-SVC-003) is responding with query timeout errors. The database is not down, but it is severely degraded — query latency has spiked to 12 seconds on all queries. The SLO for opsbridge-db is 99.9% availability.

Create the file `labs/evidence/03-service-dependency-mapping/cascading-failure-model.md`.

In it, write a minute-by-minute cascade model for the first fifteen minutes of this event, based on the dependency relationships in your map. For each service affected, state:

- What time it is affected (relative to T=0 at 14:03)
- What the observed behavior is (timeouts, errors, queue backup, etc.)
- Whether the effect is hard failure or degradation
- What `sre_oncall` or `platform_lead` would see in their monitoring at that moment

Then write a "cascade stopping point" analysis: at what point does the cascade stop? Which services are never affected, and why?

Finally, write a single paragraph titled "Prevention Opportunity" describing one architectural change that would reduce the blast radius of this specific cascade.

**Why this matters:**

Cascading failure modeling is how SRE teams write incident scenarios for game days and chaos engineering exercises. The model you build here is the same kind of document that a chaos engineering team would use to design a fault-injection test. The prevention opportunity analysis is how engineering teams prioritize reliability investment.

**Minimum acceptable answer:**

At least eight time points in the cascade model. Each time point names the affected service and the observed behavior. The cascade stopping point analysis correctly identifies at least two services that are not affected and explains why. The Prevention Opportunity paragraph names a specific architectural change, not a generic "add more redundancy."

---

## Stretch Challenge

**Title:** Write a dependency-aware runbook section

**What to do:**

Select one Tier-1 service from the OpsBridge platform: `opsbridge-api` (SYN-SVC-002).

Write a runbook section for this service that an on-call SRE (`sre_oncall`) could use during an incident at 2 a.m. without any prior context about the platform.

Create the file `labs/evidence/03-service-dependency-mapping/opsbridge-api-runbook-section.md`.

The runbook section must include:

1. **Service identity** — What is this service? What does it do in one sentence? What is its SLO?
2. **Upstream dependencies** — For each upstream dependency, the runbook must list: service name, dependency type (synchronous or async), and the first health check command or monitoring query to run to confirm whether that upstream is healthy.
3. **Downstream blast radius** — For each downstream service, the runbook must state what symptoms the downstream service will show if the API is degraded.
4. **First responder steps** — A numbered list of the first five things to check when paged about opsbridge-api. Each step must be specific enough that an engineer who has never seen OpsBridge before can execute it.
5. **Escalation matrix** — Who to page when, based on whether the root cause is in the API itself, in opsbridge-db, or in an unknown upstream.

The runbook section must be written as if it will be used in a real incident. That means: no vague steps, no generic advice, no "check the logs" without specifying which logs and what to look for.

**Why this matters:**

Service ownership without a runbook is an incomplete responsibility. Dependency mapping without operational documentation is a research exercise, not an operational artifact. This challenge bridges the gap between the inventory you built and the documentation an on-call engineer actually needs. In many organizations, this specific artifact — a dependency-aware runbook section — is the most valuable output of a service review exercise.

**Minimum acceptable answer:**

All five sections present. Upstream dependencies list includes both opsbridge-db and the metrics-collector relationship (even though it is async, it affects observability). Downstream blast radius covers opsbridge-frontend and explains the user-visible impact. First responder steps are numbered, specific, and include at least one health check endpoint reference from the kubernetes-objects.yaml data. Escalation matrix distinguishes between at least three different root cause scenarios.
