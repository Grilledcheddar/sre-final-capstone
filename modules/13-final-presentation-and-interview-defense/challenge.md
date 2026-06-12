# Module 13 Challenges: Final Presentation and Interview Defense

---

## Beginner Challenge

Complete STAR answers for all 5 practice interview questions using OpsBridge capstone data. Each answer should be 150–300 words.

Use the five questions from `INTERVIEW_DEFENSE_TEMPLATE.md`:

1. "Walk me through a time you had to respond to an incident." — Use SYN-INC-001: the 503 error rate on opsbridge-api caused by the missing readiness probe in the v2.4.1 deployment. Your answer should reference the alert time, your acknowledgment, the root cause identification, the rollback, and the postmortem action item.

2. "How did you determine which services were most critical?" — Reference your tier assignments and blast-radius analysis. opsbridge-api and opsbridge-auth are Tier 1. Explain why: user-facing, high dependency count, direct impact on revenue and authentication flows.

3. "What would you do if your SLO burn rate alert fired at 2 AM?" — Walk through the decision tree: acknowledge, assess remaining budget, assess burn rate trend, decide whether to page or monitor, identify available mitigation options.

4. "How did you identify security risks in this platform?" — Reference the security review methodology: IAM audit, secrets rotation check, network exposure scan, audit log anomaly review. Cite at least two specific findings from your security review artifacts.

5. "What is one thing you would do differently if operating this in production?" — Choose one genuine gap or improvement. Be specific about what is missing, what risk it creates, and what the fix would be. Do not say "I would do everything better."

After completing all five answers, read them aloud in sequence. The total should take 10–15 minutes. If any individual answer takes more than 3 minutes, identify the sentence you can cut.

---

## Intermediate Challenge

Write a 2-minute verbal summary of the entire capstone project. The summary must cover all four of the following elements:

1. **What OpsBridge is** — one sentence describing the synthetic platform and why it was the subject of the capstone
2. **What you did** — one or two sentences naming the scope of work: the number of artifacts produced, the domains covered (reliability, security, cost, incident response)
3. **One major finding** — one specific finding with a number attached (not "there were security issues" but "two critical security risks were identified: an object storage bucket with public read access and an exposed SSH port, both with target remediation dates of 2026-06-19")
4. **One thing you learned** — one personal and specific statement about what changed in how you think about operating systems as a result of this capstone

Write the summary first, then practice saying it aloud three times. Each time:
- Time yourself
- Note any sentence that felt unclear or that you stumbled on
- Revise those sentences

After three passes, the summary should flow naturally and fit within two minutes. If it does not, cut the longest sentence that is not one of the four required elements.

---

## Advanced Challenge

Prepare for the 5 hardest follow-up questions. Write a 3–5 sentence answer for each.

**(1) "What did you actually build?"**

The honest answer names the artifacts without apologizing for the simulation. Lead with what you produced, not with what you did not build. "I produced 18 analytical artifacts including an incident timeline, SLI/SLO specifications, a security risk register, a cost review, and an executive summary — all grounded in synthetic OpsBridge platform data."

**(2) "How would this translate to our stack?"**

The skills applied in this capstone are stack-agnostic. SLO math (target, window, budget minutes) works the same on AWS CloudWatch, Google Cloud Monitoring, or Datadog. Security risk classification (likelihood, impact, score, owner, target date) applies identically across cloud providers. Incident response structure (detect, acknowledge, investigate, mitigate, document) is universal. Prepare one sentence per skill area mapping the synthetic concept to a real-world AWS, GCP, or Azure equivalent.

**(3) "What would you have done differently?"**

Prepare two specific answers, not one vague one. Example: "I would have added a production translation note to every artifact at the time I produced it, rather than trying to add it retrospectively. And I would have written the executive summary after completing every other artifact, not partway through — my first draft contradicted two findings from the error budget review."

**(4) "What was the hardest part?"**

Name the hardest part honestly. For most learners, one of three things is genuinely hardest: the 5 Whys analysis in the postmortem (because it requires going deeper than the immediate cause), the error budget math (because it requires understanding what the numbers mean operationally, not just calculating them), or the executive summary (because it requires synthesizing 17 artifacts into three sentences without losing accuracy). Name the one that was actually hardest for you and explain why.

**(5) "Where do you have gaps?"**

This is a professional self-assessment question. Prepare 2–3 specific gap statements. Good format: "I have not [specific experience], and in a real environment I would [specific step to address the gap]." Example: "I have not operated a production Kubernetes cluster. I understand the manifest structure, the rollout mechanics, and the readiness probe requirement from the capstone work, but I have not run these commands against live infrastructure with real traffic."

Do not say "I don't have any gaps." Every candidate has gaps. The interviewer knows this. Naming your gaps demonstrates self-awareness and honesty, which are both qualities an SRE team values highly.

---

## Stretch Challenge

Write a LinkedIn project description and a GitHub repository description for the capstone. Both must be honest about the simulation nature while still demonstrating real skills.

**LinkedIn project description (3–5 sentences):**

The description should appear as a project entry in the Featured or Experience section. It must name the project, describe what it involved, and cite at least one specific skill or finding. It must not claim production experience the capstone does not support. It must not use the phrase "simulated environment" as a disclaimer that invalidates the work — the work was real, the data was synthetic.

Target structure: sentence 1 names the project and its scope, sentence 2 describes what you produced, sentence 3 cites a specific finding, sentence 4 (optional) states what you would do next with this knowledge.

**GitHub repository description (1–2 sentences):**

This appears as the repository's subtitle on GitHub. It must be specific enough to be useful and honest enough to be accurate. It should name the platform (OpsBridge), the type of work (SRE operations simulation), and what the repository contains (18 operational artifacts).

Write both descriptions, then apply this test to each: could a recruiter or engineer reading this description form an accurate understanding of what you did and what skills it demonstrates, without reading anything else? If the answer is no, revise.
