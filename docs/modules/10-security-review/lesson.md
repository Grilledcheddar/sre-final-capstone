# Module 10: Security Review

## Learning Objectives

By the end of this module you will be able to:

1. Perform an IAM review: identify who has access to what, apply the principle of least privilege, and flag permission grants that require investigation.
2. Conduct a secrets review: identify rotation gaps, anomalous access patterns, and secrets stored in unsafe locations.
3. Classify vulnerabilities by CVSS severity and prioritize remediation based on exploitability and exposure.
4. Review network exposure configuration: distinguish intended public access from unintended exposure.
5. Detect anomalies in audit logs: after-hours access, repeated authentication failures, and privilege escalation events.
6. Build and maintain a risk register: score risks by likelihood and impact, and assign remediation ownership.
7. Explain the difference between a compensating control and a remediation, and use each appropriately.

---

## Plain-English Explanation

### IAM Review: Who Has Access to What

IAM stands for Identity and Access Management. An IAM review answers the question: does every user, service account, and role have exactly the access it needs — no more, no less?

The guiding principle is **least privilege**: every principal (human or machine) should hold only the minimum permissions required to perform their intended function. Excess permissions are not just wasteful — they are a liability. A user account with admin access that is compromised gives an attacker admin access.

In the OpsBridge environment, the audit log records every permission grant and every sensitive action. During an IAM review, you look for:

- **Privilege escalation events**: A user who was a regular contributor yesterday is now an admin today. Who approved this? Is it documented in a ticket?
- **Permission grants outside normal business hours**: Granting admin access at 02:14 UTC on a Tuesday is unusual. If a legitimate engineer granted it at that time, it should be documented. If not, it may indicate account compromise.
- **Stale access**: Users who no longer work on a service but retain access to its secrets and configuration.
- **Over-broad permissions**: A service account that reads from the secrets store, writes to the database, and can deploy containers — when it only needs to read from one secret.

When reviewing `audit-log.jsonl` for SYN-INC-001 and its context, focus on events of type `permission_grant`, `secret_access`, and `login_failure`. Each anomaly must be documented, classified, and triaged.

---

### Secrets Review: Rotation, Access, and Storage

Secrets — API keys, database passwords, TLS certificates, service tokens — are among the highest-value targets in any system. A secret review asks three questions:

1. **Are secrets being rotated?** A secret that has not been rotated in 90 days may be in use by an attacker who obtained it months ago without detection. Regular rotation limits the useful life of a compromised secret.

2. **Are access patterns normal?** A secret that is accessed 8 times per day suddenly accessed 200 times is an anomaly. A secret accessed at 02:14 UTC by a user not on the on-call rotation is an anomaly. Anomalies are not necessarily incidents — they are leads that must be investigated and either explained or escalated.

3. **Are secrets stored safely?** Secrets should be stored in a dedicated secrets manager, not in environment variable files, version control, configuration files, or spreadsheets. If `audit-log.jsonl` shows secrets being accessed via a path that suggests flat file storage rather than a secrets manager, that is a finding.

In the OpsBridge audit log, the `user_alpha` event at 02:14 UTC — accessing the secrets store outside business hours — does not automatically mean a breach. `user_alpha` may have been on call. The investigation must determine: was `user_alpha` on the on-call rotation that night? Did any deployment or incident require secrets access at that time? If no legitimate explanation exists, the finding must be escalated to `security_reviewer`.

---

### Vulnerability Review: CVEs, CVSS Scores, and Patch Timelines

A vulnerability is a weakness in software or configuration that can be exploited by an attacker. The Common Vulnerabilities and Exposures (CVE) system assigns each known vulnerability a unique identifier (e.g., CVE-2026-11247). The Common Vulnerability Scoring System (CVSS) provides a numerical score from 0.0 to 10.0 indicating severity.

**CVSS severity tiers:**
- **Critical (9.0–10.0)**: Exploitable remotely with no authentication required; typically results in full system compromise. Patch within 24–72 hours.
- **High (7.0–8.9)**: Significant impact; exploitable with minimal difficulty. Patch within 7–14 days.
- **Medium (4.0–6.9)**: Limited exploitability or limited impact; mitigating controls may suffice in the short term. Patch within 30 days.
- **Low (0.1–3.9)**: Minimal impact; low urgency. Patch in the next maintenance cycle.

The OpsBridge container registry contains an older image (`opsbridge-api:v2.0.9`) with a known critical CVE. The image scanner is also disabled, meaning new images are not being checked for vulnerabilities as they are pushed. This combination — unscanned registry and known critical CVE in a stored image — requires immediate action.

**Why old images in the registry matter:** An image in the registry can be deployed at any time. If `opsbridge-api:v2.0.9` is still pullable, any engineer can deploy it — perhaps accidentally, perhaps via a rollback — and bring that critical CVE into production. Removing or quarantining old vulnerable images limits the blast radius.

---

### Network Exposure Review: Intended vs. Unintended Public Access

Not every service should be publicly reachable. A network exposure review maps what is actually reachable from the internet (or from other network segments) against what should be reachable.

For OpsBridge, the `network-exposure.csv` file records every service, its intended exposure level (public, VPN-only, internal-only), and its actual exposure (the firewall rules currently in effect).

Findings to watch for:

- **SSH (port 22) open to 0.0.0.0/0 on ops-node-01**: SSH should never be open to the entire internet. Even with key-based authentication, an open SSH port is a target for brute-force attacks, credential stuffing, and zero-day exploitation. The correct control is to restrict SSH access to the VPN CIDR — so only engineers connected to the VPN can attempt an SSH session.

- **Object storage with public read enabled (SYN-CR-006)**: Public read on an object storage bucket means anyone on the internet can list and read the contents. Unless this bucket is intentionally serving a public asset (e.g., a static website), this is an unintended exposure. Remediation is straightforward: disable public read and audit the access logs to see who has read the contents.

- **Internal services with public endpoints**: A service that was temporarily made public for debugging and never reverted to internal-only is a common finding. Every public endpoint is an attack surface.

---

### Audit Log Review: Anomaly Detection

An audit log is a chronological record of actions taken in a system — who did what, when, from where. Audit logs are the primary evidence source for both security investigations and incident postmortems.

Anomaly detection in audit logs is not automated pattern matching — it is a human judgment process that compares observed events against expected behavior. Common anomaly categories:

**After-hours access:** Actions taken outside business hours are not automatically suspicious, but they require explanation. On-call engineers work at all hours. Automated systems access secrets and APIs continuously. But a human user who does not appear on the on-call schedule accessing high-value resources at 02:14 UTC is worth investigating. The investigation question is: "Is there a legitimate operational reason for this access?"

**Repeated authentication failures:** Three consecutive login failures by `user_beta` may indicate: forgotten password (benign), phishing attempt on the account (suspicious), or credential stuffing attack (suspicious). The response is to lock the account (which `user_beta`'s account was) and investigate the source of the failures — were they from the user's known IP range, or from an unfamiliar IP?

**Privilege escalation:** `user_beta` was granted admin access to `ticket-service` by `platform_lead`. This is documented in the audit log. The review questions are: is this grant justified by an operational need? Is it documented in a ticket? Is the access scoped correctly (admin access to one service, not all services)? Is there a plan to revoke it when the need passes?

**Unexpected API access patterns:** A service account that accessed one endpoint 50 times per day last week and is now accessing 20 different endpoints at 500 times per day suggests the account may be compromised or the service has been modified unexpectedly.

---

### Risk Register: Scoring and Prioritization

A risk register is a structured list of identified risks, each scored by likelihood and impact, with an assigned owner and remediation plan.

**Scoring:**
- **Likelihood (1–5)**: How probable is this risk materializing in the next 30–90 days? 1 = very unlikely; 5 = very likely.
- **Impact (1–5)**: If this risk materializes, how bad is the outcome? 1 = negligible; 5 = catastrophic (data breach, regulatory penalty, complete service loss).
- **Risk score**: Likelihood × Impact. Range 1–25. Scores above 15 are high priority; 8–15 medium priority; below 8 lower priority.

**Prioritization:** When two risks have the same score, prioritize by: which is easier to fix (low effort, high value first), which has an existing compensating control (lower urgency), and which is regulatory in nature (compliance deadline may drive urgency regardless of score).

For OpsBridge, the risk register will contain at least six entries (SYN-RISK-001 through SYN-RISK-006) covering: public object storage read, SSH open to internet, after-hours secret access, user_beta authentication failures, disabled image scanner, and critical CVE in registry image.

---

### Compensating Control vs. Remediation

A **remediation** is the action that eliminates the vulnerability or risk. Restricting SSH port 22 to the VPN CIDR is a remediation — after it is done, the risk no longer exists in its current form.

A **compensating control** is an interim measure that reduces the risk while the remediation is being prepared. For example: before restricting the SSH firewall rule (which requires a change review and a maintenance window), the team could enable SSH connection logging and alerting on all connection attempts. This does not fix the exposure, but it ensures the team will know if the open port is exploited while remediation is being planned.

Compensating controls are not permanent solutions. Every compensating control should have a target date by which the remediation replaces it. A compensating control that runs for 18 months without a remediation is not a control — it is an accepted risk that has been forgotten.

---

## Why This Matters for SRE Work

Security is not a separate team's problem. SREs operate the systems that hold sensitive data and serve real users. An SRE who does not review security posture is operating a production system with unknown risk exposure.

SREs are often the first to notice security anomalies because they are the ones with access to audit logs, monitoring dashboards, and deployment records. The discipline of reviewing security posture during normal operations — not just after an incident — is what separates a reactive SRE from a mature one.

The OpsBridge security review in this module is not a one-time exercise. In production, security reviews happen quarterly (or after every major change), with continuous monitoring for the anomalies covered in this lesson.

---

## Mental Model

Think of the security review as a four-layer examination:

**Layer 1 — Identity**: Who can get in? (IAM, auth logs, credential management)
**Layer 2 — Access**: What can they touch once they are in? (permissions, least privilege, secrets)
**Layer 3 — Exposure**: What can reach the system from outside? (network rules, public endpoints)
**Layer 4 — Patching**: Are the components the system runs on known to be vulnerable? (CVEs, image scanning)

A gap at any layer is a finding. Gaps at multiple layers that interact with each other — for example, an open SSH port (Layer 3) plus an unrotated SSH key (Layer 2) — compound into a higher-severity finding than either would be alone.

---

## Common Mistakes

**Mistake 1: Classifying all findings as high severity.**
Not all findings are equal. An open SSH port on a development node is lower severity than the same port open on a production node that holds customer data. The risk register forces you to think about likelihood and impact separately before combining them into a score.

**Mistake 2: Recommending immediate decommission without investigation.**
The staging database (SYN-CR-008) may contain anonymized production data. Decommissioning it without auditing its contents first could destroy data that is needed for compliance or incident investigation. Investigate before acting on a finding that involves data.

**Mistake 3: Accepting "probably fine" as a resolution for anomalies.**
The `security_reviewer` saying "the user_alpha 02:14 UTC access is probably fine" is not a documented resolution. Every anomaly in the audit log must be either explained (with supporting evidence) or escalated. "Probably fine" is not evidence.

**Mistake 4: Prioritizing remediations by how easy they are, not by risk.**
Fixing the CDN cache headers (low risk, easy fix) before restricting the SSH firewall rule (high risk, medium effort) is the wrong priority ordering. Always lead with high-risk findings, even if they take more effort.

**Mistake 5: Not setting review timelines for compensating controls.**
A compensating control without a target remediation date becomes permanent by default. Every compensating control must have: what it covers, who owns the remediation, and when the remediation must be complete.

---

## Evidence You Must Produce

1. **`SECURITY_REVIEW_TEMPLATE.md`** (completed): Summary of all findings, classified by severity, with recommended action for each.
2. **`RISK_REGISTER_TEMPLATE.md`** (completed): SYN-RISK-001 through SYN-RISK-006, scored with likelihood, impact, and risk score.

Both artifacts are required for the Final Evidence Packet (Module 12).

---

## Summary

A security review is a structured examination of a system's identity management, secrets handling, vulnerability posture, network exposure, and audit behavior. For OpsBridge, the review reveals seven findings: a public-read storage bucket, an open SSH port, after-hours secret access, repeated authentication failures, an unexplained admin grant, a disabled image scanner, and a critical CVE in the container registry. Each finding must be classified, scored in the risk register, and assigned a remediation action with an owner and timeline. The core skill is not finding the vulnerabilities — it is prioritizing the right response to each one.

---

## Security Review Quick Reference

```
IAM Review:
  - Who was granted permissions in the last 30 days?
  - Are any accounts over-privileged for their current role?
  - Are any permission grants undocumented?

Secrets Review:
  - When were secrets last rotated?
  - Are there anomalous access patterns in the audit log?
  - Are any secrets stored in flat files or version control?

Network Exposure:
  - Which ports and services are publicly reachable?
  - Is each public exposure intentional and documented?
  - Are management interfaces (SSH, admin panels) restricted to trusted CIDRs?

Vulnerability Review:
  - What CVEs are present in running images?
  - Is the image scanner enabled and current?
  - Are old vulnerable images still pullable from the registry?

Audit Log Review:
  - After-hours access events: explained or escalated?
  - Authentication failures: source IP investigated?
  - Privilege escalation: documented in a ticket?

Risk Register:
  - Every finding has: risk_id, description, likelihood (1-5), impact (1-5),
    risk_score (L × I), owner, remediation, target_date.
```
