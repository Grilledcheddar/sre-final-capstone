# Portfolio Guide: Presenting the SRE Final Capstone

This guide helps you present the OpsBridge Lab capstone professionally in interviews, on your resume, and on LinkedIn. It covers how to explain synthetic data honestly, how to discuss the tradeoffs you made, and how to avoid common mistakes that undermine a capstone presentation.

---

## How to Present This Capstone in an Interview

The most important rule: describe what you actually did and what you learned, not what the capstone "is." The distinction matters because interviewers probe.

A useful framing to internalize:

> "I completed a guided simulation of a junior SRE engagement on a fictional operations platform called OpsBridge. I was given synthetic operational data — logs, metrics, alerts, tickets, and audit records — and asked to produce the same category of outputs a junior SRE would be expected to produce on a real platform: service inventories, SLO definitions, error budget reviews, incident postmortems, a security review, and an executive summary. The data was synthetic, but the judgment calls, the frameworks I applied, and the artifacts I produced are the same kind of work you'd do on day sixty of a real job."

This framing is honest, specific, and tells the interviewer exactly what the capstone tests. It does not oversell (it is a simulation, not a real engagement) and it does not undersell (the skills are real, the frameworks are real, the artifacts are real).

**What to do when pressed:** Interviewers may follow up with "but you didn't actually do this on a real system, so how do I know you can?" The correct response is to point to the reasoning in your evidence artifacts: "That's fair. What I can show you is the artifact — here's my postmortem for the simulated incident. Here's how I identified the contributing factors. Here's how I reasoned about the blast radius of an API failure. The reasoning is what transfers to real systems."

**What not to do:** Do not claim the OpsBridge platform is or resembles a specific real company's system. Do not present synthetic findings as real operational data. Do not omit the word "synthetic" or "simulation" when describing the work.

---

## How to Explain Synthetic Data Honestly

Every interviewer who understands the field will ask about whether the data was real. Prepare a clear, direct answer:

> "All of the data in the capstone is synthetic — it was created specifically for learning purposes. The log files, metric time series, alert history, incident tickets, and infrastructure configurations are all fictional but realistic. They're internally consistent and designed to produce genuine analytical challenges. The skills I applied — reading the data, extracting findings, applying frameworks, writing the artifacts — those skills are real and would transfer directly to real operational data."

This answer is honest, demonstrates understanding of what synthetic means and why it matters, and pivots immediately to what is genuinely valuable about the work.

You may also need to explain it on your resume or LinkedIn. A good parenthetical: "...using synthetic operational data (all data fictional, created for learning purposes; skills and methods are real-world applicable)."

---

## How to Explain Tradeoffs You Made

Every meaningful evidence artifact involves a judgment call. In the SLO specification, you chose a target — explain why. In the risk register, you prioritized some findings over others — explain the criteria. In the postmortem, you chose a root cause framing — explain what alternative framings you considered and rejected.

For each major artifact, prepare a tradeoff narrative:

**SLO targets:** "I set the login SLO at 99.9% because the synthetic historical data showed 99.93% attainment over the prior 90 days, meaning the target is achievable but not trivial. I considered 99.99% but the error budget that produces — about 4 minutes per 28 days — felt too tight for a platform that does weekly deployments and has no canary deployment capability in the synthetic data."

**Risk register priorities:** "I prioritized the IAM over-permission finding over the unencrypted variable file finding because the synthetic data showed the over-permission affected a service account that had database write access — the blast radius of exploitation was larger, even though the variable file finding was technically easier to fix."

**Postmortem root cause:** "I framed the root cause as a missing alerting rule for reporting pipeline failures, rather than as the pipeline failure itself, because the actual outage impact on users came from missing reports. The reporting pipeline had failed three times before without anyone knowing. The root cause was the absence of detection, not the failure mode itself."

Tradeoff narratives show that you think critically, that your decisions are not arbitrary, and that you can defend your work. This is exactly what technical interviewers are looking for.

---

## How to Avoid Overselling

Common overselling mistakes to avoid:

**Claiming production impact:** Do not say "I helped reduce incidents by X%" or "I improved platform reliability by Y%." You operated on synthetic data. There is no production impact to claim.

**Claiming system ownership:** Do not say "I operated OpsBridge" without immediately clarifying it is a simulation. The distinction matters to an interviewer who might otherwise think you have production operations experience.

**Inflating the scope:** The capstone is 14 modules covering a well-defined scenario. Do not describe it as "end-to-end SRE work across a complex distributed system" in a way that implies ongoing operational responsibility. It is a structured assessment of a defined scenario.

**What to say instead:** "I completed a comprehensive, structured SRE assessment of a synthetic operations platform. The scope covered architecture review, dependency analysis, observability audit, SLO definition, error budget analysis, incident response, security review, and executive reporting — the full portfolio of junior SRE outputs."

This is accurate, specific, and impressive without overclaiming.

---

## Resume Bullets

The following bullets are written at different levels of targeting. Select the one that best matches your target role and experience level. Modify specific details (framework names, tool names) as appropriate to match your actual work.

### Entry-Level Operations

> Completed SRE capstone simulating full-stack operations platform monitoring and incident response, producing 18 evidence artifacts across architecture review, reliability engineering, and security assessment domains

> Applied structured incident response framework to a simulated major incident: classified severity, produced ISO 8601-timestamped timeline, wrote three audience-appropriate status updates, and delivered a blameless postmortem with actionable contributing factors

### Junior SRE

> Designed SLI and SLO specifications for three critical user journeys on a synthetic multi-service platform, including CUJ definition, SLI measurement methodology, error budget calculation, and burn-rate-based alerting threshold configuration

> Conducted error budget review for five defined SLOs using synthetic metric time series; produced burn rate analysis and feature-work recommendation with documented reasoning for each service

### Cloud Operations

> Reviewed synthetic cloud infrastructure (3-zone, 2-VPC topology) for availability zone distribution risk, Terraform state drift, quota exposure, and change control hygiene; produced prioritized finding list with remediation roadmap

> Assessed synthetic Kubernetes cluster configuration for resource limit coverage, namespace isolation completeness, and pod disruption budget gaps across three-namespace production environment

### Platform Operations

> Produced complete service inventory and dependency map for 8-service synthetic platform; identified single-point-of-failure API dependency, analyzed blast radius per service, and documented failure domain classification

> Synthesized findings across 13 operational review domains into a sequenced remediation roadmap; applied likelihood-impact risk matrix to 20+ findings and produced prioritized action plan with owner assignments

### Observability-Focused

> Audited log, metric, alert, and dashboard coverage for an 8-service synthetic platform; identified log forwarding misconfigurations, missing metrics endpoints, and unmonitored CronJob failures; produced gap matrix and remediation recommendations

> Identified observability gaps in a synthetic operations platform that contributed to three undetected reporting pipeline failures; produced coverage matrix and recommended alert rule additions to close detection blind spots

### Incident-Response-Focused

> Executed simulated major incident drill: triaged P1 incident, produced chronological timeline with ISO 8601 timestamps, wrote three stakeholder status updates at different incident phases, and delivered blameless postmortem with five contributing factors and six action items

> Applied blameless postmortem methodology to a simulated service disruption; rephrased individual-action findings into system-condition contributing factors and produced action items targeting process and tooling gaps rather than individual behavior

### Security-Aware Operations

> Completed IAM review, secrets hygiene assessment, vulnerability classification, and network exposure analysis for a synthetic operations platform; produced security review with 12 findings classified by likelihood and impact, and a risk register with prioritized remediation sequencing

> Identified secrets management gap in synthetic Terraform automation: variable files containing credential references rather than secrets manager lookups; classified as Medium risk, documented remediation steps in remediation roadmap

### Automation-Focused

> Reviewed Terraform-style infrastructure automation for state drift (3 untracked resources identified), unsafe variable handling, and module composition risks; produced automation review with specific remediation steps and estimated effort

> Assessed Ansible-style configuration management playbooks for idempotency failures, hardcoded values requiring parameterization, and decommissioned inventory entries; documented findings with file path references and recommended remediation for each

---

## LinkedIn Project Summary Template

Use this template for the LinkedIn "Projects" section or as a featured project on your profile. Adapt as needed.

---

**Project title:** SRE Final Capstone — OpsBridge Operational Assessment

**Date range:** [Month Year] — [Month Year]

**Description:**

Completed a comprehensive structured assessment of OpsBridge, a synthetic operations platform, as the final project of the SRE Academy curriculum. This capstone applied skills from 15 prerequisite courses — covering Linux, networking, Git, SQL, Python, Node.js, containers, Kubernetes, Terraform, Ansible, observability, cloud infrastructure, reliability engineering, incident response, and security basics — to a single cohesive operational scenario.

Working from synthetic operational data (all data fictional, created for learning purposes), I produced 18 professional evidence artifacts covering:

- Service inventory and dependency mapping for an 8-service distributed platform
- Cloud infrastructure review across a 3-zone, 2-VPC synthetic cloud environment
- Kubernetes cluster review for resource limits, namespace isolation, and deployment risk
- Terraform and Ansible automation review for state drift, idempotency, and secrets hygiene
- Observability audit with gap analysis for log, metric, alert, and dashboard coverage
- SLI and SLO specifications for three critical user journeys with error budget calculations
- Incident triage, timeline, and blameless postmortem for a simulated major incident
- Security review covering IAM, secrets management, vulnerability classification, and network exposure
- Prioritized remediation roadmap synthesizing all findings across all review domains
- Executive summary for a non-technical leadership audience

**Skills demonstrated:** SLO design, error budget math, incident response, postmortem writing, security risk classification, Terraform review, Kubernetes operational review, observability gap analysis, executive communication

---

## How to Discuss It When Asked "What Did You Actually Build?"

This question comes in technical interviews and it has a right answer and a wrong answer.

**Wrong answer:** "I built a monitoring platform." (You didn't — you assessed a synthetic one.)

**Wrong answer:** "Nothing, it was just a simulation." (Undersells genuine work and genuine skill demonstration.)

**Right answer:** "I didn't build the platform — OpsBridge is a pre-built synthetic scenario. What I built are the evidence artifacts: the runbooks, the SLO specifications, the postmortem, the security review, the executive summary. Those are real documents that required real judgment to produce. I can show you any of them and walk you through the thinking behind them."

If you have a portfolio or GitHub link, offer to share it. The artifacts speak for themselves more than any verbal description can.

---

## How to Turn Weaknesses Into Learning Demonstrations

Every capstone has areas where the learner's work is weaker or where they found the material harder. Interviewers respect honest reflection much more than defensive claims of perfection.

**Pattern to use:** "The area I found most challenging was [X]. Here's why it was difficult: [explanation]. Here's what I would do differently with what I know now: [reflection]."

**Example for SLO definition difficulty:**
> "I found the SLO target selection difficult — not the math, but the judgment. I had to decide what '99.9%' actually meant for the user, which required reasoning about the error budget in real terms: how many failed logins per month is acceptable? I initially picked 99.99% because it sounded better, then I looked at the synthetic historical data, saw that 99.93% was the observed attainment, and realized 99.99% was aspirational rather than achievable. That forced me to think about what the target is actually for — and I ended up with a more grounded answer."

This kind of reflection is exactly what strong interviewers are looking for. It shows metacognition, intellectual honesty, and the ability to learn from the work.

---

## Preparing for the Interview Defense

The `evidence/interview-defense-notes.md` artifact is specifically for this purpose. Before any interview where you plan to discuss the capstone, review these notes. You should be able to answer the following without referring to any document:

- What OpsBridge is and what it does (30-second version)
- What the three critical user journeys are
- What the SLO target is for the API and why you set it there
- What the error budget was and whether it was healthy at the time of assessment
- What the simulated incident was, how it was classified, and the top three contributing factors in the postmortem
- What the most significant security finding was and how you prioritized it
- What the top three items in the remediation roadmap are and why they are sequenced that way

If you cannot answer these from memory, you are not ready for the interview defense phase. Return to your evidence artifacts and practice talking through them aloud.
