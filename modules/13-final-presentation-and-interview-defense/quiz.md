# Module 13 Quiz: Final Presentation and Interview Defense

Answer all questions. Check your answers against the answer key at the end.

---

**Question 1.** What does STAR stand for, and what does each component contain? (short answer)

---

**Question 2.** True or False: You should never say "I don't know" in a technical interview.

---

**Question 3.** A recruiter asks "what did you actually build?" about your simulation project. Which is the best response?

- a) "Nothing, it was fake data."
- b) "I built a full operations platform."
- c) "I completed a structured simulation applying real SRE skills to synthetic data — I produced 18 analytical artifacts including incident timelines, SLO specs, and security risk registers."
- d) "I worked with cloud infrastructure and Kubernetes."

---

**Question 4.** What is the difference between a resume bullet that says "studied SRE concepts" and one that says "produced SLI/SLO specifications and error budget reviews for a synthetic multi-service platform"? (short answer)

---

**Question 5.** In a STAR answer about SYN-INC-001, what belongs in the "Action" section?

- a) The fact that there was an incident
- b) The fact that you were the on-call SRE
- c) The specific steps you took: acknowledged the alert, investigated pod logs, identified the root cause, executed the rollback
- d) The fact that services recovered

---

**Question 6.** Why should you state that OpsBridge data is synthetic when presenting this capstone in an interview? (short answer)

---

**Question 7.** What is one resume bullet appropriate for an observability-focused SRE role? (short answer — write a bullet, do not just describe one)

---

**Question 8.** An interviewer says: "We use AWS, not the synthetic cloud in your project. How does your experience apply?" What is the best answer strategy? (short answer)

---

**Question 9.** Which of these demonstrates stronger interview preparation?

- a) Memorizing all 18 artifact names
- b) Being able to explain the reasoning behind 3 key decisions you made in the capstone
- c) Having GLOSSARY.md open during the interview
- d) Describing every module in order from 00 to 13

---

**Question 10.** What is the purpose of the Stretch Challenge in this module? (short answer)

---

---

# Answer Key

---

**Question 1 — Answer:**

STAR stands for Situation, Task, Action, Result.

- **Situation**: the context in which the event occurred — who you were, what the system was, what was happening.
- **Task**: what you were specifically responsible for during this situation — your role and your objective.
- **Action**: the specific steps you personally took to address the task — what you did, in what order, and why.
- **Result**: the outcome — what changed, what was measured, what was learned, what follow-up action resulted.

The Action section should take the most time and contain the most specific detail. The Situation and Task sections should each be 1–2 sentences.

---

**Question 2 — Answer: False**

You should say "I don't know" when you don't know something — but you must follow it immediately with "here is how I would find out." For example: "I have not encountered that specific failure mode, but I would start by checking the upstream service logs for error patterns and comparing the request trace against a known-good baseline." This response is honest, demonstrates good investigation instincts, and does not attempt to bluff past a knowledge gap. Interviewers routinely ask questions at the edge of a candidate's knowledge specifically to see whether the candidate will overclaim or handle uncertainty professionally.

---

**Question 3 — Answer: c**

Option c is correct because it is specific, honest, and demonstrates real skills without overclaiming. It names the artifact types (incident timelines, SLO specs, security risk registers) and the count (18), which gives the interviewer something concrete to follow up on.

Option a frames the work as valueless before the interview has begun. Option b is inaccurate — the capstone did not involve building a production platform. Option d is vague and could describe almost any engineering background without differentiating you.

---

**Question 4 — Answer:**

The second bullet is specific and outcome-oriented. It names what was produced (SLI/SLO specifications, error budget reviews), names the context (a synthetic multi-service platform), and implies a skill application (understanding what SLOs are and how to write them, understanding how error budgets work). A hiring manager reading it can form a concrete picture of what you did.

The first bullet names only a learning activity with no output and no context. It tells the reader you spent time on the subject, but not what you can do with that time. Resume bullets should describe what you produced or accomplished, not what you studied.

---

**Question 5 — Answer: c**

The Action section contains the specific steps you personally took: acknowledging the alert, checking pod logs, identifying the missing readiness probe as the root cause, and executing the rollback to v2.3.9. These are actions — things you decided to do and did.

Option a (the fact that there was an incident) belongs in Situation. Option b (your on-call role) belongs in Task. Option d (the service recovering) belongs in Result. The most common STAR mistake is putting facts about the situation or outcome inside the Action section, which makes the answer feel passive — as if things happened to you rather than because of your decisions.

---

**Question 6 — Answer:**

Stating the synthetic nature is a matter of honesty and accuracy. Interviewers will probe with follow-up questions, and if you implied the data was real, you will be caught in an inconsistency when a follow-up question ("what region were you running in?", "how was alerting set up?") does not match the answer they expect. Stating it once, briefly, removes that risk and allows you to speak confidently for the rest of the interview. It does not diminish the skill demonstration — the analytical frameworks, the documentation quality, and the reasoning shown in the artifacts are the same regardless of whether the underlying data was synthetic or live.

---

**Question 7 — Answer (example):**

"Audited log, metric, and alert coverage for an 8-service synthetic platform; identified 4 observability gaps and produced a prioritized remediation plan with service-level recommendations."

Other valid answers follow the format: verb + specific skill + measurable context. The bullet must be specific about what you did (not "worked on observability") and include at least one number or specific outcome.

---

**Question 8 — Answer:**

The best strategy is to name the transferable principles explicitly and then offer to discuss AWS-specific equivalents. SLO math (target percentage, window, budget minutes) is the same calculation whether you are using AWS CloudWatch, GCP Cloud Monitoring, or Datadog — only the interface differs. Security risk classification (likelihood, impact, score, owner, target date) is stack-agnostic. Incident response structure (detect, acknowledge, investigate, mitigate, document) is universal. After establishing that the skills transfer, offer to discuss the AWS equivalents of what you covered: CloudWatch alarms instead of Prometheus alerts, IAM roles and policies instead of generic permission concepts, RDS Multi-AZ instead of high-availability database configuration.

---

**Question 9 — Answer: b**

Being able to explain the reasoning behind 3 key decisions demonstrates that you understand the work you did, not just the labels for it. An interviewer who asks "why did you choose to rollback instead of patching forward?" does not want to know that rollback exists as a concept — they want to know why you applied it in this specific situation. That reasoning comes from having engaged analytically with the work, not from memorizing artifact names or module numbers.

Option a (memorizing artifact names) is surface-level preparation that collapses under the first "why?" question. Option c (having notes open during the interview) may be acceptable in some formats, but relying on them signals that you cannot speak to the work without prompting. Option d (describing every module in order) is a data dump that does not answer the interviewer's question.

---

**Question 10 — Answer:**

The Stretch Challenge prepares you for the honest, hard questions that reveal depth: what you would change, where your gaps are, and how you would handle real production constraints that the simulation did not cover. These questions are specifically designed to find the edge of your knowledge and your self-awareness. A candidate who can say "my gap is that I have not operated a production Kubernetes cluster — I understand the concepts and the manifest structure, but I have not run these commands against live infrastructure" is demonstrating more professional maturity than one who claims to have no gaps. The Stretch Challenge trains you to reach that edge confidently rather than defensively.
