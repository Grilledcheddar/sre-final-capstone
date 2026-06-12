# Interview Defense Template

---

## Introduction: The STAR Format

STAR is a structured format for answering behavioral and situational interview questions. Use it for every practice question in this template.

| Component | What It Contains | Target Length |
|---|---|---|
| **Situation** | The context — who you were, what the system was, what was happening | 1–2 sentences |
| **Task** | What you were specifically responsible for — your role and your objective | 1 sentence |
| **Action** | The specific steps you personally took — what you did, in what order, and why | 4–8 sentences; this is the most important section |
| **Result** | The outcome — what changed, what was measured, what was learned, what follow-up action resulted | 2–3 sentences |

**Total target length per answer:** 150–300 words. At a comfortable speaking pace, this is approximately 1.5–2.5 minutes.

**Before writing:** re-read the relevant artifacts from `labs/evidence/` for each question. Your answers must reference specific OpsBridge data, not vague descriptions.

**On synthetic data:** State once in your introduction that the environment was a structured simulation. Then focus entirely on what you did analytically. Do not repeat the disclaimer in every answer.

---

## Practice Question 1: Incident Response

**Question:** "Walk me through a time you had to respond to an incident."

*Relevant artifacts: `labs/evidence/10-incident-timeline/`, `labs/evidence/12-postmortem/`*

**Situation:**

*(Who were you? What was the system? What was happening?)*

**Task:**

*(What were you specifically responsible for during this situation?)*

**Action:**

*(What specific steps did you take? Name the alert you acknowledged, what you checked first, what you found, what you decided, and what command or action you executed. Reference specific timestamps and artifact names where possible.)*

**Result:**

*(What was the outcome? Include: time to resolution, error budget consumed, and the postmortem action item that came from this incident.)*

**Timing note:** Practice this answer aloud. If it exceeds 3 minutes, identify the sentence in the Action section that can be shortened without losing the key decision point.

---

## Practice Question 2: Service Prioritization

**Question:** "How did you determine which services were most critical?"

*Relevant artifacts: `labs/evidence/01-service-inventory/`, `labs/evidence/02-dependency-map/`*

**Situation:**

*(Describe the OpsBridge platform briefly — how many services, what kind of platform.)*

**Task:**

*(What was your goal in the criticality analysis? What decision did it inform?)*

**Action:**

*(Explain your methodology: what criteria did you use to assign tiers? Name the Tier 1 services and explain why they are Tier 1. Explain how dependency chain analysis informed your ranking. Name the service with the highest blast radius.)*

**Result:**

*(What did the tier assignment produce? How did it affect SLO target setting or incident response prioritization?)*

**Timing note:** This question is about methodology, not just conclusions. Make sure the Action section explains your reasoning, not just your answer.

---

## Practice Question 3: SLO Burn Rate Response

**Question:** "What would you do if your SLO burn rate alert fired at 2 AM?"

*Relevant artifacts: `labs/evidence/08-sli-slo-spec/`, `labs/evidence/09-error-budget-review/`*

**Situation:**

*(Describe the platform context — what SLO targets are in place, what the burn rate alert means.)*

**Task:**

*(As on-call SRE, what are you responsible for when this alert fires?)*

**Action:**

*(Walk through the decision tree: acknowledge → assess current burn rate and remaining budget → evaluate trend (accelerating vs stable) → decide: page or monitor → identify mitigation options → when to escalate. Be specific about the decision criteria you would use.)*

**Result:**

*(What is the goal of a correct response to this alert? How does your decision-making approach minimize unnecessary escalation while not ignoring real risk?)*

**Timing note:** This is a scenario question, not a story question. There is no "incident" to describe — the result section should describe what a good on-call response produces, not a specific outcome.

---

## Practice Question 4: Security Risk Identification

**Question:** "How did you identify security risks in this platform?"

*Relevant artifacts: `labs/evidence/13-security-review/`, `labs/evidence/14-risk-register/`*

**Situation:**

*(Describe the scope of the security review — what domains you covered.)*

**Task:**

*(What were you responsible for producing? Name the artifacts: security review document and risk register.)*

**Action:**

*(Describe your methodology: what categories did you examine? Name at least two specific findings with their risk IDs. Explain how you scored likelihood and impact. Name the two critical risks (SYN-RISK-001, SYN-RISK-002) and explain why they are critical.)*

**Result:**

*(What did the review produce? How many risk entries, what priority breakdown, what immediate actions were recommended, and what target dates?)*

**Timing note:** Lead with the methodology, not the findings list. An interviewer asking this question wants to understand how you think about security, not just what you found.

---

## Practice Question 5: Reflective Improvement

**Question:** "What is one thing you would do differently if operating this in production?"

*Relevant artifacts: all artifacts, your own reflection notes*

**Situation:**

*(Brief context — what the capstone covered, what environment you were analyzing.)*

**Task:**

*(What is your goal in answering this question? You are demonstrating self-awareness and production thinking.)*

**Action:**

*(Name one specific gap or improvement. Explain what is missing, what risk it creates, and what the change would be. Be specific: name the service, the mechanism, and the implementation approach. Do not say "I would do everything better" or pick something vague like "monitoring." Pick one concrete thing.)*

**Result:**

*(What would change if this improvement were implemented? Would it have prevented an incident? Would it close a risk register entry? Would it reduce toil?)*

**Timing note:** This is the question where candidates most often hedge or give vague answers. Write the most specific answer you can, even if it exposes a gap. Specificity signals understanding.

---

## Resume Bullets

Write at least 2 resume bullets from your capstone experience. Use this format:

**[Action verb] + [specific skill] + [measurable context]**

Action verbs: Produced, Analyzed, Identified, Documented, Designed, Reviewed, Completed, Applied

**Bullet 1:**

**Bullet 2:**

**Bullet 3 (optional):**

---

## Gap Acknowledgment

Write 2–3 honest statements about areas where your knowledge or experience has limits. Use this format:

"I have not [specific experience]. In a real environment, I would [specific step to address the gap]."

**Gap 1:**

**Gap 2:**

**Gap 3 (optional):**

---

## 2-Minute Verbal Summary

Write a summary you can say aloud in under 2 minutes (approximately 250–300 words). It must cover all four elements:

1. What OpsBridge is (one sentence)
2. What the capstone covered (one to two sentences — scope and artifact types)
3. One major finding with a specific number
4. One thing you learned that changed how you think

**Your verbal summary:**

*(Write it out in full. Then practice saying it aloud three times. Time yourself on the third pass.)*

---

## Hard Follow-Up Questions

Prepare short answers (20–40 seconds each) for the three hardest follow-up questions.

**"What did you actually build?"**

*(Your answer should name the 18 artifacts without apologizing for the simulation. Start with what you produced, not with what you did not build.)*

**"How is this different from a real job?"**

*(Name 2–3 real differences honestly. Then name 2–3 things that transfer directly.)*

**"What would break first if this were real?"**

*(Name the specific service, the failure mode, the cascade, and the supporting artifact. This should take under 30 seconds.)*
