# Module 13: Final Presentation and Interview Defense

## Learning Objectives

By the end of this module, you will be able to:

1. Structure any SRE interview answer using the STAR format (Situation, Task, Action, Result).
2. Explain a synthetic capstone project in an interview setting without apologizing for the simulation nature of the data.
3. Defend the decisions you made during the capstone — including the tradeoffs and what you would do differently.
4. Respond to "I don't know" situations with a professional, credible answer that demonstrates how you would investigate.
5. Translate your capstone experience into specific, outcome-oriented resume bullets that represent your actual skills.

---

## Plain-English Explanation

This module teaches you how to talk about what you built, not just build it. The best SRE portfolio has no value if you cannot explain it in an interview.

There is a gap between producing an evidence packet and being able to defend it. Many people who have done good analytical work fail interviews because they cannot articulate what they did, why they made the choices they made, or what they learned. They either over-explain the technical setup and never get to the action they took, or they under-explain and leave the interviewer with no understanding of their actual skill level.

This module closes that gap. You will prepare five structured STAR answers that draw directly from your capstone evidence. You will write a two-minute verbal summary that a hiring manager with no SRE background could follow. You will write resume bullets that are specific, honest, and compelling. And you will prepare for the hardest follow-up questions — the ones designed to find the edge of your knowledge — so that reaching that edge feels like a demonstration of self-awareness rather than a gap you are trying to hide.

---

## Why This Matters for SRE Work

SREs must communicate under pressure in four recurring situations:

**Incident calls.** When a SEV-1 fires at 3 AM, the incident commander asks: "What is the current state, what have we tried, and what are we doing next?" That is a STAR question. You need to deliver a clear, factual answer in under two minutes, without filler, while also thinking about the next diagnostic step.

**Leadership briefings.** A VP asks the SRE team lead: "Walk me through what happened last week." That is a STAR question with an executive audience. The answer must lead with impact, not with technical details.

**Postmortem reviews.** When presenting a postmortem to a team, the presenter explains: what the incident was, what was done, why the root cause was what it was, and what is changing. That structure is STAR.

**The job interview.** This is the context you are preparing for now, but the skills transfer directly to the three above. The interview is a rehearsal.

---

## Capstone Context

You have 18 artifacts. This module helps you tell their story.

You do not need to explain every artifact in an interview. You need to explain the story they collectively tell, and be able to go deep on any specific one when asked. The breadth is in the packet; the depth is in your preparation.

The five practice STAR questions in this module correspond to the five core skill areas the capstone covers: incident response, service prioritization, SLO operations, security risk, and reflective improvement. These are the five areas an SRE interviewer is most likely to probe.

---

## Mental Model

An interview is not a test of what you memorized. It is a test of how you think. Show your reasoning, not just your answer.

When you answer a technical interview question, the interviewer is evaluating two things simultaneously: whether you have the knowledge, and whether you have the judgment to apply it. Someone who says "I checked the pod logs and found the error" demonstrates knowledge. Someone who says "I checked the pod logs first because that was the fastest path to the error message, and I knew the error message would tell me whether this was a code issue or an infrastructure issue" demonstrates judgment.

Show both. Lead with the action (what you did), follow with the reasoning (why you did it that way and not another way), close with the outcome (what changed as a result).

---

## Beginner Example: STAR Answer for Incident Response

**Question:** "Tell me about a time you responded to an incident."

**Weak answer:** "I had an incident where the API was down. I investigated and fixed it. The service came back online."

**Strong STAR answer:**

**Situation:** I was in an on-call simulation for OpsBridge, a synthetic multi-service platform with 8 services. My role was sre_oncall, responsible for operational response.

**Task:** The API gateway (opsbridge-api) began returning 503 errors to approximately 40% of traffic. This triggered a SEV-2 alert at 2026-06-12T02:03:00Z. My responsibility was to detect, investigate, mitigate, and document the incident.

**Action:** I acknowledged the alert at 02:14:00Z. I checked the pod logs for opsbridge-api and found that the newly deployed pods (v2.4.1) were being routed traffic before they passed their readiness checks. The root cause was a missing readiness probe in the updated deployment manifest. I executed a rollback to v2.3.9 at 02:38:00Z using `kubectl rollout undo deployment/opsbridge-api`.

**Result:** Service was restored at 02:39:00Z. Total incident duration was 36 minutes. The error budget consumed was 87 minutes. The postmortem action item was adding a readiness probe requirement as a gate in the deployment pipeline, so this class of error cannot recur silently.

This answer is 180 words, takes under 2 minutes to deliver, references specific timestamps and artifacts, names the root cause, and closes with a forward-looking action item. The interviewer knows exactly what you did and what changed.

---

## Operational Example

A senior SRE presenting this same capstone to a hiring manager at a platform engineering company would frame it differently depending on the audience.

To a **technical hiring manager:** "I completed a structured SRE simulation covering eight services on a synthetic platform. I produced 18 operational artifacts including an incident timeline, SLI/SLO specifications, an error budget review, a security risk register, and a cost optimization review. The incident I responded to was a missing readiness probe causing 40% of API traffic to fail — 36-minute resolution, 87 minutes of error budget consumed. I can walk you through any of those artifacts."

To a **non-technical recruiter:** "I completed an SRE operations simulation where I acted as the on-call engineer for a fictional platform. I documented how the platform was built, responded to a system outage, assessed security risks, and produced a summary report. I can explain what I found and what I recommended."

Same experience. Different level of detail. Same honesty about the simulation nature. Notice that neither version starts with "it was fake data."

---

## Common Mistakes

**Saying "the data was fake so nothing was real."** This is the most damaging thing you can say in an interview about a simulation project. It signals that you do not understand the value of what you did. The data was synthetic. The analytical skills were real. State the synthetic nature once, briefly, then focus entirely on what you did with it.

**Over-explaining every detail instead of leading with impact.** An SRE interview answer that spends three minutes on context before reaching the action is not a STAR answer — it is a status update without a point. Practice trimming the Situation and Task sections to two sentences each. The Action and Result sections should take most of the time.

**Not being able to say "I don't know, but here is how I would find out."** This is a legitimate and professional answer in a technical interview. Interviewers know that no candidate knows everything. What they are evaluating is whether your instinct for finding answers is sound. "I have not run into that specific failure mode, but my first step would be to check the error logs for the upstream service and compare the request trace against a known-good baseline" is a strong answer. A long silence followed by a wrong guess is not.

**Claiming skills the capstone does not support.** Do not claim production Kubernetes experience if your experience is with synthetic manifests. Do not claim you built and deployed infrastructure if you analyzed a synthetic service inventory. Be specific about what the simulation covered and what it did not. Interviewers probe, and an overclaim that collapses under two follow-up questions damages your credibility for the entire interview.

---

## Evidence You Must Produce

- **Five STAR answers** in `INTERVIEW_DEFENSE_TEMPLATE.md`, one per practice question, each 150–300 words.
- **A 2-minute verbal summary** of the entire capstone (write it out, then practice saying it aloud).
- **At least 2 resume bullets** specific to your capstone experience, in the format "verb + skill + measurable context."

All evidence should be saved to `labs/evidence/18-interview-defense-notes/`.

---

## Summary

Module 13 is where the analytical work you did in modules 01 through 12 becomes communicable. A strong SRE portfolio is both produced and explained. The STAR format gives you a structure for explaining any operational experience in a way that is specific, time-bounded, action-oriented, and outcome-linked. The honest framing of a simulation project — leading with what you did, not what the data was — lets you speak with confidence about real skills developed in a synthetic environment. The hardest part of this module is not writing the answers; it is being honest with yourself about where your knowledge is solid and where the edges are, and preparing for questions at those edges.
