# Lab 09: Incident Response Drill — SYN-INC-001

## Goal

Reconstruct the complete incident timeline for SYN-INC-001, write status updates at three points during the incident, and produce a full postmortem document. All artifacts must be portfolio-quality and internally consistent with the scenario data.

---

## Prerequisites

- Completed Module 08 (SLI/SLO Design) — understanding error budget impact of this incident.
- Access to `labs/sample-data/incidents.csv`, `labs/sample-data/tickets.csv`, and `labs/sample-data/chat-transcript.md`.
- Familiarity with the SYN-INC-001 scenario from the Module 09 lesson.

---

## Synthetic Data Notice

All data files are synthetic. The incident described in this lab did not occur on any real system. The timestamps, usernames, log entries, and ticket data are constructed to reflect a realistic incident scenario. `sre_oncall`, `platform_lead`, and `user_alpha` are fictional identifiers.

---

## Scenario Recap

At 14:23 UTC, SYN-SVC-002 (API Gateway) began returning 503 errors to approximately 40% of requests. The root cause was a deployment of version 2.4.1 without a readiness probe check. The service was mitigated via rollback to version 2.4.0 at 14:41 UTC. Errors returned to baseline at 14:52 UTC. The incident was formally closed at 15:10 UTC. Duration: 47 minutes of user impact.

---

## Step-by-Step Lab

### Step 1: Read the Source Data

Open `labs/sample-data/incidents.csv` and note:
- The incident identifier (SYN-INC-001)
- The start time, detection time, mitigation time, and close time
- The assigned severity and priority
- The responders listed

Open `labs/sample-data/tickets.csv` and note:
- Any ticket references related to SYN-INC-001
- The change ticket associated with the 2.4.1 deployment (SYN-CHANGE-001)
- Any support tickets filed by users during the incident

Open `labs/sample-data/chat-transcript.md` and read the full incident chat log. Note:
- Who said what and when
- What hypotheses were formed and tested
- When decisions (rollback, escalation) were made
- What information was shared in status updates

Spend at least 10 minutes reading all three sources before beginning Step 2.

---

### Step 2: Reconstruct the Incident Timeline

Create `labs/evidence/incident-timeline.md`. The timeline must include every event from the first sign of the problem through formal closure.

Use the following format for each entry:
```
| HH:MM UTC | Actor | Event |
```

Required timeline entries (minimum — you may add more from the chat transcript):

| Time (UTC) | Actor | Event |
|------------|-------|-------|
| 14:23 | SYN-SVC-002 | First 503 errors appear in logs; deployment of v2.4.1 completes |
| 14:25 | Alert System | `SYN-SVC-002_HighErrorRate` alert fires; pages `sre_oncall` |
| 14:26 | user_alpha | Files support ticket reporting "API returning errors" |
| 14:27 | sre_oncall | Acknowledges alert; begins triage |
| 14:30 | sre_oncall | Confirms 40% error rate; assigns SEV-2; sends first status update |
| 14:33 | sre_oncall | Reviews recent deployments; identifies v2.4.1 deployment at 14:20 |
| 14:35 | sre_oncall | Escalates to platform_lead; provides triage summary |
| 14:38 | platform_lead | Confirms missing readiness probe as probable cause |
| 14:41 | sre_oncall | Initiates rollback to v2.4.0 |
| 14:45 | sre_oncall | Sends status update: rollback in progress, error rate declining |
| 14:52 | sre_oncall | Error rate returns to baseline; rollback confirmed successful |
| 15:00 | sre_oncall, platform_lead | Begin root cause analysis |
| 15:10 | sre_oncall | Confirms user impact resolved; formally closes incident |
| 15:12 | sre_oncall | Sends incident closed status update |
| 16:30 | platform_lead | Deploys v2.4.2 with readiness probe fix; no errors |

Fill in any gaps from the chat transcript and tickets. Add timestamps that you find in the source data.

---

### Step 3: Assign and Justify Severity and Priority

Based on the incident facts, fill in the following table in your timeline document:

| Attribute | Value | Justification |
|-----------|-------|---------------|
| Severity | | |
| Priority | | |
| Impact scope | | |
| Time to detect | | |
| Time to mitigate | | |
| Time to resolve | | |

**Guidance:**
- Severity: Use the framework from the lesson (SEV-1 through SEV-4). 40% of requests failing is significant but not complete unavailability.
- Priority: Consider: what is the business impact? Is there a workaround? What is the expected resolution time?
- Impact scope: How many services were affected? Which users?

---

### Step 4: Write Three Status Updates

Write three status updates for SYN-INC-001. Each update must have two versions: a technical version (for `sre_oncall` and `platform_lead`) and a plain-language version (for `user_alpha` and executive stakeholders).

**Status Update 1 — 14:30 UTC (early triage, cause unknown)**

Technical version template:
```
[14:30 UTC] SYN-INC-001 STATUS UPDATE
Severity: [SEV-X]
Current state: [investigating / mitigating / resolved]
Observed: [what the metrics show]
Impact: [which services, which users, rough percentage]
Hypothesis: [what you think caused it, or "unknown"]
Actions in progress: [what you are doing right now]
Next update: [time of next update]
```

Plain-language version template:
```
[14:30 UTC] Service Update
Some users are experiencing errors when making API requests.
Our team is investigating and working to resolve this as quickly as possible.
We will provide an update by [time].
```

**Status Update 2 — 14:45 UTC (rollback in progress)**

By this point, you have identified the cause and initiated the rollback. The update should reflect:
- The root cause hypothesis (readiness probe missing).
- The mitigation action underway (rollback to v2.4.0).
- That error rates are declining.
- Estimated time to resolution.

Write both technical and plain-language versions.

**Status Update 3 — 15:10 UTC (incident closed)**

By this point, error rates are baseline, the rollback is complete, and user impact is resolved. The update should:
- Confirm the incident is resolved.
- State the duration of impact.
- Reference that a postmortem will be conducted.
- Thank the team.

Write both technical and plain-language versions.

---

### Step 5: Write the Postmortem

Create `labs/evidence/postmortem-SYN-INC-001.md` with the following sections. Each section must be complete — no placeholder text.

```markdown
# Postmortem: SYN-INC-001 — API Gateway 503 Error Spike
**Date of incident:** [date]
**Date of postmortem:** [date, typically within 5 business days]
**Authors:** [your learner identifier]
**Status:** [Draft / Final]
**Severity:** [SEV-X]

## Incident Summary
[One paragraph: what happened, when, impact, root cause, resolution.
This paragraph should stand alone as a complete summary for someone who reads nothing else.]

## Timeline
[Full timeline from Step 2 — paste or reference your incident-timeline.md]

## Root Cause Analysis
[Identify the deepest systemic cause. For SYN-INC-001, the immediate cause is
the missing readiness probe; the root cause is that the deployment process
allowed a deployment to proceed without validating readiness probe configuration.
Distinguish the immediate cause from the root cause and from contributing factors.]

### Immediate Cause
[What directly caused the 503 errors?]

### Root Cause
[What systemic condition allowed the immediate cause to occur?]

### Contributing Factors
[List 2–3 additional factors that made the incident worse or harder to detect. Examples:
- The alert fired 2 minutes after the incident started (detection delay).
- No automated rollback was configured for error rate thresholds.
- The deployment change ticket (SYN-CHANGE-001) did not include a readiness probe validation step.]

## Impact Assessment
| Dimension | Value |
|-----------|-------|
| Duration of user impact | 47 minutes |
| Services affected | SYN-SVC-002 (API Gateway) |
| Percentage of requests affected | ~40% |
| Error budget consumed | 18.8 minutes (8.7% of monthly budget) |
| Users directly impacted | [estimate or "unknown"] |
| Support tickets filed | 1 (user_alpha) |

## Detection Analysis
[How was the incident detected? How long did it take from start to detection?
What would have shortened the detection time? What would have lengthened it?]

## Response Analysis
### What Went Well
[List at least 3 things that worked during the incident response]

### What Could Be Improved
[List at least 3 things that slowed the response or could be done better]

## Action Items
[List all action items with: description, owner, due date, and expected outcome]

| # | Action Item | Owner | Due | Expected Outcome |
|---|-------------|-------|-----|-----------------|
| 1 | Add readiness probe validation to SYN-SVC-002 deployment pipeline | platform_lead | [7 days] | Prevents deployment of pods without confirmed readiness probes |
| 2 | Configure automated rollback when error rate exceeds 5% for 3 minutes | sre_oncall | [14 days] | Reduces time-to-mitigation for deployment-caused error spikes |
| 3 | Add SYN-CHANGE-001 review requirement for readiness probe presence | platform_lead | [5 days] | Catches readiness probe absence at change approval stage |

## Lessons Learned
[One paragraph synthesizing the most important lesson from this incident.
Blameless — focus on system and process improvements, not individual actions.]
```

---

### Step 6: Validate Your Artifacts

Check each of the three evidence artifacts against this list:

**Incident Timeline:**
- [ ] All required timestamps are present.
- [ ] Events are in chronological order.
- [ ] Actor is named for every event.
- [ ] No gaps longer than 10 minutes without explanation.

**Status Updates:**
- [ ] Three updates exist: 14:30, 14:45, and 15:10 UTC.
- [ ] Each update has both a technical and plain-language version.
- [ ] Updates are internally consistent with the timeline.
- [ ] Each update includes next-steps or next-update time.

**Postmortem:**
- [ ] All sections are present and complete.
- [ ] Root cause is distinguished from immediate cause.
- [ ] At least three action items with named owners and due dates.
- [ ] Impact assessment table is filled in.
- [ ] "What Went Well" and "What Could Be Improved" both have at least three items each.
- [ ] Blameless — no language that assigns fault to an individual.

---

## Evidence to Save

- `labs/evidence/incident-timeline.md`
- `labs/evidence/status-updates.md`
- `labs/evidence/postmortem-SYN-INC-001.md`

All three are required for Module 12.

---

## Cleanup

No infrastructure to clean up. Ensure all three documents are saved to your evidence directory.

---

## Production Translation

In a real incident:
- The timeline is built from a combination of monitoring alerts, chat logs, commit history, deployment logs, and ticket history.
- Status updates go to a status page (user-facing), an internal incident channel, and sometimes directly to key customers.
- The postmortem is reviewed by the whole team before being finalized — single-author postmortems miss perspectives from others who were involved.
- Action items are tracked in a project management system, not just in a document.
- Some organizations run postmortems within 24 hours for SEV-1 incidents and within 5 business days for SEV-2.
- The postmortem document is stored in a searchable repository so future teams can find similar incidents and learn from past responses.
