# Module 09: Incident Response Drill

## Learning Objectives

By the end of this module you will be able to:

1. Distinguish triage, mitigation, and resolution and explain why the order matters.
2. Assign severity and priority correctly and explain the difference between the two.
3. Construct an accurate incident timeline from raw log and ticket data.
4. Write professional status updates at appropriate intervals for different audiences.
5. Execute an escalation decision and document it correctly.
6. Lead or participate in a structured postmortem (blameless, causal, action-oriented).
7. Write a postmortem document that meets the quality bar for a professional portfolio.
8. Produce a complete incident response artifact set for SYN-INC-001.

---

## Plain-English Explanation

### What Is an Incident?

An incident is an unplanned interruption to a service or a degradation in service quality that affects users. It is not the same as a known maintenance window or a planned outage. An incident is something that went wrong unexpectedly.

Not every alert is an incident. A transient CPU spike that resolves in 30 seconds is an alert, not an incident. A 40% error rate sustained for 47 minutes affecting real users is an incident.

Most organizations define incidents by severity, and severity determines how urgently the incident must be resolved and how many resources are devoted to it.

### Triage, Mitigation, and Resolution

These three phases happen in sequence. Understanding the sequence is critical because conflating them leads to poor decisions during incidents.

**Triage** is the phase of rapid assessment. In triage, you are answering: "What is broken? How many users are affected? Is this getting better or worse? What is the probable cause?" Triage does not fix anything — it informs the team about the scope of the problem. Triage should take minutes, not hours.

**Mitigation** is the phase of reducing harm. Mitigation stops the bleeding without necessarily fixing the root cause. Rolling back a bad deployment is mitigation. Failing over to a backup region is mitigation. Enabling a feature flag to bypass the broken code path is mitigation. After mitigation, the service is restored to an acceptable state, even if the underlying cause has not been fixed.

**Resolution** is the phase of fixing the root cause. Resolution ensures the problem cannot recur in the same way. It may involve a code fix, a configuration correction, a runbook update, or a process change. Resolution happens after mitigation and often happens over days, not minutes.

**Why the order matters:** Teams that attempt to find root cause during triage waste precious minutes while users are affected. Teams that attempt to fix root cause before mitigating keep users in a degraded state longer than necessary. Triage fast, mitigate first, then resolve.

### Severity vs. Priority

**Severity** describes the impact of the incident on users. Common levels:
- SEV-1 / Critical: Complete service unavailability, significant data loss, or security breach affecting all users.
- SEV-2 / High: Significant service degradation affecting many users, no complete workaround available.
- SEV-3 / Medium: Partial service degradation with a workaround available, or affecting a subset of users.
- SEV-4 / Low: Minor issue, most users unaffected, workaround readily available.

**Priority** describes the urgency of the response — how quickly the team must act. Priority is often derived from severity but can differ based on business context. A SEV-2 incident affecting VIP customers might be Priority 1. A SEV-2 incident in a non-critical workflow at 2 AM might be Priority 2.

Confusing severity and priority leads to misallocated resources: treating a low-impact issue as urgent (wasting on-call energy) or treating a high-impact issue as non-urgent (failing users longer than necessary).

### Status Updates

During an incident, communication is as important as technical response. Status updates keep stakeholders informed without requiring them to interrupt the incident responders.

A good status update contains:
- The current state of the incident (improving, stable, worsening).
- What actions are currently being taken.
- The estimated time to mitigation or resolution (even if approximate).
- Any user impact that is known.

Status updates should be written for the audience receiving them. A technical update for the on-call team includes log evidence and hypothesis. A business update for `platform_lead` or executives uses plain language without technical jargon.

Status update cadence:
- Every 15 minutes for SEV-1 and SEV-2 incidents until mitigation.
- Every 30 minutes during investigation of complex issues.
- On any significant state change (mitigation achieved, new hypothesis, escalation).

### Escalation

Escalation is the act of bringing in additional expertise or authority when the current responders cannot make progress. Escalation is not a failure — it is a responsible action that prevents incidents from dragging on while the wrong people struggle alone.

Know when to escalate:
- You have been investigating for longer than your organization's escalation threshold (often 15–30 minutes for SEV-1).
- The incident has grown beyond the scope you can handle.
- You need a decision made that is above your authority level.
- You have exhausted your diagnostic options and need domain expertise.

Document every escalation: who was called, at what time, and what information was shared.

### Postmortem

A postmortem (also called an incident review or retrospective) is a structured analysis conducted after an incident to understand what happened, why it happened, and how to prevent recurrence.

The modern SRE approach to postmortems is blameless. Blameless means: the analysis focuses on systemic causes (processes, tooling, configuration, design decisions) rather than on individual mistakes. People make mistakes in the context of the systems they work in. The goal is to improve the system so that the same class of error cannot cause the same incident again.

A complete postmortem document contains:
1. Incident summary (timeline, impact, root cause in one paragraph).
2. Timeline (precise, minute-by-minute reconstruction of what happened).
3. Root cause analysis (the deepest systemic cause identified).
4. Impact assessment (how many users, how long, what data).
5. Detection analysis (how was the incident discovered? Was it timely?).
6. Response analysis (what went well? What slowed the response?).
7. Action items (specific, assigned, time-bound changes to prevent recurrence).

---

## Why This Matters for SRE Work

Incident response is the most visible part of SRE work. When a service fails, the entire company is watching. A well-handled incident with clear communication, fast mitigation, and a thorough postmortem builds trust with stakeholders and users. A poorly-handled incident — delayed response, poor communication, no follow-through on action items — erodes trust and creates organizational anxiety.

The postmortem is where SREs add long-term value. The mitigation stops the bleeding. The postmortem prevents the next bleeding. Most reliability improvements come from postmortem action items, not from proactive engineering.

---

## Capstone Context: SYN-INC-001

The scenario for this module:

At 14:23 UTC, the API service (SYN-SVC-002) began returning 503 errors to approximately 40% of requests. The incident was detected at 14:25 UTC by `sre_oncall` when the `SYN-SVC-002_HighErrorRate` alert fired.

Root cause: A deployment of version 2.4.1 of SYN-SVC-002 was rolled out without a readiness probe check. The new pod started accepting traffic before it was ready, causing requests to reach a pod that could not serve them.

Mitigation: `sre_oncall` identified the deployment as the likely cause at 14:38 UTC and initiated a rollback to version 2.4.0 at 14:41 UTC. Rollback completed and error rates returned to baseline at 14:52 UTC.

Resolution: `sre_oncall` and `platform_lead` reviewed the deployment pipeline configuration. A readiness probe was added to the SYN-SVC-002 deployment manifest. Version 2.4.2 (with the probe fix) was deployed at 16:30 UTC with no errors.

Duration: 47 minutes (14:23 UTC to 15:10 UTC — the 18-minute gap between rollback completion and formal incident closure covered impact verification).

Involved parties: `sre_oncall` (primary responder), `platform_lead` (escalation, root cause analysis), `user_alpha` (reported slowness at 14:26 UTC via support channel).

---

## Mental Model

Think of incident response as a three-act structure:

**Act 1 — Detect and Triage:** Something is wrong. Stop what you are doing, orient to the situation, and answer: what, where, how bad, and is it getting better or worse? Do not fix anything yet.

**Act 2 — Mitigate and Communicate:** Stop the harm. Roll back, fail over, toggle a feature flag, restart a service. Update your stakeholders every 15 minutes. Do not go silent.

**Act 3 — Investigate and Learn:** Once users are no longer harmed, find out why. Be systematic, be blameless, and be specific about action items. An action item that says "be more careful" is not an action item.

The incident timeline is the thread connecting all three acts. Maintain it during the incident — even rough notes with timestamps are valuable. After the incident, the timeline is the foundation of the postmortem.

---

## Common Mistakes

**Mistake 1: Jumping to a hypothesis and stopping.**
Confirmation bias is dangerous during incidents. You form a hypothesis (it's the new deployment) and start confirming it while missing evidence that contradicts it. Always exhaust evidence gathering before committing to a hypothesis.

**Mistake 2: Fixing instead of mitigating.**
The fastest path to restoring service is usually rollback or failover. Attempting to fix the bug live during the incident prolongs user impact while the team debugs. Mitigate first, debug later.

**Mistake 3: Going silent during investigation.**
If you have been quiet for 20 minutes during a SEV-1, stakeholders assume the worst. Send a "still investigating" update every 15 minutes even if there is nothing new to report.

**Mistake 4: Assigning blame in the postmortem.**
"User_alpha triggered the incident by filing a support ticket" or "the engineer who wrote the bad config caused this" are blame statements. They prevent honest discussion and discourage people from reporting future issues. Focus on: what system or process made this error possible?

**Mistake 5: Vague action items.**
"Improve the deployment process" is not an action item. "Add a readiness probe validation step to the SYN-SVC-002 CI/CD pipeline before any deployment to production — owner: `platform_lead`, due: 7 days from today" is an action item.

**Mistake 6: Conflating severity and priority.**
A SEV-3 incident involving a VIP customer may need Priority 1 response. A SEV-2 incident in a rarely-used feature may be Priority 3. Do not assume priority equals severity.

**Mistake 7: Not closing the incident formally.**
An incident is "closed" when: user impact has been confirmed to be resolved, monitoring confirms the service is healthy, and a postmortem is either scheduled or completed. Closing an incident without verification leads to incidents that "resolve themselves" in the ticket system while users are still experiencing issues.

---

## Evidence You Must Produce

This module requires three evidence artifacts:

1. **`incident-timeline.md`**: A precise, minute-by-minute timeline of SYN-INC-001 from first detection through resolution. Include all actions, decisions, and communications with timestamps.

2. **`status-updates.md`**: Three status updates written during the incident: one at 14:30 UTC (early investigation), one at 14:45 UTC (mitigation in progress), one at 15:10 UTC (incident closed). Each update must have a technical version and a plain-language version.

3. **`postmortem-SYN-INC-001.md`**: A complete postmortem document following the standard format. Must include a blameless root cause analysis and at least three specific, assigned action items.

All three artifacts are required for the Final Evidence Packet (Module 12).

---

## Summary

Incident response is a skill that requires discipline under pressure. The key principles are: triage before fixing, mitigate before resolving, communicate constantly, and always follow up with a blameless postmortem. SYN-INC-001 provides the concrete scenario for this module: a 47-minute API outage caused by a deployment without readiness probes. The evidence artifacts you produce — timeline, status updates, and postmortem — are the professional outputs that demonstrate this skill in your portfolio.

---

## Incident Response Quick Reference

```
Phase 1 — Triage (first 5 minutes):
  - What service is affected?
  - What is the user impact?
  - Is the situation stable or worsening?
  - What changed recently? (deployments, config changes, external events)
  - Assign initial severity.

Phase 2 — Mitigation (as fast as possible):
  - What is the fastest path to restoring service?
  - Can we roll back? Fail over? Toggle a feature flag?
  - Execute mitigation.
  - Confirm mitigation by checking metrics.

Phase 3 — Communication (throughout):
  - Update stakeholders every 15 minutes.
  - Send a status update when:
    - Incident is first detected and acknowledged.
    - Any significant new finding is made.
    - Mitigation is achieved.
    - Incident is closed.

Phase 4 — Resolution (after mitigation):
  - Identify root cause.
  - Implement permanent fix.
  - Schedule postmortem.

Phase 5 — Postmortem (within 5 business days):
  - Write blameless timeline.
  - Identify root cause and contributing factors.
  - Define specific action items with owners and due dates.
  - Share with all stakeholders.
  - Track action item completion.
```
