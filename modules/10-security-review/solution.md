# Module 10 Solutions: Security Review

Do not read this until you have completed the lab and attempted all challenges independently.

---

## Reference Risk Register

The authoritative risk scoring for the six OpsBridge security findings. Learner scores should be close to these values; minor differences in likelihood or impact are acceptable if the rationale is clearly stated. A score that differs by more than 4 points from the reference requires a strong written justification.

| Risk ID | Finding | Likelihood | Impact | Score | Owner | Remediation |
|---------|---------|------------|--------|-------|-------|-------------|
| SYN-RISK-001 | SYN-CR-006 object storage public read enabled | 3 | 5 | 15 | platform_lead | Disable public-read ACL on SYN-CR-006; audit last 30 days of access logs for unauthorized reads |
| SYN-RISK-002 | SSH port 22 open to 0.0.0.0/0 on ops-node-01 | 4 | 5 | 20 | sre_oncall | Update firewall rule to restrict SSH source to VPN CIDR 10.200.0.0/16; disable password authentication; enable SSH connection logging |
| SYN-RISK-003 | user_alpha after-hours secret access (unverified) | 2 | 4 | 8 | security_reviewer | Confirm whether user_alpha was on call; check for correlated deployment or incident events at 02:14 UTC; document outcome; escalate if no legitimate reason found |
| SYN-RISK-004 | user_beta 3 failed logins; account locked | 2 | 3 | 6 | security_reviewer | Verify source IP for all three failures; confirm user_beta is the legitimate account holder; unlock if benign; review for credential stuffing pattern |
| SYN-RISK-005 | Image scanner disabled on container registry | 3 | 4 | 12 | platform_lead | Re-enable image scanner; block new image pushes until scanner is active; set policy to fail builds when critical CVEs are detected |
| SYN-RISK-006 | Critical CVE (CVSS 9.8) in opsbridge-api:v2.0.9 in registry | 2 | 5 | 10 | platform_lead | Quarantine or delete opsbridge-api:v2.0.9 from registry; verify no active deployments reference this image; apply patch in the next version |

**Scoring rationale for highest-priority findings:**

SYN-RISK-002 (SSH open, score 20): Likelihood is 4 because port 22 open to the internet is actively scanned by automated tooling every day. Any organization running an internet-facing Linux server with port 22 open receives thousands of automated probes per week. Impact is 5 because successful SSH compromise of ops-node-01 gives an attacker a foothold in the internal network. This is the highest-priority finding.

SYN-RISK-001 (public storage, score 15): Likelihood is 3 because the bucket URL could be discovered by a motivated attacker, but it requires knowing the bucket name. Impact is 5 because object storage often contains backups, configuration files, or sensitive data. Public read means all contents are exfiltrated without any authentication required. This is the second-highest priority.

---

## Immediate Actions: Reference Remediation Roadmap

### This Week (complete within 7 days)

**Action 1 — Restrict SSH access on ops-node-01 (SYN-RISK-002)**
Remediation: Update the firewall rule for ops-node-01 to change the SSH source CIDR from `0.0.0.0/0` to `10.200.0.0/16` (VPN CIDR). Verify the change by attempting an SSH connection from an external IP after the rule update — it must be refused. Enable SSH connection logging to capture future attempts.
Owner: `sre_oncall`
Estimated effort: 2 hours (change preparation, review, apply, verify)
Cannot wait because: Every day with this rule active, ops-node-01 is receiving automated SSH probes. A single misconfigured key or weak credential is all it takes to establish a foothold.

**Action 2 — Disable public read on SYN-CR-006 (SYN-RISK-001)**
Remediation: Disable the public-read ACL on SYN-CR-006. Pull the last 30 days of access logs for the bucket and check for requests from IP addresses outside the known OpsBridge CIDR ranges. Document whether any unauthorized reads occurred.
Owner: `platform_lead`
Estimated effort: 4 hours (ACL change: 30 minutes; access log audit: 3.5 hours)
Cannot wait because: The bucket is currently readable by anyone with the URL. If the bucket name is discovered (e.g., through a certificate transparency log, a public GitHub reference, or web crawling), all contents are immediately exfiltrable.

---

### This Month (complete within 30 days)

**Action 3 — Re-enable image scanner and quarantine opsbridge-api:v2.0.9 (SYN-RISK-005, SYN-RISK-006)**
Remediation: Re-enable the container registry image scanner. Block new image pushes until the scanner is confirmed active. Tag `opsbridge-api:v2.0.9` as quarantined and remove pull access for all non-security principals. Apply the vulnerability patch in the next planned build cycle.
Owner: `platform_lead`
Estimated effort: 1 day to re-enable scanner and verify; 2 days to quarantine and validate no active references to v2.0.9
Dependency: Scanner must be re-enabled before quarantine tagging, so the quarantine status is reflected in scanner results.

**Action 4 — Investigate user_alpha after-hours access and user_beta login failures (SYN-RISK-003, SYN-RISK-004)**
Remediation: `security_reviewer` to check the on-call schedule for `user_alpha` on 2026-05-20. Cross-reference with any incidents or deployments occurring within 2 hours of the 02:14 UTC timestamp. Document the outcome. For `user_beta`: verify the three failure source IPs, confirm the account holder identity, unlock the account if the failures are confirmed as benign, and check for pattern (same IP = forgot password; different IPs = possible credential stuffing).
Owner: `security_reviewer`
Estimated effort: 4 hours for both investigations

---

### Next Quarter (systemic improvements)

**Action 5 — Implement continuous IAM access review process**
Every 90 days, `security_reviewer` runs an audit of all permission grants in the past quarter. Any grant without a linked ticket is flagged for review. Target: every permission grant in the OpsBridge environment has a documented justification before the next quarter's review begins.
Owner: `security_reviewer`
Escalation trigger: If another undocumented admin grant appears before this process is in place, escalate to immediate action.

**Action 6 — Implement secrets rotation schedule for all OpsBridge secrets**
Define a 90-day rotation schedule for all secrets accessible via the OpsBridge secrets store. Rotation must be automated for service-to-service secrets (no human in the loop). Human-accessed secrets may use a 180-day rotation with a documented justification.
Owner: `platform_lead`
Dependency: Secrets audit (determine which secrets are in the store and which services depend on each) must complete before rotation automation is built.

---

## What Distinguishes Strong and Weak Answers

**Strong answer — audit anomaly classification:** Names specific facts from the anomaly (timestamp, actor, resource, outcome) and connects them to the classification. For Anomaly A (user_alpha), strong answer acknowledges: the absence from the on-call schedule is the primary concern, the fact that the access succeeded means whatever was accessed was obtained, and the next step is a specific investigation (check on-call log, check correlated events). Does not say "this is fine" and does not say "this is definitely a breach."

**Weak answer — audit anomaly classification:** Classifies based on gut feeling ("user_alpha is probably trustworthy") or general statements ("after-hours access is suspicious"). Does not cite specific facts. Does not identify an actionable next step.

**Strong answer — remediation roadmap:** Each action has a named owner, a specific technical step (not a direction like "fix the SSH rule" but "update source CIDR to 10.200.0.0/16"), an estimated effort, and a reason why it is in the time horizon where it is placed. Distinguishes between "easy savings" that can be done immediately and "risky changes" that require investigation first.

**Weak answer — remediation roadmap:** Lists all findings in a single flat list without time horizons. Does not distinguish between high-risk/immediate-action findings and lower-priority findings. Does not name owners. Uses directions rather than specific steps. Recommends decommissioning the staging database immediately without investigating its contents.

**Strong answer — Stretch Challenge:** Explains non-repudiation without using jargon. Makes the case on process grounds, not accusation grounds. Specifies exactly what "investigation" entails (check on-call schedule, check correlated events, document outcome) so that `security_reviewer` has a clear action to take. Names the escalation path if no legitimate reason is found.

**Weak answer — Stretch Challenge:** Either sides with `security_reviewer` ("if you know the person it's probably fine"), accuses `user_alpha` of wrongdoing, or provides a generic statement about security policy without a specific process for investigating this specific event.
