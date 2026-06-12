# Style Guide: Writing Standards for OpsBridge Evidence Artifacts

This guide defines the writing standards for all evidence artifacts produced in the SRE Final Capstone. Follow these standards consistently across all 18 evidence files. Inconsistent style is a quality indicator that reviewers notice.

---

## How to Write Runbooks

A runbook is a step-by-step operational procedure. It is written for an engineer who needs to execute a task under time pressure, possibly at 2am, possibly for the first time. Every word must earn its place.

**Format requirements:**

- Use a numbered list for all steps. Never use bullets for procedural steps.
- Write each step as an imperative sentence. Begin with a verb. "Verify", "Run", "Confirm", "Check", "Navigate", "Escalate."
- Assign an owner to each step where ownership matters. Format: `[Step owner: on-call SRE]` or `[Step owner: database administrator]`
- Include the exact command or action required, formatted in a code block where applicable.
- Include the expected output or state after each step.
- Include a "what to do if this fails" note for any step that commonly fails.
- Use inline alerts for critical warnings: `WARNING:` followed by the warning text.

**Structure:**

```
# Runbook: [Title]

**Service:** [service name and ID]
**Trigger:** [what condition triggers use of this runbook]
**Owner:** [primary responsible role]
**Last Reviewed:** [date]
**Escalation Path:** [who to call if this runbook does not resolve the issue]

## Prerequisites
[List anything that must be true before starting: access required, tools required, notifications required]

## Steps

1. [Imperative action.] [Step owner: role]
   ```
   [command if applicable]
   ```
   Expected result: [what you should see]
   If this fails: [what to do next]

2. ...

## Rollback
[How to reverse this procedure if it makes things worse]

## Escalation
[When to stop and escalate, and to whom]
```

**Prohibited in runbooks:**

- Narrative paragraphs in the steps section
- "You should" or "you might want to" — these are not imperative
- Unexplained acronyms or service names not defined earlier in the runbook
- Missing owner assignments for steps that require specific access or expertise

---

## How to Write Incident Timelines

An incident timeline is a factual, chronological record of what happened. It is not analysis. It is not explanation. It is observation, recorded precisely.

**Format requirements:**

- Every entry must include a timestamp in ISO 8601 format: `YYYY-MM-DDTHH:MM:SSZ` for UTC, or `YYYY-MM-DDTHH:MM:SS+HH:MM` for other zones. Be consistent — use one time zone throughout.
- Every entry must describe a specific, observable event. Not "things got worse" but "alert `ALERT-20240314-0212` fired for SYN-SVC-002 with condition: p95 latency > 800ms for 5m."
- Use past tense throughout.
- Do not include opinion or analysis in the timeline. Save that for the postmortem.
- Include the actor who performed each action, identified by role (not name): `[On-call SRE]`, `[Incident commander]`, `[Database administrator]`.

**Structure:**

```
# Incident Timeline: [Incident ID]

**Incident:** [short description]
**Start:** [ISO 8601 timestamp of first observable symptom]
**Detection:** [ISO 8601 timestamp of first alert or human detection]
**Declaration:** [ISO 8601 timestamp when incident was formally declared]
**Mitigation:** [ISO 8601 timestamp when user impact was reduced or ended]
**Resolution:** [ISO 8601 timestamp when full service was restored]
**Duration:** [total time from Start to Resolution]

## Timeline

| Timestamp | Event | Actor |
|-----------|-------|-------|
| 2024-03-14T02:07:44Z | [Event description] | [Role] |
| 2024-03-14T02:09:11Z | [Event description] | [Role] |
| ...       | ...   | ...   |
```

**Common errors to avoid:**

- Approximate timestamps: "around 2am" is not acceptable. If you do not know the precise time, use the closest logged event time and note it as approximate.
- Missing detection-to-declaration gap: This is often where delayed response is visible. Do not elide it.
- Conflating mitigation and resolution: Mitigation means user impact reduced but the root cause is not fixed. Resolution means the cause is addressed. These are often different times.
- Including analysis in the timeline: "This was likely caused by..." belongs in the postmortem, not the timeline.

---

## How to Write Postmortems

A postmortem is a structured learning document. Its purpose is to understand what happened and why, in enough detail that the contributing conditions can be addressed before the next occurrence. It is not a report of wrongdoing. It is not a search for the person who caused the incident.

**Blameless principle:** Every postmortem in this capstone must be blameless. This means:
- Do not use language that attributes a failure to an individual's personal failing, carelessness, or error
- Instead, ask what conditions existed that made it easy for the error to occur and hard to catch
- Engineers who make mistakes do so because of system conditions: inadequate tooling, missing safeguards, incomplete documentation, high cognitive load, unclear processes
- The postmortem addresses those conditions, not the individual

**Structure:**

```
# Postmortem: [Incident ID] — [Short Title]

**Date of Incident:** [date]
**Severity:** [P1/P2/P3/P4]
**Duration:** [from detection to resolution]
**Impact:** [what users or services were affected and how]
**Prepared by:** [role, not name]
**Review Date:** [date this postmortem was reviewed by the team]

## Summary
[2-4 sentence non-technical summary of what happened, suitable for a non-technical reader]

## Impact
[Specific, quantified description of user impact: what was unavailable, for how long, how many users affected, any data implications]

## Timeline
[Reference to the incident timeline artifact, or include key events in abbreviated form]

## Root Cause
[The primary condition that made the failure possible. Written in system terms: "The absence of [safeguard] meant that [condition] could reach [state] without triggering [detection]."]

## Contributing Factors
[A numbered list of system conditions that contributed to the failure or made recovery harder. Each factor is a condition, not a person.]

1. [Condition description and why it existed]
2. ...

## What Went Well
[Things that worked as intended during the incident response. Be specific.]

## What Did Not Go Well
[Things that made the incident worse or recovery harder. Be specific and blameless.]

## Action Items

| Item | Owner Role | Due | Status |
|------|------------|-----|--------|
| [Action description] | [Role] | [Date] | Open |

## Lessons Learned
[2-3 paragraphs reflecting on what this incident reveals about the system and the process]
```

**Prohibited language in postmortems:**

- "User error" as a root cause
- "Should have known better"
- Personal names in any accountability context
- "Human error" without specifying the system condition that made the error possible
- Passive voice used to obscure what happened: "mistakes were made"

---

## How to Write Decision Records

A decision record documents a significant operational or architectural decision: why it was made, what alternatives were considered, and what risks were accepted.

**When to write a decision record:** When your remediation roadmap, SLO spec, or architecture review includes a recommendation that involves a meaningful tradeoff, write a decision record for it.

**Structure:**

```
# Decision Record: [Short Title]

**Date:** [ISO 8601 date]
**Status:** Proposed | Accepted | Superseded
**Context:** [What situation or problem prompted this decision? What constraints existed?]

## Options Considered

### Option A: [Name]
Description: [What this option entails]
Pros: [Why this option is attractive]
Cons: [Why this option is problematic or risky]

### Option B: [Name]
...

## Decision
[Which option was selected and why]

## Rationale
[The reasoning that led from the context and options to this decision. Include any external factors, constraints, or principles that influenced the choice.]

## Risks Accepted
[What could go wrong with this decision and what mitigations are in place]

## Review Trigger
[What circumstances would prompt revisiting this decision]
```

---

## How to Write Executive Summaries

An executive summary is for a reader who will not read the underlying reports. It must be self-contained, accurate, and readable without technical background. It is the first thing stakeholders see and the document they may be asked about in a board meeting.

**Structural principle:** Top-line finding first. Do not build to a conclusion. State the most important thing in the first paragraph.

**Format requirements:**

- Maximum one page (approximately 400-600 words)
- No jargon without immediate plain-language definition in parentheses
- Every claim must be supportable by the underlying evidence (even if the source document is not cited in the summary)
- Use concrete language: not "availability was poor" but "the platform was unavailable to operations engineers for approximately 4.3 hours during the assessment period"
- End with a clear, prioritized recommendation or call to action

**Structure:**

```
# Executive Summary: OpsBridge Platform Assessment

**Assessment Period:** [date range]
**Prepared for:** [audience role]
**Prepared by:** [role, not name]
**Date:** [date]

## Overall Assessment
[1-2 sentences: the most important finding in plain language]

## Key Findings
[3-5 bullet points. Each bullet: one finding, written in plain language, with the implication stated]

## Reliability Posture
[1 paragraph: how reliable is the platform, expressed in terms a non-technical reader can understand]

## Security Posture
[1 paragraph: what security risks were identified and how serious they are]

## Top Recommended Actions
[Numbered list of 3-5 actions, prioritized, with brief rationale for each]

## Supporting Detail
[Reference to the full evidence packet for readers who want depth]
```

**Prohibited in executive summaries:**

- Acronyms without definition (SLO, IAM, p95 must be spelled out on first use)
- Percentage-only statements without context ("99.2% available" — available to whom? For what?)
- Findings with no recommended action
- Technical details that require prior context to interpret

---

## How to Write SLO Specs

An SLO specification is a formal definition of a reliability target. It must be precise enough that a new engineer could implement the measurement and alerting without additional explanation.

**Required components for every SLO:**

1. **Critical User Journey (CUJ):** The specific user action this SLO protects. Written from the user's perspective. "A user can log in to OpsBridge within two seconds."

2. **SLI Definition:** What is measured, how it is measured, and how good events are distinguished from bad events. Include the data source (which metric, which log, which endpoint).

3. **SLO Target:** The numeric threshold and window. "99.5% of login requests complete within 2 seconds, measured over a rolling 28-day window."

4. **Error Budget:** The allowed amount of failure derived from the target. "0.5% failure rate over 28 days = 201.6 minutes of allowable downtime."

5. **Alerting Thresholds:** The burn rate or budget consumption level that triggers an alert. Include both a fast-burn (pager) and slow-burn (ticket) threshold.

6. **Review Cycle:** How often the SLO target is reviewed and by whom.

**Structure:**

```
# SLO Specification: [CUJ Name]

**Service:** [SYN-SVC-ID]
**Version:** 1.0
**Effective Date:** [date]

## Critical User Journey
[1 sentence from the user's perspective]

## SLI Definition
- **What is measured:** [description]
- **Data source:** [metric name, endpoint, log field]
- **Good event definition:** [what makes an event "good"]
- **Bad event definition:** [what makes an event "bad"]
- **Measurement window:** [rolling 28 days or calendar month]

## SLO Target
[Target percentage] of [events] must be [good event definition] over [window].

## Error Budget
- **Allowed failure rate:** [1 - target, as percentage]
- **Allowed failure events per window:** [calculated]
- **Allowed downtime equivalent:** [calculated in minutes/hours]

## Alerting

| Threshold | Burn Rate | Lookback | Severity | Action |
|-----------|-----------|----------|----------|--------|
| Fast burn | [X]x | [1h] | Page | Wake on-call |
| Slow burn | [Y]x | [6h] | Ticket | Create tracking ticket |

## Review Cycle
[Who reviews this SLO, how often, and what triggers an early review]
```

---

## Evidence Formatting Standards

**File format:** All evidence artifacts are Markdown (`.md`). Use standard Markdown formatting. Do not use HTML except for tables that cannot be expressed in Markdown.

**Headings:** Use `#` for the document title, `##` for major sections, `###` for subsections. Do not skip levels.

**Tables:** Use Markdown tables for structured data. Every table must have a header row. Align columns for readability.

**Code blocks:** All commands, log lines, configuration excerpts, and metric values must appear in code blocks using triple backticks. Specify the language where applicable.

**Emphasis:** Use `**bold**` for key terms on first introduction and for critical warnings. Use `*italic*` for document titles and for emphasis in prose. Do not use ALL CAPS for emphasis.

**Lists:** Use numbered lists for procedures and prioritized items. Use bullet lists for non-ordered collections. Do not mix list types within a single context.

**Timestamps:** All timestamps in evidence artifacts must be ISO 8601 format. Specify the time zone. Use UTC unless there is a specific reason to use another zone, and document that reason.

**Service references:** Always use the synthetic service ID (SYN-SVC-001 through SYN-SVC-008) alongside the service name on first use in each document. Subsequent uses may use the ID alone.

---

## What Counts as Weak Evidence vs Strong Evidence

**Weak evidence:**
- General statements about how systems typically behave
- Assertions without cited data: "The API has a performance problem"
- Paraphrases of the module description without reference to specific data
- Conclusions that could have been written before looking at the data
- Vague severity: "This is somewhat concerning"

**Strong evidence:**
- Specific data citations: service ID, metric name, value, timestamp
- Reasoning that connects observation to conclusion
- Quantified impact: number of affected users, duration, error count
- Comparison to a defined threshold: "This exceeds the SLO target of X by Y%"
- Explicit statement of what the evidence does and does not support

Strong evidence reads like a technical statement that could be challenged and defended. Weak evidence reads like an opinion that cannot be verified.

---

## Synthetic Data Usage Rules

- All evidence artifacts must reference only synthetic identifiers from the reference architecture
- Do not invent new service IDs, zone IDs, or user IDs that do not appear in the synthetic data
- Do not import data from external sources into evidence artifacts
- Metric values, timestamps, and event data must come from the synthetic data files in `data/`
- If you perform a calculation (e.g., error budget math), show the inputs, the formula, and the result
- Mark all assumptions clearly with the label "Assumption:" when they are not directly supported by the synthetic data

---

## Prohibited Content

The following must never appear in any evidence artifact:

**Real credentials and secrets:** No passwords, tokens, API keys, SSH private keys, connection strings with embedded credentials, or any other authentication material — real or invented in a realistic format.

**Real cloud IDs:** No real AWS account IDs, GCP project IDs, Azure subscription IDs, or any real cloud resource ARNs or identifiers.

**Real employee names:** No personal names of real people in any operational context. Use role labels: `[On-call SRE]`, `[Incident commander]`, `[Database administrator]`.

**Real customer data:** No names, email addresses, IP addresses, or records that represent real people or organizations.

**AI attribution:** Do not include text that identifies the artifact as AI-generated. Evidence artifacts must represent the learner's own work and professional voice.

**Placeholder text:** No "TODO", "TBD", "Insert content here", "Lorem ipsum", or any placeholder indicating incomplete work.

**External URLs as evidence:** Do not cite external websites, documentation pages, or articles as supporting evidence for findings. Evidence must come from the synthetic data in this repository.
