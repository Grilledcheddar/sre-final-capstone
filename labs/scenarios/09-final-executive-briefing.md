# Scenario 09 — Final Executive Briefing

**Scenario ID:** SYN-SCEN-009  
**Estimated Time:** 60–90 minutes  
**Difficulty:** Advanced (synthesis)  
**Role Context:** You are the SRE lead. The platform_lead has 20 minutes on the calendar tomorrow morning for an OpsBridge platform health review. You must prepare a one-page executive summary that can be read in under 5 minutes and contains everything leadership needs to make informed decisions.

---

## Background

This is the capstone's final synthesis exercise. It requires you to integrate findings from all previous scenarios into a single coherent executive briefing. You are not generating new analysis here — you are distilling the most important findings from your completed evidence files and presenting them in a format designed for a non-technical leader.

The platform_lead's questions going into this meeting:
1. Is the platform healthy right now?
2. Are we meeting our SLO commitments?
3. What happened in May and what did we do about it?
4. What are the biggest risks I should know about?
5. What does the team need from me to improve things?

Your one-page summary must answer all five questions without requiring the reader to look at any other document.

---

## Current State (As of 2026-06-01)

- **Services monitored:** 9  
- **Services meeting SLO:** 7 of 9  
- **Services at SLO risk:** 2 (SYN-SVC-004, SYN-SVC-007)  
- **Incidents in May 2026:** 2 (SYN-INC-001 SEV-2, SYN-INC-003 SEV-3)  
- **Open security findings:** 3 (Finding A, B, C from Scenario 07)  
- **Open risk register items:** minimum 5 (from Scenario 07)  
- **Monthly cloud cost (May 2026):** $10,250 (+22% from Feb)  
- **Platform overall health:** Yellow (based on SLO risk, cost growth, and open security findings)  

---

## Synthetic Evidence Provided

You have all evidence files from scenarios 01–08. The executive summary must draw on:

| Source | Key Finding |
|---|---|
| Scenario 01 (Architecture) | Top 3 failure domains; highest blast radius service |
| Scenario 02 (Change Risk) | SYN-CR-008 conditional approval; IAM risk found |
| Scenario 03 (K8s Rollout) | SYN-INC-001 root cause; rollback decision |
| Scenario 04 (Observability) | 3 alert gaps identified; PromQL rules recommended |
| Scenario 05 (SLO Burn Rate) | SYN-SVC-004 at 71.8% budget consumption; SLO held |
| Scenario 06 (Incident Drill) | Full postmortem; 5 action items; SEV-2 confirmed |
| Scenario 07 (Security) | 3 security findings; Finding B requires immediate investigation |
| Scenario 08 (Cost/Toil) | $1,580/month savings identified; 7 hr/week toil reduction possible |

---

## Learner Task

1. Review your completed evidence files from all 8 prior scenarios.
2. Identify the single most important data point from each scenario to include in the executive summary.
3. Compose a one-page executive summary using `labs/templates/EXECUTIVE_SUMMARY_TEMPLATE.md`.
4. The summary must be self-contained, jargon-minimized, and action-oriented.
5. Select exactly 3 recommended next actions for leadership. These should be things that require leadership decision or sponsorship — not items the SRE team can do independently.
6. State the overall platform health signal (green / yellow / red) and justify it in 1–2 sentences.

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Executive Summary | `evidence/09-executive-summary.md` | `EXECUTIVE_SUMMARY_TEMPLATE.md` |

The executive summary must fit on one printed page (approximately 500–700 words). All five of the platform_lead's questions must be answered. No section may be left blank.

---

## Decision Required

**What 3 recommendations do you present to leadership?**

Your 3 recommendations must be things that require leadership involvement — approval, budget, escalation authority, or organizational decision. They should not be SRE-level technical tasks the team can do without leadership.

For each recommendation, state:
- What action you are asking leadership to take
- Why it matters (the risk if they do not act)
- The estimated effort or cost (to set expectations)
- The timeline you are recommending

---

## Hints

1. Leadership does not want to know about Kubernetes. They want to know about users, reliability, cost, and risk. Translate every technical finding into one of these four domains before writing.
2. An executive summary that leads with "we had an incident" and ends with "we fixed it" tells leadership nothing useful. Lead with the current state, then explain what happened, then tell them what you need from them.
3. The 3 recommendations to leadership should be things only leadership can do: approve a budget increase, escalate a security investigation, prioritize a roadmap item, or sponsor a process change. Do not bring them a list of tasks you are already doing.
4. "Yellow" health does not mean "bad." It means "attention needed, not emergency." Be precise: which areas are green, which are yellow, which are red.
5. One-page means one page. If your summary is three pages, you have not done the work of prioritization. Cut ruthlessly. The hardest part of an executive summary is deciding what to leave out.
6. Every number in the summary must be defensible. If you cite "$1,580/month in identified savings," you must know which optimizations that comes from and be ready to explain it in the meeting.

---

## Expected Reasoning Path

1. **Establish the opening health statement.** Overall: Yellow. Two services at SLO risk. One security finding requiring investigation. Cost growing 22% with no single approved cause. No complete outages in May.

2. **Summarize SLO compliance.** 7 of 9 services meeting SLO. SYN-SVC-004 (log-ingestion) at 71.8% budget consumed with 9 days left — escalated capacity request pending (SYN-TICK-022). SYN-SVC-007 (alertmanager-router) at 58% with 9 days left — single-replica risk.

3. **Summarize May incidents.** SYN-INC-001 (SEV-2, May 14): API service outage following deployment, 22-minute user impact, root cause resolved, 5 action items in progress. SYN-INC-003 (SEV-3, May 9): log-ingestion backpressure, self-resolved, 47 minutes of SLO budget consumed.

4. **Summarize top risks.** (1) Security Finding B: off-hours credential access by user_alpha — investigation in progress, result pending. (2) SSH exposure on ops-node-01: open since November, 6-month-old ticket not yet resolved, requires prioritization. (3) SYN-SVC-007 single-replica — no redundancy on the alert delivery path.

5. **Summarize cost.** May bill $10,250, +22% from February. Root causes identified: cross-AZ misconfiguration ($700/month) and excess log retention ($480/month). Estimated savings $1,580/month if addressed. Requires no new budget — savings from existing resources.

6. **Select 3 leadership recommendations.** (1) Approve SYN-TICK-022 capacity increase for log-ingestion — prevents SLO breach in June ($800/month cost, prevents potential escalation). (2) Authorize security investigation of Finding B (user_alpha off-hours access) — requires security team involvement and potential credential rotation affecting production. (3) Sponsor a policy requiring readiness probes in all tier-1 deployment manifests — a process governance decision that the engineering org needs a mandate from leadership to enforce.

---

## Solution Reference

**Three leadership recommendations:**

**Recommendation 1 — Approve log-ingestion capacity increase (SYN-TICK-022)**
- Action needed: Approve the $800/month resource increase for SYN-SVC-004
- Risk of inaction: SLO breach in June; log delivery delays affect on-call alerting
- Timeline: Approve by 2026-06-03 to prevent budget exhaustion before end of window

**Recommendation 2 — Authorize security investigation of off-hours credential access**
- Action needed: Approve security team engagement to investigate user_alpha's 02:14 UTC access to production DB credentials; authorize credential rotation if investigation is inconclusive
- Risk of inaction: If the access was unauthorized, production database credentials remain compromised
- Timeline: Investigation must begin today; results within 48 hours

**Recommendation 3 — Sponsor deployment readiness probe policy**
- Action needed: Endorse an engineering policy requiring readiness probes in all tier-1 service deployments, enforced by CI gate
- Risk of inaction: SYN-INC-001 class incidents remain possible in future releases
- Timeline: Policy drafted by 2026-06-07; CI gate implemented by 2026-06-14

**Overall health: Yellow**
The platform is operational and 7 of 9 services are within SLO. Attention is needed on two SLO-at-risk services, one security finding requiring same-day investigation, and a cost trend that has been unmanaged for three months. No issues are currently causing user-facing outages.

---

## Common Mistakes

- **Writing a technical summary for a technical audience.** An executive summary should not contain pod names, PromQL expressions, or kubectl commands. If it is in the summary, translate it.
- **Bringing the wrong 3 recommendations.** Recommending "fix the alert thresholds" to leadership is wrong — that is a task for the SRE team. Leadership recommendations must require leadership.
- **Leaving health as "yellow" without defining what would make it green.** Leadership will ask: "what would it take to get to green?" Have an answer ready.
- **Exceeding one page.** Length discipline is the hardest part of executive communication. Every sentence must earn its place.
- **Presenting incidents without resolution.** Leadership needs to know what happened AND what was done. "We had an incident" without "here is what we fixed and what we are preventing" leaves them with only anxiety.

---

## Portfolio Artifact Produced

Completing this scenario produces the capstone's highest-visibility artifact:
- A one-page executive summary demonstrating synthesis of all capstone findings
- Leadership communication skills: translation of technical risk into business language
- Prioritization under constraint: distilling weeks of work to what matters most

This is the artifact most likely to be shown in an interview or review as proof of SRE leadership capacity.

These artifacts map directly to the SRE competency: **"Communicates platform health to stakeholders at the appropriate level of abstraction."**
