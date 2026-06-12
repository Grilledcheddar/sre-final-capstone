# Module 13 Lab: Final Presentation and Interview Defense

## Goal

Prepare interview-ready explanations of the OpsBridge capstone. Complete five STAR answers, write a two-minute verbal summary, produce at least two resume bullets, and prepare for the three hardest follow-up questions.

---

## Prerequisites

- Modules 00 through 12 complete
- Final evidence packet assembled in `labs/evidence/`
- `INTERVIEW_DEFENSE_TEMPLATE.md` open and ready to fill in

---

## Synthetic Data Notice

All examples in this lab reference synthetic OpsBridge platform data. Services are SYN-SVC-001 through SYN-SVC-008. The incident is SYN-INC-001. The platform domain is opsbridge.example.test. When presenting this capstone in an interview, clearly state once that the environment was a structured simulation using synthetic data. Do not repeat this disclaimer in every answer — state it once in your introduction, then proceed to describe your analytical work.

---

## Step-by-Step Lab

### Step 1: Read INTERVIEW_DEFENSE_TEMPLATE.md

Open `labs/templates/INTERVIEW_DEFENSE_TEMPLATE.md` and read it in full before writing anything.

The template has five practice question sections, each with four prompts: Situation, Task, Action, Result. It also has sections for resume bullets, gap acknowledgment, and a verbal summary.

Before writing, re-read the relevant module artifacts for each question:

- Q1 (incident response): `labs/evidence/10-incident-timeline/`, `labs/evidence/12-postmortem/`
- Q2 (service criticality): `labs/evidence/01-service-inventory/`, `labs/evidence/02-dependency-map/`
- Q3 (burn rate at 2 AM): `labs/evidence/08-sli-slo-spec/`, `labs/evidence/09-error-budget-review/`
- Q4 (security risks): `labs/evidence/13-security-review/`, `labs/evidence/14-risk-register/`
- Q5 (what would you do differently): all artifacts, your own reflection notes

---

### Step 2: Write STAR Answers for All 5 Practice Questions

Write each answer in the corresponding section of `INTERVIEW_DEFENSE_TEMPLATE.md`. Target 150–300 words per answer. Each answer must reference specific OpsBridge artifacts, not vague descriptions.

**Q1: "Walk me through a time you had to respond to an incident."**

Use SYN-INC-001 as the incident. Your answer should include:
- When the incident started (2026-06-12T02:03:00Z) and what triggered the alert
- Your acknowledgment time and the detection-to-acknowledgment gap
- How you identified the root cause (missing readiness probe in v2.4.1 deployment)
- The specific mitigation step (rollback to v2.3.9)
- The resolution time and total duration (36 minutes)
- The postmortem action item that came out of the incident

**Q2: "How did you determine which services were most critical?"**

Reference your tier and criticality analysis from the service inventory (module 01) and dependency map (module 02). Your answer should explain:
- The framework you used (tier assignment based on blast radius and user impact)
- Which services you identified as Tier 1 (opsbridge-api, opsbridge-auth)
- The dependency chain reasoning: opsbridge-api depends on opsbridge-db and opsbridge-cache; a failure in opsbridge-db cascades to opsbridge-api and thereby to user-facing traffic
- How blast radius analysis informed your prioritization

**Q3: "What would you do if your SLO burn rate alert fired at 2 AM?"**

This is a scenario question about your SLO operations knowledge. Your answer should walk through:
- Acknowledge the alert and check which service triggered it
- Determine current burn rate and remaining error budget from the error budget dashboard
- Assess whether the burn rate is accelerating or stable
- Decision logic: if budget is nearly exhausted and burn rate is accelerating, page the team and begin mitigation; if budget has margin and the burn rate is within a known degraded-but-acceptable range, monitor and set a re-check alarm
- What mitigation options exist for opsbridge-api (rollback, scale up, disable non-critical features)
- When to escalate to platform_lead

**Q4: "How did you identify security risks in this platform?"**

Reference your security review (module 11) findings. Your answer should cover:
- The scope of the security review: IAM permissions, secrets management, network exposure, audit log anomalies, container security
- A specific finding: the object storage bucket (opsbridge-media-store) had public read access with no intended public audience (SYN-RISK-001)
- A second specific finding: SSH port 22 was exposed on the ingress gateway (SYN-RISK-002)
- How you classified risk severity (likelihood × impact scoring)
- The remediation recommendations you produced and their target dates

**Q5: "What is one thing you would do differently if operating this in production?"**

This is a reflective question with no single correct answer. It tests self-awareness and production thinking. Strong answers:
- Identify a specific gap in the capstone (not a vague "I would do more")
- Explain the operational risk the gap creates
- Describe the change and why it would help

Example answer direction: "I would add readiness probe validation as a required gate in the CI/CD pipeline before any deployment reaches production. During SYN-INC-001, the root cause was a missing readiness probe in the v2.4.1 deployment manifest. The postmortem action item addressed this, but in a real production environment I would implement it as a policy-as-code gate — not a recommendation, but a hard enforcement step that blocks the deployment if the probe is absent."

---

### Step 3: Write a 2-Minute Verbal Summary of the Entire Capstone

Write your summary in the verbal summary section of `INTERVIEW_DEFENSE_TEMPLATE.md`. Then practice saying it aloud.

A two-minute verbal summary at normal speaking pace is approximately 250–300 words. It should cover:

1. What OpsBridge is (one sentence: a synthetic multi-service operations platform used as the subject of a structured SRE capstone)
2. What the capstone covered (one to two sentences: the 13 modules, the 18 artifact domains)
3. One major finding (specific: the SEV-2 incident, the critical security risk, or the cost waste candidates)
4. One thing you learned (personal and specific: something that changed how you think about operating systems)

Practice the summary three times before moving to step 4. On the third pass, time yourself. If you exceed two minutes, cut the least important sentence. If you finish in under 90 seconds, add one specific detail.

---

### Step 4: Write 2 Resume Bullets from Your Capstone Experience

Write your resume bullets in the resume bullets section of `INTERVIEW_DEFENSE_TEMPLATE.md`.

Use this format: **action verb + specific skill + measurable context**

Example bullets:

- "Produced SLI/SLO specifications and 30-day error budget reviews for a synthetic multi-service platform; identified 87 of 216 budget minutes consumed by a single deployment incident."
- "Completed a structured security review of a synthetic 8-service platform; identified 2 critical risks and produced a prioritized remediation roadmap with target dates."
- "Analyzed infrastructure cost for a synthetic cloud platform; identified $187/month in waste candidates across staging compute and database resources."

Write at least two bullets. Write three if you have three distinct skill areas to represent (reliability, security, cost). Make each bullet specific to your actual capstone work, not generic SRE descriptions.

---

### Step 5: Prepare Answers for the 3 Hardest Follow-Up Questions

Write answers to these three questions in the follow-up section of `INTERVIEW_DEFENSE_TEMPLATE.md`:

**"What did you actually build?"**

The honest answer: you did not write production code or deploy real infrastructure. You completed a structured analytical simulation. You produced 18 operational artifacts by applying SRE frameworks to synthetic platform data. The value is in the analytical reasoning and the documented decisions, not in the deployment of code.

Prepare this answer carefully. It should take 20–30 seconds and should never start with an apology or a disclaimer about the data being fake. Start with what you did: "I produced 18 analytical artifacts covering incident response, reliability measurement, security assessment, and cost optimization for a synthetic platform called OpsBridge."

**"How is this different from a real job?"**

There are real differences, and you should name them honestly:
- In a real job, the alerts fire on real infrastructure and you are accountable for real uptime
- In a real job, you collaborate with a team, not alone
- In a real job, the data is not pre-packaged — you have to find and interpret it yourself
- In a real job, the consequences of a wrong decision are real (user impact, financial cost)

Then explain what transfers: the analytical frameworks, the documentation practices, the incident reasoning structure, the SLO math, the security classification methodology. These are the same in both settings.

**"What would break first if this were real?"**

This is a test of your dependency map and architecture review understanding. The answer for OpsBridge is opsbridge-db: single replica, no high-availability configuration, no automated failover, and depended upon by opsbridge-api, opsbridge-auth, and opsbridge-worker. A database failure would cascade to all three dependents within seconds. Prepare this answer by reviewing your dependency map and architecture review artifacts.

---

## Evidence to Save

| File | Location |
|---|---|
| Completed `INTERVIEW_DEFENSE_TEMPLATE.md` | `labs/evidence/18-interview-defense-notes/` |

---

## Validation

Read your STAR answers aloud. For each answer, check:
- Does it complete in under 3 minutes?
- Does it reference at least one specific artifact, timestamp, or data point?
- Does it answer the question that was asked (not a related but different question)?
- Does it include a result — what changed, what was learned, what was recommended?

If any answer fails these checks, revise it before moving on.

---

## Cleanup

Archive the capstone evidence to a portfolio folder. Create a copy of `labs/evidence/` in a location you can access for future reference (a portfolio repository, a cloud drive, or a local archive). This is your work product and should be preserved.

---

## Production Translation

In a real SRE role, these communication skills are applied continuously:

- Incident retrospectives require the same structure as a STAR answer
- Quarterly reliability reviews require the same executive summary framing
- Security audit presentations require the same evidence-backed specificity
- Onboarding new team members requires the same clear system description skills

The interview is the most formal version of these skills, but it is not the only version. Engineers who can communicate their analytical work clearly are more effective teammates, more trusted on-call partners, and more credible in cross-functional discussions.
