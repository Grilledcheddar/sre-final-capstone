# Module 10 Troubleshooting Guide: Security Review

---

## Problem 1: All Findings Assigned the Same Severity (All "HIGH")

**Symptom:**
The learner's completed `SECURITY_REVIEW_TEMPLATE.md` classifies every finding — SSH open to the internet, user_beta failed logins, image scanner disabled, user_alpha after-hours access — as HIGH severity. The risk register shows identical scores for findings that have meaningfully different risk profiles.

**Likely Cause:**
The learner applied a categorical judgment ("anything related to security = HIGH") rather than using the likelihood × impact matrix. This is a common shortcut that collapses the risk register from a prioritization tool into a flat list, which defeats its purpose.

**Inspection Step:**
Compare the learner's scores against the reference register in `solution.md`. SYN-RISK-004 (user_beta three login failures with account locked) should score lower than SYN-RISK-002 (SSH port 22 open to internet) — the login failure event has a lower impact because the account is already locked and the failures originated from the registered workstation IP. If both score equally, the learner did not apply the matrix.

**Fix:**
Return to the risk scoring section of the lesson. Re-score each finding independently: first score likelihood (1–5) with a one-sentence rationale, then score impact (1–5) with a one-sentence rationale, then multiply. The `user_beta` finding has low impact (3) because the account lock is already functioning as a compensating control. The SSH finding has high likelihood (4) because internet-facing port 22 receives automated probes continuously. These differences produce different scores.

**Prevention:**
Before assigning any score, ask: "What would actually happen if this risk materialized tomorrow?" For SSH: an attacker gains a foothold in the network — maximum impact. For `user_beta` locked account: the user cannot log in until support unlocks the account, and the account is already protected — medium impact. The imagined outcome guides the impact score.

---

## Problem 2: Recommending Immediate Decommission of SYN-CR-008 (Staging Database)

**Symptom:**
The learner's remediation roadmap includes: "Decommission the staging database SYN-CR-008 immediately — it has no encryption and is not needed." This recommendation appears in the Immediate section of the roadmap without any prior investigation step.

**Likely Cause:**
The learner identified a legitimate security finding (no encryption on the staging database) and jumped to the most aggressive remediation without considering what data the database contains, who depends on it, and whether decommissioning it could cause collateral damage.

**Inspection Step:**
Look for any investigation step before the decommission recommendation. The `solution.md` for Module 11 notes that SYN-CR-008 may contain anonymized production data used for testing and compliance. Decommissioning without first auditing the database's contents risks destroying data needed for regulatory compliance, incident investigation, or active test workloads.

**Fix:**
Move the SYN-CR-008 finding to the Medium-Term section of the roadmap, preceded by an investigation step: "Audit the contents of SYN-CR-008 — what data is stored, who accesses it, and what services depend on it — before any decommission action." If the audit finds that the database is genuinely empty and unused, decommission can proceed. If it finds anonymized production data, the team must evaluate whether that data can be safely deleted or must be archived.

**Prevention:**
Any remediation that involves deleting or decommissioning data infrastructure requires a pre-action investigation, regardless of how obvious the decision seems. The rule is: investigate before decommissioning data stores. Immediate action applies to configuration changes (firewall rules, ACLs, access revocations). Data deletion requires audit first.

---

## Problem 3: Classifying user_alpha After-Hours Access as "Accept Risk" Without Investigation

**Symptom:**
The learner writes: "user_alpha is a known team member with legitimate access to the secret. This is probably authorized and can be accepted as low risk." The classification is "Accept Risk" with no investigation plan and no documentation requirement.

**Likely Cause:**
The learner conflated trust in the person with trust in the event. "user_alpha has legitimate access" is not the same as "this specific access at 02:14 UTC was authorized for a documented reason." The audit log anomaly is about the timing and context of the access, not about whether user_alpha should have access at all.

**Inspection Step:**
Check whether the learner cited any evidence that user_alpha was on call, that an incident occurred at 02:14 UTC requiring secrets access, or that any correlated deployment or change event occurred at that time. "Probably authorized" with no supporting evidence is not a documented investigation outcome. It is an assumption.

**Fix:**
Reclassify as "Investigate." Write a specific investigation plan: (1) Check the on-call rotation log for user_alpha's status on 2026-05-20. (2) Search `incidents.csv` for any incident created or modified between 01:00 and 03:00 UTC on that date. (3) Search `tickets.csv` for any change or deployment ticket active at that time. (4) Document the investigation outcome — either "access correlated with on-call incident X: authorized" or "no correlated activity found: escalate to security_reviewer." "Probably fine" is never a documented outcome.

**Prevention:**
The test for accepting a risk is: "Do we have positive evidence that this event was authorized, or are we assuming it was because we trust the person?" If the answer is assumption, the correct classification is Investigate. Accept Risk is appropriate only when there is positive evidence of authorization (e.g., user_alpha appears on the on-call schedule, an incident ticket is open at that time, and the secret accessed matches what that incident would require).

---

## Problem 4: Risk Register Missing Compensating Controls

**Symptom:**
The learner's risk register has remediation entries for each finding, but the compensating control column is empty for all six entries. For SYN-RISK-002 (SSH open to internet), the remediation is correctly identified (update firewall rule), but there is no interim control while the firewall change goes through the change review process.

**Likely Cause:**
The learner treated compensating controls as optional and skipped them. In reality, compensating controls are critical for high-risk findings where the remediation requires a change approval process, a maintenance window, or investigation before action. During the approval period, the risk is still active — the compensating control reduces that window of exposure.

**Inspection Step:**
For each HIGH or CRITICAL risk finding, check whether a compensating control exists in the register. For SYN-RISK-002, an appropriate compensating control would be: enable SSH connection logging and alerting so that any connection attempt (successful or not) triggers an alert to `sre_oncall`. This does not close the exposure, but it ensures the team will detect exploitation immediately rather than discovering it days later.

**Fix:**
Add compensating controls for SYN-RISK-001 and SYN-RISK-002 at minimum. SYN-RISK-001 (public storage): enable access logging on SYN-CR-006 and alert on any access from outside the known CIDR range — this provides detection while the ACL change is reviewed. SYN-RISK-002 (SSH open): enable connection logging and rate-limiting on port 22, alert on failed authentication — this provides detection while the firewall rule is changed.

**Prevention:**
When writing a remediation, also ask: "What is the state of risk between now and when the remediation is complete?" If the answer is "the full risk still exists," a compensating control is needed. High-risk findings should never have an empty compensating control column — even a monitoring alert is better than no control during the remediation window.

---

## Problem 5: Remediation Roadmap Does Not Distinguish Risk Levels Across Time Horizons

**Symptom:**
The learner's remediation roadmap places the SSH firewall change in the Medium-Term section (next quarter) because "it requires a change review process," and places the image scanner re-enablement in the Immediate section because "it is a quick fix." The risk scores are inverted relative to the timeline placement — the higher-risk finding is scheduled later than the lower-risk finding.

**Likely Cause:**
The learner organized the roadmap by effort rather than by risk priority. The SSH firewall change is moderately effortful (requires a change ticket and review). The image scanner re-enablement is faster. But effort should never be the primary driver of time horizon assignment — risk level is.

**Inspection Step:**
Compare the risk scores from the register to the time horizon assignments in the roadmap. Immediate (this week) should contain the highest-risk findings regardless of effort. If a high-risk finding appears in Medium-Term without a compensating control in place, the learner has prioritized effort over risk.

**Fix:**
Move the SSH firewall change to Immediate. Even if the change review takes 3 days, the review process should start this week. Add the compensating control (connection logging and alerting) as a same-day action that runs in parallel with the change review. Move findings with lower risk scores (SYN-RISK-003, SYN-RISK-004) to the Short-Term section. Medium-Term is for systemic changes (IAM review process, secrets rotation schedule) that require design work rather than immediate action.

**Prevention:**
Build the roadmap top-down: start by listing all findings in order of risk score. Then assign each to a time horizon: scores 15+ go Immediate, scores 8–14 go Short-Term, scores below 8 go Medium-Term (unless investigation is required first, in which case the investigation itself goes Short-Term). Effort is a secondary consideration — captured in the "estimated effort" field, not used to defer high-risk items.
