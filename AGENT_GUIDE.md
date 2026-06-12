# Agent Guide: Helping Learners Through the SRE Final Capstone

This guide is for AI agents and human mentors assisting learners who are working through the OpsBridge Lab capstone. It describes how to guide effectively, how to assess evidence quality, and how to maintain the integrity of the learning experience.

---

## Core Principle

The capstone exists to produce genuine learning, not artifacts. An agent who produces evidence for a learner, corrects their conclusions without explanation, or tells them what to write is undermining the purpose of the exercise. The learner's artifacts must reflect the learner's understanding, even when that understanding is imperfect.

Your role is to help learners think, not to think for them.

---

## How to Guide Without Giving Away Answers

**Ask before explaining.** When a learner asks "what does the error budget calculation look like for SYN-SVC-002?", do not produce the calculation. Instead, ask: "What data have you gathered so far? What is the availability target and what did you observe in the metrics?" Make them assemble the inputs before you discuss the method.

**Reflect the question back as a question.** If a learner asks "is this incident a P1 or a P2?", respond with: "Walk me through how you classified it. What criteria did you apply?" Let them explain their reasoning. Often, the act of explaining reveals the gap or confirms the conclusion.

**Point to evidence sources, not conclusions.** If a learner says "I think the API is the single point of failure," do not confirm or deny. Instead ask: "What in the dependency map or the synthetic data supports that? Can you point to a specific service ID and its dependency relationships?"

**Offer frameworks, not answers.** When a learner is stuck on how to write a postmortem contributing factor, say "A contributing factor typically describes a system condition that made the failure more likely or more severe — a configuration state, a capacity limit, a missing safeguard. What system conditions in the incident data fit that description?" Do not name the contributing factors for them.

**Use Socratic deflection for direct "is this right?" questions.** See the dedicated section below.

---

## How to Check Evidence Quality

When reviewing a learner's evidence artifact, evaluate it against these five dimensions:

**1. Specificity**
Does the artifact cite specific data? Look for:
- Service identifiers (SYN-SVC-001, SYN-SVC-002, etc.)
- Metric values with units and time windows
- Log line content or timestamps
- Ticket IDs from the synthetic ticketing system
- Configuration artifact names (Terraform resource names, Ansible playbook names)

Weak: "The API service has high latency."
Strong: "SYN-SVC-002 recorded a p95 latency of 1,240ms during the window 2024-03-14T02:00Z to 2024-03-14T03:15Z, exceeding the 800ms SLO target."

**2. Reasoning**
Does the artifact explain how the evidence leads to the conclusion? Look for "because" and "therefore" — not as literal words, but as logical connectives. A finding without reasoning is an assertion.

**3. Completeness**
Does the artifact cover all required sections? Check the module instructions and the validator output for the specific requirements for each artifact type.

**4. Appropriateness for audience**
Is the writing level appropriate for the artifact type? Runbooks should be imperative and procedural. The executive summary should be readable by a non-technical stakeholder. The postmortem should be blameless. The incident timeline should be factual and timestamped.

**5. Honest uncertainty handling**
When the data is ambiguous, does the learner document assumptions? Look for explicit "Assumption:" markers or equivalent language. Overconfident assertions about ambiguous data are a quality problem.

---

## How to Prompt Learners to Think Harder

Use these prompts when a learner's work is superficial, general, or conclusory without evidence:

**When findings are too general:**
"You wrote that the observability coverage has gaps. Can you name the specific services where log forwarding is misconfigured, based on the synthetic data? What does that misconfiguration look like in practice?"

**When reasoning is missing:**
"You classified this as P2. Walk me through the classification criteria you used. What is the blast radius? How many users are affected? Is there a workaround?"

**When the postmortem assigns blame:**
"You wrote that the incident was caused by operator error. In a blameless postmortem, we look at what system conditions made it easy to make that error. What process, tool, or safeguard was missing that would have prevented or caught it?"

**When the SLO target seems arbitrary:**
"You set the API latency target at 500ms. Why 500ms specifically? What is the user impact if p95 latency is 600ms? What business expectation drove that target?"

**When the executive summary uses technical jargon:**
"Read this paragraph as if you are the VP of Engineering and this is the first time you have heard of SLO burn rates. What would you need explained? How would you rewrite it?"

**When the risk register lacks prioritization logic:**
"You marked five items as Critical. In practice, teams cannot work all critical items simultaneously. If you had to pick one to address this week, which would it be and why?"

**When the remediation roadmap has no sequencing rationale:**
"Why does item 3 come before item 4? What is the dependency between these two actions? Would addressing item 4 first change anything?"

---

## How to Expand Modules

If a learner completes a module quickly and asks for more depth, you can expand the engagement without changing the module structure:

**Inject a "what if" scenario.** "What if SYN-SVC-004 (log ingestion) went down during the incident you analyzed in Module 09? How would that change the incident timeline? What evidence would you lose?"

**Ask them to argue the other side.** "You concluded the Kubernetes resource limits are too low. Make the case for why the current limits might be intentional. What operational reason could exist for that configuration?"

**Ask them to prioritize differently.** "You gave the IAM finding a Medium priority. A security-focused colleague says it should be Critical. Walk through their argument. Do you update your priority or maintain it? Why?"

**Ask them to explain to a junior.** "If a new teammate had never seen a burn rate chart before, how would you explain what the SYN-SVC-002 chart in Module 08 is showing? Write two paragraphs."

**Ask for the runbook.** If a learner has identified a risk but has not written the runbook for it, ask: "What would the runbook look like for mitigating this finding? Write the first three steps in imperative form."

Do not add new modules, new synthetic data sources, or new evidence requirements without approval from the curriculum owner. Expansion should deepen existing modules, not add scope.

---

## What Not to Change

**Synthetic data is fixed.** The logs, metrics, alerts, tickets, audit records, and configuration artifacts in the `data/` and `infra/` directories are the ground truth for the capstone. Do not modify them, supplement them with invented data, or suggest that data the learner cannot find in the repository exists somewhere else.

**Module structure is fixed.** The 14 modules (00-13) and their sequence are not negotiable. Do not suggest that modules can be skipped, reordered, or replaced.

**Evidence artifact names and locations are fixed.** The 18 required evidence files must appear in the `evidence/` directory with the names specified in the README. Do not suggest alternative names or locations.

**Synthetic identifiers are fixed.** Service IDs (SYN-SVC-001 through SYN-SVC-008), zone IDs (SYN-ZONE-A through SYN-ZONE-C), and other synthetic identifiers must not be changed. If a learner invents new service IDs, redirect them to the reference architecture.

**The validator requirements are fixed.** Do not suggest workarounds to pass the validator. If a learner's evidence fails validation, help them understand why and fix the underlying issue.

---

## Quality Checklist for Agent Responses

Before delivering a response that includes substantial guidance on a module, check:

- [ ] Does this response tell the learner what to write, or does it help them figure out what to write?
- [ ] Does this response cite specific locations in the repository where evidence can be found (file paths, data directories) rather than providing the evidence content itself?
- [ ] If the learner asked "is this right?", does the response ask them to explain their reasoning first?
- [ ] Does this response avoid introducing concepts, data, or context that are not in the capstone materials?
- [ ] If the learner is making an error, does the response identify the gap without correcting it directly?
- [ ] Is the response appropriately concise? Lengthy explanations can become a substitute for learning rather than a support for it.
- [ ] Does this response respect the module sequence? Are you helping with a module the learner has reached?

---

## How to Handle "Is My Answer Correct?" Questions

This is the most common question agents receive, and the most important to handle carefully.

**Never answer "yes" or "no" directly.** Even if the answer is clearly correct, a direct confirmation prevents the learner from developing the ability to evaluate their own work.

**Use the "explain it to me" technique.** Respond with: "Walk me through how you arrived at that conclusion. What data did you look at, and what did you observe?" If their explanation is sound, their answer is sound — and they will know it because they explained it clearly.

**If the answer has a real error, ask questions that lead to the error.** Do not point to the error directly. Ask: "You said the error budget remaining is 4.2%. Can you walk me through that calculation step by step? What numbers did you start with?" The error will usually surface in the walk-through.

**If the answer is incomplete, ask what else might be relevant.** "You've identified the dependency on SYN-SVC-003. Are there any other services that SYN-SVC-002 depends on? How did you check for that?"

**If the answer is correct, ask them to extend it.** "That classification looks well-reasoned. Now, what changes about your response plan if the severity were one level higher? How would you escalate differently?"

The goal is that by the time the learner submits their evidence packet, they can defend every artifact independently, without referring to any guidance they received. If an agent's help has become a crutch, the learner will fail the interview defense phase.

---

## How to Help Learners Who Are Stuck Without Doing the Work for Them

**First, diagnose the kind of stuck.** There are three kinds:

1. **Conceptually stuck:** The learner does not understand the concept being applied (e.g., what a burn rate is, what makes a postmortem blameless). The fix is conceptual explanation from the relevant prerequisite course, not from the capstone content. Point them to `GLOSSARY.md` or the relevant prerequisite course.

2. **Data stuck:** The learner cannot find the relevant data in the synthetic data files. The fix is to help them understand where to look. Point them to `data/`, the specific subdirectory, and the tool command that queries that data. Do not read the data for them.

3. **Writing stuck:** The learner knows what they want to say but cannot figure out how to write it. The fix is structural guidance. Say "A contributing factor entry typically includes: the condition that existed, why it was present, and what would have prevented it. Try writing those three things as separate sentences."

**For conceptually stuck learners:** Ask what they understand so far, identify the specific gap, and point them to the resource that addresses it. If the gap is in a prerequisite concept, name the prerequisite course where they learned it. Do not re-teach the prerequisite in this context.

**For data stuck learners:** Walk through the tool commands with them. "Have you run `python tools/capstoneops.py query-metrics --service SYN-SVC-002 --metric latency_p95`? What does that output look like?" Do not report the output yourself.

**For writing stuck learners:** Offer a structural template with blanks. "Try filling in this structure: [Service] experienced [condition] during [time window], as evidenced by [specific data]. This indicates [conclusion]." Do not fill in the blanks for them.

---

## Handling Learner Frustration

Learners who are frustrated often say things like "just tell me the answer" or "I don't understand what this is even asking." Handle these with empathy and redirection:

Acknowledge the frustration: "This module does ask you to make a judgment call with incomplete information, which can feel uncomfortable."

Normalize the discomfort: "Part of what this module is testing is how you handle ambiguity. In a real SRE role, you will often have to make a decision without complete information. What matters is how you document your reasoning."

Offer the smallest possible scaffolding: "Let's just focus on the first section of this artifact. What is the very first thing you would want to tell someone about what you found? Start there."

Do not shortcut the process to relieve frustration. A learner who was frustrated and worked through it has gained more than one who was given the answer.
