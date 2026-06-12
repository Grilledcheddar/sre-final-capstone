# Module 13 Solution: Final Presentation and Interview Defense

---

## Complete Answer: Sample STAR Responses for All 5 Practice Questions

---

### Q1: "Walk me through a time you had to respond to an incident."

**Situation:** I was the on-call SRE for OpsBridge, a synthetic multi-service platform with 8 services, during a structured operations simulation.

**Task:** At 2026-06-12T02:03:00Z, automated monitoring detected a 503 error rate of 41% on opsbridge-api, the platform's primary API gateway serving user-facing traffic. As sre_oncall, I was responsible for detection, investigation, mitigation, and documentation.

**Action:** I acknowledged the alert at 02:14:00Z, an 11-minute detection-to-acknowledgment gap. I checked pod logs for opsbridge-api and identified that pods running the v2.4.1 deployment were receiving traffic before passing their readiness checks. The readiness probe was absent from the updated manifest. I made the decision to roll back rather than patch forward, because the root cause was a deployment artifact issue, not a code bug. I executed `kubectl rollout undo deployment/opsbridge-api` at 02:38:00Z.

**Result:** Service was restored at 02:39:00Z. Total incident duration was 36 minutes. Error budget consumed was 87 of 216 available minutes for the 30-day window. The postmortem produced one primary action item: add readiness probe validation as a mandatory gate in the CI/CD deployment pipeline, enforced as policy-as-code so the same class of error cannot deploy silently.

---

### Q2: "How did you determine which services were most critical?"

**Situation:** The OpsBridge platform has 8 services spanning API gateway, authentication, event streaming, data processing, storage, background jobs, internal monitoring, and a deprecated debug service.

**Task:** I needed to assign criticality tiers to each service to prioritize reliability investment, SLO targets, and incident response focus.

**Action:** I built the service inventory and dependency map from the synthetic platform documentation. I used two criteria to assign tiers: blast radius (how many other services or users are affected if this service fails) and replaceability time (how quickly could the service be restored or rerouted around). opsbridge-api (SYN-SVC-001) is Tier 1 because it is the user-facing entry point and has direct dependencies on opsbridge-db and opsbridge-cache — a failure here immediately affects end users. opsbridge-auth (SYN-SVC-002) is also Tier 1 because all authenticated requests flow through it. opsbridge-debug (SYN-SVC-008) is Tier 4 because it is internal-only, serves no user traffic, and is scheduled for decommission.

**Result:** The tier assignments drove SLO target differentiation: Tier 1 services have 99.5% availability targets; Tier 3 and 4 services have 99.0% targets or none at all. The blast-radius analysis also informed the postmortem finding: opsbridge-db is the highest-risk single point of failure, because it is depended upon by three Tier 1 and Tier 2 services but has no high-availability configuration.

---

### Q3: "What would you do if your SLO burn rate alert fired at 2 AM?"

**Situation:** This is a scenario about SLO operations knowledge. In the OpsBridge context, the burn rate alert would fire if the error rate on opsbridge-api exceeded the threshold that would exhaust the 30-day error budget before the window closes.

**Task:** As on-call SRE, I need to assess severity, decide whether to escalate, and determine whether to mitigate immediately or monitor.

**Action:** First, acknowledge the alert to stop escalation timers. Second, identify which service triggered the alert and pull the current burn rate and remaining budget: at what rate is budget being consumed, how much is left, and is the rate accelerating or stable? Third, apply the decision rule: if budget remaining is less than 20% and the burn rate is accelerating, page platform_lead and begin immediate mitigation. If budget has margin and the burn rate is stable or declining, set a 30-minute re-check alarm and monitor. Mitigation options for opsbridge-api include: rollback to the last known-good deployment, scale up replicas to absorb load, or temporarily disable non-critical features to reduce error surface. Fourth, write an initial status update stating what is known, what is being investigated, and when the next update will come.

**Result:** The goal is to make a correct decision quickly and document the reasoning, not to fix the problem in 60 seconds. A burn rate alert at 2 AM that gets acknowledged, assessed, and either mitigated or consciously held is a successful on-call response. An alert that goes unacknowledged or that triggers an undocumented fix is not.

---

### Q4: "How did you identify security risks in this platform?"

**Situation:** As part of the OpsBridge capstone, I conducted a security review of the synthetic platform covering IAM permissions, secrets management, network exposure, audit log anomalies, and container security.

**Task:** Identify and classify security risks by likelihood and impact, produce a risk register with remediation recommendations, and identify any immediate-action items.

**Action:** I reviewed IAM configurations and found that user_alpha had write access to the production database without a documented business reason — flagged for review. I checked secrets management and found that two service credentials had no rotation configured. For network exposure, I found that the ingress gateway had port 22 (SSH) open to the public internet (SYN-RISK-002), and that the object storage bucket opsbridge-media-store had public read access with no intended public audience (SYN-RISK-001). I scored each risk using likelihood × impact on a 1–5 scale: SYN-RISK-001 scored 16 (4×4), SYN-RISK-002 scored 15 (3×5). Both were classified as critical. I reviewed audit logs and found two anomalous entries: user_beta accessed the production secrets store outside of their normal access pattern, and sre_oncall executed a privilege escalation command not documented in any runbook.

**Result:** The security review produced a risk register with 6 entries, 2 critical and 4 high. Recommended immediate actions: disable public read on opsbridge-media-store, restrict SSH access to the VPN CIDR, rotate the two credentials without rotation configured. Target date for critical remediations: 2026-06-19.

---

### Q5: "What is one thing you would do differently if operating this in production?"

**Situation:** This question is about learning and reflective improvement. Based on the capstone and specifically on SYN-INC-001, there is a clear operational gap I would close.

**Task:** Identify one specific, defensible change with a clear rationale.

**Action:** I would implement readiness probe validation as a hard gate in the CI/CD pipeline before any deployment artifact reaches the staging or production environment. The root cause of SYN-INC-001 was a missing readiness probe in the v2.4.1 deployment manifest. The postmortem produced this as a recommendation. In a real production environment, a recommendation is not enough — the same oversight can recur the next time a manifest is modified under time pressure. A policy-as-code gate (for example, using OPA/Gatekeeper in a Kubernetes environment) would reject the deployment before it ever reaches a pod, not after 40% of traffic starts failing.

**Result:** This change would have prevented SYN-INC-001 entirely. The 36-minute incident, the 87 minutes of error budget consumed, and the user-facing 503 errors would not have occurred if the deployment had been blocked at the pipeline gate. The change is low-cost (a policy check at deploy time) and high-value (prevents an entire class of deployment failures).

---

## Reasoning Path

**Lead with impact, then explain your reasoning.**

The common failure pattern in SRE interview answers is spending too long on context. The interviewer already knows roughly what an incident is. They do not need three minutes of background before you get to what you did. Lead with the action: "I acknowledged the alert, checked the pod logs, identified a missing readiness probe, and executed a rollback." Then explain why you made each choice. Then state the outcome.

**State the synthetic nature once, not repeatedly.**

When introducing the capstone for the first time in an interview, say: "This was a structured SRE simulation using synthetic data — I was acting as on-call SRE for a fictional platform called OpsBridge." Say this once, in the Situation section of your first STAR answer. Do not repeat it. Do not preface every subsequent answer with "of course this was a simulation." The skills demonstrated are real regardless of the data source.

**Know your depth on each artifact.**

For each of the 18 artifacts, be able to answer three questions without looking at the file: what did I find, what decision did I make or recommend, and what would I do differently in a real environment? If you cannot answer those three questions without opening the file, review the artifact one more time before your interview.

---

## Evidence References

All five STAR answers are grounded in artifacts from `labs/evidence/`:

- Q1: `labs/evidence/10-incident-timeline/`, `labs/evidence/12-postmortem/`
- Q2: `labs/evidence/01-service-inventory/`, `labs/evidence/02-dependency-map/`
- Q3: `labs/evidence/08-sli-slo-spec/`, `labs/evidence/09-error-budget-review/`
- Q4: `labs/evidence/13-security-review/`, `labs/evidence/14-risk-register/`
- Q5: `labs/evidence/12-postmortem/`, `labs/evidence/16-remediation-roadmap/`

---

## Common Wrong Approaches

**"I did not build anything real" as the first sentence.** This immediately frames the capstone as valueless. The interviewer will agree with you and move on. Never let this be the first thing you say about the project.

**Spending 5 minutes on context before reaching the action.** In a 45-minute interview with 5 questions, you have roughly 7 minutes per answer including interviewer follow-up. A 5-minute Situation section leaves 2 minutes for Action and Result. The interviewer learns about what the system was but not about what you did.

**Answering a different question than the one asked.** If the interviewer asks "how did you identify security risks," they want to know about your methodology and findings, not the incident you responded to. Stay on topic. If two answers overlap, address the overlap briefly: "This connects to the incident response question, but the security finding I want to focus on here is the network exposure issue."

**Claiming more than the simulation supports.** Do not say "I deployed the platform." You analyzed a synthetic platform. Do not say "I fixed the security vulnerability." You identified it and recommended remediation. Be precise about the verb. Analyzed, identified, recommended, documented, produced — these are accurate. Deployed, fixed, built, operated — these are not accurate for this capstone.

---

## What a Strong Portfolio Answer Looks Like

A strong portfolio answer is concise, evidence-backed, shows judgment, and includes what you would do differently.

Concise: under 3 minutes, no filler sentences.

Evidence-backed: cites specific artifacts, timestamps, service names, or data points — not vague claims.

Shows judgment: explains why you made each decision, not just what you decided. "I chose to rollback rather than patch forward because the root cause was a manifest issue, not a code bug" is judgment. "I ran the rollback command" is execution.

Includes what you would do differently: every strong answer acknowledges one limitation or improvement. This is not weakness — it is the mark of an engineer who learns from operational experience.

Does not claim more than was actually done: the capstone was a simulation. The skills are real. State both facts clearly and let the work speak for itself.
