# Module 09 Quiz: Incident Response Drill

Answer every question. For short-answer questions, write 2–4 sentences. For scenario questions, be specific — reference SYN-INC-001, named responders, or exact timestamps where applicable.

---

**Question 1.**
What is MTTD, and how is it different from MTTR?

A. MTTD is the time between mitigation and resolution; MTTR is the time between detection and acknowledgment.
B. MTTD is the time from incident start to first detection; MTTR is the time from incident start to full resolution.
C. MTTD is the mean time between deployments; MTTR is the time to restore a database.
D. MTTD and MTTR measure the same thing using different formulas.

---

**Question 2.**
In SYN-INC-001, the alert `SYN-SVC-002_HighErrorRate` fired at 14:22 UTC and was acknowledged by `sre_oncall` at 14:25 UTC. What is the MTTD for this incident?

A. 22 minutes
B. 2 minutes
C. 3 minutes
D. 47 minutes

---

**Question 3.**
Using the OpsBridge severity framework, which of the following best describes a SEV-2 incident?

A. Complete service unavailability affecting all users with no workaround.
B. Significant service degradation affecting many users with no complete workaround available.
C. Minor issue affecting a small subset of users with a readily available workaround.
D. A planned maintenance window during which service is intentionally reduced.

---

**Question 4.**
What is the difference between mitigation and resolution in an incident?

A. Mitigation fixes the root cause; resolution stops the immediate harm.
B. Mitigation and resolution are synonyms that describe the same phase.
C. Mitigation stops the harm without fixing the root cause; resolution fixes the root cause to prevent recurrence.
D. Mitigation applies only to SEV-1 incidents; resolution applies to SEV-2 and lower.

---

**Question 5.**
For SYN-INC-001, which action was the mitigation and which was the resolution?

A. Mitigation: rolling back to `opsbridge-api:v2.0.9`; Resolution: deploying `opsbridge-api:v2.1.1` with the readiness probe fix.
B. Mitigation: deploying `opsbridge-api:v2.1.1`; Resolution: rolling back to `opsbridge-api:v2.0.9`.
C. Mitigation: filing the support ticket from `user_alpha`; Resolution: closing the incident at 15:10 UTC.
D. Mitigation: assigning SEV-2; Resolution: escalating to `platform_lead`.

---

**Question 6.**
What makes a postmortem "blameless"?

A. The postmortem is written by someone who was not involved in the incident.
B. The postmortem focuses on systemic causes — processes, tooling, configuration — rather than attributing fault to individuals.
C. The postmortem does not include a timeline or root cause analysis.
D. The postmortem is kept confidential and not shared with the team.

---

**Question 7.**
Which of the following is a correctly written action item from the SYN-INC-001 postmortem?

A. "Be more careful when deploying changes to production."
B. "Improve the deployment process for opsbridge-api."
C. "Add readiness probe validation to the `opsbridge-api` CI/CD pipeline so that deployments without a probe are blocked before reaching production. Owner: `platform_lead`. Due: 7 days."
D. "Ensure the readiness probe issue does not happen again by reviewing all deployments."

---

**Question 8.**
A status update written at 14:45 UTC for SYN-INC-001 should include which of the following?

A. A detailed root cause analysis explaining every step of the causal chain.
B. The current state of the rollback, the error rate trend, and the estimated time to resolution.
C. A list of all prior incidents that involved SYN-SVC-002 over the past 12 months.
D. A recommendation for whether to escalate to SEV-1.

---

**Question 9.**
`sre_oncall` has been investigating SYN-INC-001 for 12 minutes with no root cause identified. The error rate is holding steady at 40%. According to the escalation guidance in the Module 09 lesson, what should `sre_oncall` do?

A. Continue investigating independently — 12 minutes is too short to escalate.
B. Close the incident and re-open it when more information is available.
C. Escalate to `platform_lead`, who has deeper knowledge of the deployment pipeline and can assist with root cause identification.
D. Downgrade the severity to SEV-3 to reduce stakeholder pressure and allow more investigation time.

---

**Question 10.**
After SYN-INC-001 was resolved, what three changes were documented as action items in the postmortem?

A. Rewrite the entire deployment pipeline; hire a new SRE; migrate to a different container platform.
B. Add CI/CD manifest validation for readiness probes; configure automated rollback for SYN-SVC-002; update the change checklist to require readiness probe sign-off.
C. Increase alert sensitivity; reduce deployment frequency to once per week; delete the v2.1.0 container image.
D. Escalate the incident to SEV-1 retroactively; notify all users who experienced 503 errors; schedule a second postmortem.

---

## Answer Key

**Q1: B** — MTTD (Mean Time to Detect) measures how long it takes for a team to detect that an incident is occurring, starting from when it began. MTTR (Mean Time to Resolve) measures how long from incident start to full resolution. They are not the same: detection happens first, resolution happens last.

**Q2: C** — MTTD is measured from alert fire time (14:22 UTC) to acknowledgment (14:25 UTC) = 3 minutes. The 47-minute figure is the total incident duration, not MTTD. The 22-minute figure is not a real metric for this incident. The 2-minute figure conflates the alert-to-incident-start gap, which is a pre-detection artifact, not MTTD.

**Q3: B** — SEV-2 is significant degradation affecting many users without a complete workaround. Option A describes SEV-1 (complete unavailability). Option C describes SEV-3 or SEV-4 (minor impact with workaround). Option D describes a maintenance window, which is not an incident.

**Q4: C** — Mitigation stops harm (rolls back, fails over, restores service to acceptable state) without necessarily identifying or fixing the underlying cause. Resolution addresses the root cause to prevent recurrence. Confusing these phases leads to teams spending time debugging root cause while users are still impacted.

**Q5: A** — The rollback to `opsbridge-api:v2.0.9` was the mitigation: it stopped the 503 errors without explaining why they happened. The deployment of `opsbridge-api:v2.1.1` with the readiness probe fix was the resolution: it fixed the systemic condition (absent readiness probe) that caused the incident and allowed the service to move forward safely.

**Q6: B** — Blameless means the postmortem's causal analysis focuses on systemic factors rather than naming individuals as responsible for the failure. Humans operate within systems, and the goal is to improve the system so the same class of error cannot recur. A postmortem written by an outsider (A) is not the definition of blameless. Removing the timeline (C) would make the postmortem incomplete. Keeping it confidential (D) defeats the purpose of the postmortem as an organizational learning tool.

**Q7: C** — Option C is specific (names the pipeline, names the enforcement mechanism), assigned (owner: `platform_lead`), and time-bound (due: 7 days). Options A and B are vague directives without specificity. Option D is a vague instruction with no owner, deadline, or measurable outcome.

**Q8: B** — A status update at 14:45 UTC — while the rollback is in progress — should communicate what is happening right now: the mitigation action underway, the error rate trend, and an estimate of when users will be restored to full service. A detailed root cause analysis (A) belongs in the postmortem, not a real-time status update. Listing past incidents (C) is not relevant to a status update. Severity escalation decisions (D) should be addressed separately and are not a standard element of a status update.

**Q9: C** — The Module 09 lesson states that escalation is appropriate when the team has been investigating for longer than the escalation threshold (often 15–30 minutes for SEV-2) or when domain expertise is needed. At 12 minutes with 40% error rate still active, `sre_oncall` is close to that threshold. `platform_lead` has direct knowledge of the deployment pipeline. Escalating at 12 minutes is proactive and appropriate. Continuing alone (A) may waste time. Closing the incident (B) is wrong — the error rate is still elevated. Downgrading severity (D) is never done to reduce investigative pressure.

**Q10: B** — The three postmortem action items for SYN-INC-001 are: (1) add readiness probe validation to the CI/CD pipeline so manifests without probes are blocked before production; (2) configure automated rollback for SYN-SVC-002 when error rate exceeds threshold after a new deployment; (3) update the change approval checklist to require explicit readiness probe sign-off. Options A, C, and D describe actions that either did not occur, are disproportionate to the incident, or misrepresent the postmortem content.
