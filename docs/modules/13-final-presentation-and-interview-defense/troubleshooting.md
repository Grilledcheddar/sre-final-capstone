# Module 13 Troubleshooting: Final Presentation and Interview Defense

---

## Problem 1: "The Data Was Fake So I Can't Really Answer About the System"

**Symptom:** Interview answers begin with extended disclaimers: "Well, this was just a simulation, so I don't really have real experience with..." or "Since the data wasn't real, I can only say..." The answer never gets to what the learner actually did. The interviewer disengages.

**Cause:** The learner has conflated synthetic data with unskilled work. They interpret the simulation nature as meaning their analysis did not require real skill or produce real learning. As a result, they frame everything through the apology rather than through the work.

**Fix:**
1. Reframe the distinction clearly: the data was synthetic; the skills applied were real. The SLO math is the same calculation whether the service is real or fictional. The incident timeline structure is the same whether the alert fired on a real cluster or a synthetic one. The analytical reasoning is identical.
2. Practice an opening that states the simulation nature once and moves on: "This was a structured SRE simulation using synthetic OpsBridge data. I acted as on-call SRE and produced 18 operational artifacts. Let me walk you through what I found." That is 26 words. Say them once. Then stop apologizing and start describing.
3. Record yourself answering Q1 from the interview template. If the recording contains more than one disclaimer per answer, revise and re-record.

**Prevention:** Write your STAR answers without any disclaimers in the text. Practice them without disclaimers. If a disclaimer appears, treat it as a filler phrase (like "um" or "basically") and cut it.

---

## Problem 2: STAR Answers Run 8+ Minutes

**Symptom:** The interviewer visibly loses focus by the three-minute mark. Follow-up questions start coming before the answer is finished. The learner notices the interviewer glancing away.

**Cause:** The Situation and Task sections are too long. Common overexplanations: describing the entire platform architecture before getting to the incident, listing all 8 services when only 2 are relevant to the question, explaining the capstone curriculum structure before describing what you did.

**Fix:**
1. Time yourself reading your current STAR answer aloud. Note the word count of each section (Situation, Task, Action, Result).
2. Apply this rule: Situation + Task combined should be no more than 5 sentences. If it is longer, identify the sentences that are not necessary for the interviewer to understand what you did and cut them.
3. Move the first sentence of your current Situation to lead with the most relevant context, not the most complete context. "I was on-call for OpsBridge, an 8-service synthetic platform" is complete but slow. "I was on-call when the API gateway started returning 503 errors to 40% of users" leads with the problem.
4. Practice with a timer. Set it for 2 minutes 30 seconds. Stop when it goes off, regardless of where you are in the answer. Note how much you left out and whether the interviewer would have needed it.

**Prevention:** Write your STAR answers with a two-sentence limit on Situation and a one-sentence limit on Task. Force yourself to get to Action as quickly as possible. The Action is what the interviewer is evaluating.

---

## Problem 3: "What Would Break First?" Gets a Vague Answer

**Symptom:** The interviewer asks "What would break first if this were real?" and the learner responds with something like "probably the database or maybe the API, it's hard to say without more information." No specific service named, no reasoning given, no confidence in the answer.

**Cause:** The learner has not internalized the dependency map and blast-radius analysis from module 02. The answer exists in the artifact, but the learner did not review it before the interview and cannot recall the specific finding.

**Fix:**
1. Open `labs/evidence/02-dependency-map/` and review the dependency graph for opsbridge-db (SYN-SVC-004).
2. opsbridge-db has three direct dependents: opsbridge-api (SYN-SVC-001), opsbridge-auth (SYN-SVC-002), and opsbridge-worker (SYN-SVC-006). It runs as a single replica with no high-availability configuration and no automated failover. A database failure would cascade to all three dependents within seconds of the connection pool exhausting.
3. Practice the answer: "opsbridge-db would break first and would cause the most damage. It has no high-availability configuration, runs as a single replica, and three services depend on it directly. A database failure cascades to the API gateway, the authentication service, and the background worker simultaneously. That is the highest blast-radius failure mode in the platform."
4. Memorize the service ID, the failure mode, and the cascade path. This answer should take under 30 seconds.

**Prevention:** Before any interview, review your dependency map and answer this question out loud at least twice: "What would break first and why?" Treat it as a required warm-up.

---

## Problem 4: Resume Bullet Is Too Vague

**Symptom:** The learner's resume says "worked on SRE project" or "studied reliability engineering concepts." Neither differentiates them from any other candidate who lists SRE on their resume. Hiring managers skip over it.

**Cause:** The bullet was written to describe an activity rather than an outcome. "Worked on" and "studied" are activity verbs. They describe time spent, not skills demonstrated.

**Fix:**
1. Rewrite the bullet using the format: action verb + specific skill + measurable context.
2. Use an outcome verb: Produced, Designed, Identified, Documented, Analyzed, Implemented, Reviewed.
3. Add a specific skill: SLI/SLO specifications, error budget analysis, security risk classification, incident timeline documentation, dependency blast-radius analysis.
4. Add measurable context: for an 8-service synthetic platform, across a 30-day window, consuming 87 of 216 budget minutes, with a $943/month cost profile.

Example rewrites:
- "Worked on SRE project" → "Produced SLI/SLO specifications and 30-day error budget reviews for a synthetic multi-service platform; identified one SEV-2 incident consuming 40% of the monthly error budget."
- "Studied reliability engineering" → "Applied incident response, SLO measurement, security risk classification, and cost optimization frameworks to a structured 13-module SRE operations simulation."

**Prevention:** Write three draft bullets for each skill area (reliability, security, cost) and pick the most specific one. Never use the phrase "worked on" or "studied" in a resume bullet.

---

## Problem 5: Learner Freezes When Asked "Where Are Your Gaps?"

**Symptom:** The interviewer asks "Where do you have gaps in your knowledge or experience?" and the learner goes silent for several seconds, then says "I don't think I have any major gaps" or "I'm still learning everything." Neither answer is credible. The interviewer moves on with a lower assessment of the candidate.

**Cause:** The learner interpreted the question as a trap and tried to avoid it rather than answer it. They have not prepared an honest self-assessment. Alternatively, they are afraid that naming a gap will disqualify them.

**Fix:**
1. Write 2–3 specific gap statements in the gap acknowledgment section of `INTERVIEW_DEFENSE_TEMPLATE.md` before any interview.
2. Use this format: "I have not [specific experience]. In a real environment, I would [specific step to close the gap]."
3. Good gap statements for this capstone:
   - "I have not operated a production Kubernetes cluster. I understand the manifest structure, rollout mechanics, and readiness probe configuration from the simulation, but I have not run these against live infrastructure with real traffic."
   - "I have not used a production secrets management system such as HashiCorp Vault or AWS Secrets Manager directly. I understand the concepts of rotation, access control, and audit logging from the security review work, but not the operational experience of configuring these tools."
   - "I have not been on a real on-call rotation. I have practiced the reasoning and documentation for incident response in a simulation, but the time pressure of a real production incident is different from a structured exercise."
4. Practice saying these aloud. They should take 20–30 seconds each, sound confident, and end with the forward-looking step.

**Prevention:** Add a "gaps" section to your interview preparation notes for every position you apply to. Tailor the gaps to the role: if the job description emphasizes Terraform experience and you have none, that is a gap to name.
