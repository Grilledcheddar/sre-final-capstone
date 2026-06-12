# Module 01 Challenges — System Architecture Review

---

## Beginner Challenge

**Title:** Identify the longest dependency chain

From the component inventory and user journey traces you produced in the lab, identify the single longest dependency chain in the OpsBridge architecture — the path from the user's browser to the deepest data store, passing through the most intermediate components.

Write up your answer in `labs/evidence/01-architecture-review/longest-dependency-chain.md` including:
1. The full list of components in the chain, in order.
2. The request type that travels this path.
3. The number of hops.
4. At least two components on this path that, if they failed, would break the entire chain.

**Minimum acceptable answer:** Chain has at least five hops. Two components correctly identified as critical. The path corresponds to a realistic user journey from the reference architecture.

---

## Intermediate Challenge

**Title:** Write a new-team-member architecture briefing

Imagine you have a new SRE joining the OpsBridge team tomorrow. They have general SRE experience but have never seen OpsBridge. Write a two-page architecture briefing document — `labs/evidence/01-architecture-review/new-team-member-briefing.md` — that covers:

1. What OpsBridge is and what it does (from a user perspective).
2. The top five things they need to understand about the architecture to be on-call effective from their first week.
3. The three biggest operational risks in the current architecture.
4. Three questions they should ask in their first week to verify their understanding.

**Minimum acceptable answer:** Document is readable by someone with no prior OpsBridge knowledge. The five architecture points are specific to OpsBridge, not generic SRE advice. The three risks are derived from your architecture review, not invented. The three questions are answerable by looking at real artifacts (configs, dashboards, runbooks).

---

## Advanced Challenge

**Title:** Identify and document an architectural gap

Based on your architecture review, identify one gap in the current OpsBridge architecture — something that should be there but is missing, or something that is present but is implemented in a way that creates operational risk.

Examples of gaps:
- A Tier 1 service with no documented failover path.
- A trust boundary with no documented monitoring or alerting.
- A data component with no backup or recovery procedure noted in the architecture.
- A user journey that lacks an audit trail.

For your identified gap, write `labs/evidence/01-architecture-review/architectural-gap-analysis.md` with:

1. The gap description.
2. Why it matters for reliability or security.
3. What a remediation would look like.
4. What evidence you would need to confirm the gap is real (vs. simply not documented).
5. The risk level (High/Medium/Low) with your reasoning.

**Minimum acceptable answer:** Gap is specific and traceable to the reference architecture. Remediation is realistic (not "rebuild the entire auth system"). Evidence requirement is concrete. Risk level has a reasoned justification.

---

## Stretch Challenge

**Title:** Design a change impact assessment process for OpsBridge

An SRE team managing a system like OpsBridge needs a repeatable process for assessing the impact of proposed changes before they are made. The process should work for code changes, configuration changes, and infrastructure changes.

Design this process and document it in `labs/evidence/01-architecture-review/change-impact-assessment-process.md`. Your process must:

1. Be triggered by the change request `SYN-CHANGE-001` as an example (use it as a worked example at the end).
2. Include a checklist of questions to ask for any change.
3. Specify who is consulted at each stage (use the synthetic user handles).
4. Define the criteria that would cause a change to be blocked or escalated.
5. Define the artifacts that must be produced before a change is approved.

Then apply your process to `SYN-CHANGE-001`. Show all the questions answered, the consultations required, and the approval/block decision with reasoning.

**Minimum acceptable answer:** Process has at least eight checklist questions. All five components are present. The worked example for SYN-CHANGE-001 answers all questions with specific references to the OpsBridge architecture. A clear approve/block decision is reached with documented reasoning.
