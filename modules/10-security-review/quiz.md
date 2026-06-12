# Module 10 Quiz: Security Review

Answer every question. For short-answer questions, write 2–4 sentences. Reference OpsBridge findings from the lab where applicable.

---

**Question 1.**
What does "principle of least privilege" mean in the context of IAM?

A. Every user should have the minimum permissions required to perform their role, and no more.
B. Only administrators should have access to production systems, and all other users should be blocked.
C. Permissions should be granted for 30-day periods and automatically expire.
D. Privileged accounts should require two-factor authentication at all times.

---

**Question 2.**
A CVSS score of 9.8 places a vulnerability in which severity tier?

A. High
B. Medium
C. Critical
D. Low

---

**Question 3.**
What is the difference between a HIGH severity vulnerability and a CRITICAL severity vulnerability?

A. HIGH affects only one service; CRITICAL affects all services simultaneously.
B. HIGH has a CVSS score of 7.0–8.9 and may require authentication to exploit; CRITICAL has a CVSS score of 9.0–10.0 and is typically exploitable remotely without authentication.
C. HIGH requires patching within 30 days; CRITICAL is waived if a compensating control is in place.
D. HIGH is detected by the image scanner; CRITICAL must be reported manually by the development team.

---

**Question 4.**
In the OpsBridge security review, `SYN-CR-006` was found to have public read enabled. What is the correct immediate remediation?

A. Delete the SYN-CR-006 bucket entirely to eliminate the exposure.
B. Disable the public-read ACL on SYN-CR-006 and audit recent access logs for unauthorized reads.
C. Rename the bucket so that its URL is no longer guessable.
D. Add a rate limit to the bucket's public endpoint to slow down automated enumeration.

---

**Question 5.**
What is a compensating control?

A. A permanent fix that eliminates the root cause of a vulnerability.
B. An interim measure that reduces risk while the full remediation is being prepared, with a defined target date for when the remediation will replace it.
C. A policy document that accepts a risk without taking any mitigating action.
D. A monitoring alert that notifies the team when a vulnerability is exploited.

---

**Question 6.**
The OpsBridge audit log shows that `user_beta` had three consecutive login failures followed by an account lock. Which of the following is the correct first step in investigating this anomaly?

A. Immediately reset user_beta's password and send them a notification.
B. Escalate to law enforcement because three login failures indicate a cyberattack.
C. Verify the source IP addresses for the three failures and determine whether they originated from user_beta's registered workstation or from an unfamiliar location.
D. Close the finding as benign because account lockout is working as designed and the account is now protected.

---

**Question 7.**
What does it mean that the image scanner is disabled on the OpsBridge container registry?

A. No new container images can be pushed to the registry until the scanner is re-enabled.
B. New images pushed to the registry are not being checked for known CVEs, meaning vulnerabilities could be introduced into the environment without detection.
C. The registry is offline and all container deployments are failing.
D. Images in the registry are automatically deleted after 30 days because the scanner is not maintaining them.

---

**Question 8.**
Two HIGH-severity findings exist in the risk register: SSH open to internet (risk score 20) and object storage public read (risk score 15). How should they be prioritized?

A. Address the object storage finding first because it is easier to fix and shows immediate progress.
B. Address both simultaneously by assigning them to different owners with the same deadline.
C. Address the SSH finding first because the risk score is higher, then address the object storage finding.
D. Defer both to the next quarter because they are infrastructure changes that require a maintenance window.

---

**Question 9.**
How do audit logs support incident investigation?

A. Audit logs automatically generate postmortems when an incident is detected.
B. Audit logs provide a timestamped record of who performed what actions, which allows investigators to reconstruct the sequence of events and identify anomalies before, during, and after an incident.
C. Audit logs replace the need for a chat transcript during incident response because they capture all communications.
D. Audit logs are only useful for security investigations and do not contain information relevant to operational incidents.

---

**Question 10.**
When should a security finding be escalated to leadership?

A. Every finding should be escalated to leadership immediately, regardless of severity.
B. Only findings that have already resulted in a confirmed data breach should be escalated to leadership.
C. A finding should be escalated to leadership when it is a HIGH or CRITICAL risk that requires a decision above the on-call engineer's authority level — for example, spending authority for emergency remediation, or regulatory notification obligations.
D. Findings should never be escalated to leadership because SREs are expected to resolve all security issues independently.

---

## Answer Key

**Q1: A** — Least privilege means each principal has exactly what they need and nothing more. Option B describes an overly restrictive policy that would prevent normal operations. Option C describes time-bounded permissions, which is a related but separate concept. Option D describes multi-factor authentication, which is an authentication control, not an authorization (least privilege) control.

**Q2: C** — A CVSS score of 9.8 is in the Critical tier (9.0–10.0). High is 7.0–8.9. Medium is 4.0–6.9. Low is 0.1–3.9. A CVSS of 9.8 indicates the vulnerability is remotely exploitable with no authentication and results in significant impact.

**Q3: B** — The CVSS score boundary distinguishes HIGH from CRITICAL. CRITICAL (9.0–10.0) vulnerabilities are typically network-exploitable with no credentials required, meaning an attacker can compromise the system from the internet without any valid account. HIGH (7.0–8.9) vulnerabilities may require local access or some form of authentication. The patch timeline differs significantly: CRITICAL within 24–72 hours, HIGH within 7–14 days.

**Q4: B** — Disabling the public-read ACL closes the exposure without destroying the bucket or its contents. Deleting the bucket (A) may destroy data that is needed. Renaming the bucket (C) is security through obscurity and does not actually close the exposure. Rate limiting (D) slows enumeration but does not prevent it — a patient attacker can still read all contents.

**Q5: B** — A compensating control is interim, not permanent. It must have a defined end date when the remediation takes over. Accepting a risk without mitigation (C) is a risk acceptance decision, not a compensating control. An alert (D) is a detection mechanism, not a control that reduces the risk of exploitation.

**Q6: C** — Verifying the source IP is the critical first step. If the three failures came from `user_beta`'s registered workstation, the most likely explanation is a forgotten password — the investigation concludes as benign and the account is unlocked. If the failures came from an unfamiliar or foreign IP, credential stuffing or account takeover is likely and the investigation escalates. Resetting the password immediately (A) without investigating the source destroys forensic information. Escalating to law enforcement (B) is disproportionate at this stage. Closing as benign (D) without investigating the source is incomplete and potentially negligent.

**Q7: B** — A disabled image scanner means new images are not checked for CVEs as they are pushed. The registry still accepts new images (A is wrong). Images are not deleted when the scanner is disabled (D is wrong). Existing deployments continue to run — the concern is that future deployments may introduce vulnerabilities that would have been caught by the scanner (C is wrong).

**Q8: C** — Prioritize by risk score. SSH open to the internet (score 20) is a higher risk than public object storage (score 15). The fact that the object storage fix is easier (A) does not override the priority of the higher-risk finding. Addressing them simultaneously (B) is acceptable if resources allow, but the SSH finding should not wait for the storage finding to be addressed first. Deferring both (D) is wrong given the HIGH risk classification of each.

**Q9: B** — Audit logs are the primary evidence source for reconstructing what happened before, during, and after an incident. They record timestamped actions by named principals, which allows the investigation to trace a causal chain. Audit logs do not generate postmortems automatically (A). They do not capture chat communications (C) — those are in the incident channel. And they are directly relevant to operational incidents, not just security investigations (D) — the SYN-INC-001 deployment event would appear in the audit log.

**Q10: C** — Escalation to leadership is appropriate when the finding requires authority or resources beyond the on-call engineer: significant spending, regulatory notification, or decisions about acceptable risk that the organization's leadership must own. Escalating everything (A) would overwhelm leadership with low-priority findings. Waiting for a confirmed breach (B) is too late for findings that can be remediated proactively. SREs are not expected to resolve all security issues independently (D) — some findings require organizational decisions.
