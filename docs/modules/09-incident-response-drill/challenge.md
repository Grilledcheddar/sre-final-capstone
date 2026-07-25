# Module 09 Challenges: Incident Response Drill

Work through each challenge in order. Each level builds on the previous one. Use `labs/sample-data/incidents.csv`, `labs/sample-data/tickets.csv`, and `labs/sample-data/chat-transcript.md` as your primary source data.

---

## Beginner Challenge

**Prompt:**

It is 14:30 UTC on 2026-05-22. You are `sre_oncall`. SYN-INC-001 has just been declared. You have confirmed that SYN-SVC-002 (the API Gateway at `api.opsbridge.example.test`) is returning 503 errors to approximately 40% of requests. You have not yet identified the cause.

Using the information available at 14:30 UTC — the alert data from `incidents.csv`, the support ticket filed by `user_alpha`, and the triage notes from `chat-transcript.md` — write the **initial status update** for SYN-INC-001.

Your status update must include:

1. What happened (observed symptom, affected service, error percentage).
2. Who is investigating (named responder).
3. Current impact on users (which users, what they are experiencing).
4. What actions are currently underway.
5. The time of the next scheduled update.

Write two versions:
- **Technical version**: for `sre_oncall`, `platform_lead`, and the internal incident channel.
- **Plain-language version**: for `user_alpha` and general stakeholders who do not read logs.

Each version should be 5–8 sentences. No placeholders. Use 14:30 UTC as the timestamp.

---

## Intermediate Challenge

**Prompt:**

Reconstruct the complete incident timeline for SYN-INC-001 in a table format. Use all three source files (`incidents.csv`, `tickets.csv`, `chat-transcript.md`) to identify every timestamped event.

Your table must use this format:

| Timestamp (UTC) | Actor | Action | Source |
|-----------------|-------|--------|--------|

**Required events to include:**

- Deployment of `opsbridge-api:v2.1.0` (the deployment that caused the incident)
- First 503 errors appearing in logs
- Alert `SYN-SVC-002_HighErrorRate` firing
- Alert acknowledged by `sre_oncall`
- Support ticket filed by `user_alpha`
- `sre_oncall` confirms 40% error rate and assigns SEV-2
- `sre_oncall` reviews recent deployments
- `sre_oncall` escalates to `platform_lead`
- `platform_lead` identifies missing readiness probe
- Rollback decision made
- Rollback initiated (`kubectl rollout undo`)
- Rollback completed; error rate declining
- Error rate returns to baseline
- Root cause analysis begins
- Incident formally closed
- `opsbridge-api:v2.1.1` deployed with readiness probe fix

After completing the table, answer these three questions in a short paragraph each:

1. **Detection gap**: What is the time between the first 503 errors and the alert firing? What is the time between the alert firing and `sre_oncall` acknowledging it? What caused the detection gap?
2. **Decision point**: At what timestamp did the team move from triage to mitigation? What information triggered that decision?
3. **Resolution gap**: What is the difference between when mitigation was achieved (error rate returned to baseline) and when the incident was formally closed? Why does this gap exist?

---

## Advanced Challenge

**Prompt:**

Write the complete blameless postmortem for SYN-INC-001. Your postmortem must conform to the format specified in the Module 09 lesson and lab. It must be portfolio-quality — written as if it will be reviewed by a senior SRE or engineering manager.

**Required sections:**

1. **Incident Summary** — one paragraph that stands alone as a complete summary.
2. **Timeline** — the full table from the Intermediate Challenge (or a corrected version).
3. **Root Cause Analysis** — including:
   - Immediate cause (what directly caused 503 errors)
   - Root cause (what systemic condition allowed this to happen)
   - Contributing factors (at least three)
   - 5 Whys analysis (5 sequential Why questions with answers, ending at a systemic cause)
4. **Impact Assessment** — filled-in table with duration, services, error percentage, budget consumed, support tickets.
5. **Detection Analysis** — explain how the incident was detected, the 3-minute gap between incident start and alert, and what would shorten or lengthen that gap in the future.
6. **Response Analysis** — at least three items each for "What Went Well" and "What Could Be Improved."
7. **Action Items** — exactly three action items in the standard table format. Each action item must have: a specific description, a named owner (`sre_oncall` or `platform_lead`), a due date (number of days from incident date), and an expected outcome.
8. **Lessons Learned** — one blameless paragraph.

**5 Whys Requirement:**

The 5 Whys analysis must trace the causal chain from the symptom (503 errors) back to the systemic root cause (deployment process did not validate readiness probe presence). Each "Why" must be answerable from the incident data — do not invent causes that are not supported by the scenario.

Your postmortem will be evaluated against these criteria:
- Is it blameless? (No language that names an individual as responsible for the failure.)
- Is the root cause specific? ("Missing readiness probe" is specific. "Deployment error" is not.)
- Are the action items concrete, assigned, and time-bound?
- Is the timeline internally consistent with `incidents.csv` and `chat-transcript.md`?

---

## Stretch Challenge

**Prompt:**

After the postmortem for SYN-INC-001 is circulated, a debate arises on the team. SYN-INC-001 was classified as **SEV-2** at the time of the incident. Two team members disagree about whether this was the correct classification.

**Team member A** argues the incident was correctly classified as SEV-2.
**Team member B** argues the incident should have been escalated to SEV-1.

Your task is to write both arguments, then reach a final justified conclusion.

**Part 1 — Make the case for SEV-2 (the original classification):**

Using the OpsBridge severity framework from the Module 09 lesson:
- Reference the specific SEV-2 criteria and explain how SYN-INC-001 meets them.
- Address the fact that 60% of requests were still succeeding.
- Address the 47-minute duration and explain why duration alone does not determine severity.
- Explain what would need to be true for the incident to be SEV-1 instead.

**Part 2 — Make the case for SEV-1:**

- Identify which SEV-1 criteria might apply to an incident with 40% error rate on the primary API endpoint.
- Consider: `api.opsbridge.example.test` is the primary entry point for all OpsBridge users. If 40% of API requests fail, which user journeys are completely broken?
- Consider: Is 40% of requests a "significant service degradation" or a "significant availability loss"? Where does OpsBridge's threshold lie?
- Consider: Does the duration of 47 minutes strengthen the SEV-1 argument?

**Part 3 — Final classification and justification:**

State your final position: was SEV-2 correct, or should it have been SEV-1?

Your justification must:
- Reference the specific information that was available to `sre_oncall` at the time of classification (14:30 UTC — not information learned later).
- Explain what additional information, if known at 14:30 UTC, would have changed the classification.
- Explain what the practical consequence of the classification was (SEV-2 vs SEV-1 changes escalation requirements and update cadence).

Write 150–250 words for each part.
