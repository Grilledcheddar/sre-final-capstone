# Lab 10: Security Review — OpsBridge

## Goal

Conduct a structured security review of the OpsBridge platform using the audit log, vulnerability data, and network exposure data from `labs/sample-data/`. Identify all findings, build a risk register, and complete the security review template. All artifacts must be portfolio-quality and internally consistent with the scenario data.

---

## Prerequisites

- Completed Module 09 (Incident Response Drill) — audit logs are used in both incident investigation and security review.
- Access to `labs/sample-data/audit-log.jsonl`, `labs/sample-data/vulnerabilities.csv`, and `labs/sample-data/network-exposure.csv`.
- Familiarity with the seven OpsBridge services (SYN-SVC-001 through SYN-SVC-008) from Module 01.
- `python tools/capstoneops.py security` must complete without error before beginning the lab steps.

---

## Synthetic Data Notice

All data in this lab is synthetic. The audit log entries, usernames (`user_alpha`, `user_beta`, `sre_oncall`, `platform_lead`, `security_reviewer`), vulnerability identifiers, and network configurations are constructed to reflect a realistic security posture. No real credentials, IP addresses, or cloud account identifiers appear in the sample data. The domain `opsbridge.example.test` and its subdomain `api.opsbridge.example.test` are synthetic and do not resolve on any real network.

---

## Scenario Recap

The OpsBridge platform has not had a structured security review in the past quarter. A review has been requested by `security_reviewer` following SYN-INC-001. The review scope covers: IAM and permission grants, secrets access patterns, vulnerability posture, network exposure, and audit log anomalies. Your task is to conduct the review, document all findings, build a risk register, and recommend prioritized remediation actions.

---

## Step-by-Step Lab

### Step 1: Run the Security Audit Tool

Run the OpsBridge security audit tool to produce a current security snapshot:

```
python tools/capstoneops.py security
```

Review the output. The tool will print:
- A count of findings by severity (HIGH, MEDIUM, LOW).
- A list of open network ports and their exposure status.
- A list of audit log anomalies detected in the last 30 days.
- The current image scanner status.
- A count of CVEs in the container registry by severity.

Do not skip this step. The tool output is part of your evidence.

---

### Step 2: Audit Log Review — Identify Anomalies

Open `labs/sample-data/audit-log.jsonl`. Each line is a JSON object representing one audit event. Fields to focus on:

- `timestamp`: When the event occurred (ISO 8601).
- `actor`: Who performed the action (`user_alpha`, `user_beta`, `sre_oncall`, `platform_lead`).
- `action`: What was done (`secret_access`, `login_failure`, `permission_grant`, `deploy`, `config_change`).
- `resource`: What was accessed (e.g., `secrets/opsbridge-db-password`, `ticket-service`).
- `outcome`: `success` or `failure`.

**Anomaly 1 — After-Hours Secret Access:**
Find the `user_alpha` event with timestamp `2026-05-20T02:14:00Z` and action `secret_access`. Record:
- The exact secret accessed.
- The outcome.
- Whether `user_alpha` appears on the on-call schedule for that night (check `sre_oncall` events for that date window).

**Anomaly 2 — Repeated Authentication Failures:**
Find all `login_failure` events for `user_beta`. Record:
- How many consecutive failures occurred.
- The timestamps of each failure.
- The account status after the failures (locked or unlocked).
- Whether the failures originated from the same IP address or different addresses.

**Anomaly 3 — Admin Permission Grant:**
Find the `permission_grant` event where `platform_lead` granted `user_beta` admin access to `ticket-service`. Record:
- The exact timestamp of the grant.
- Whether a ticket or change record exists that documents the justification for the grant.
- Whether the grant was made during business hours.

Document all three anomalies in your `SECURITY_REVIEW_TEMPLATE.md` under "Audit Log Findings."

---

### Step 3: Vulnerability Review

Open `labs/sample-data/vulnerabilities.csv`. Columns: `vuln_id`, `cve_id`, `cvss_score`, `severity`, `service`, `image`, `status`, `remediation`.

For each vulnerability:
1. Record the CVE ID, CVSS score, and severity.
2. Identify which OpsBridge service or component is affected.
3. Classify the status: `active` (currently running), `stored` (in registry but not deployed), or `mitigated`.
4. Determine the patch timeline based on severity (Critical: 24–72 hours; High: 7–14 days; Medium: 30 days; Low: next maintenance cycle).

**Key finding to locate:** Find the Critical CVE in `opsbridge-api:v2.0.9`. This image is no longer deployed (it was rolled back from SYN-INC-001 and replaced by v2.1.1), but it remains in the container registry and can be pulled. Record the CVE ID, CVSS score, and why the image's presence in the registry is still a finding even if it is not currently running.

Document all vulnerabilities in your `SECURITY_REVIEW_TEMPLATE.md` under "Vulnerability Findings."

---

### Step 4: Network Exposure Review

Open `labs/sample-data/network-exposure.csv`. Columns: `resource_id`, `resource_name`, `port`, `protocol`, `intended_exposure`, `actual_exposure`, `source_cidr`, `finding`.

Review each row. For each row where `intended_exposure` does not match `actual_exposure`, or where `source_cidr` is `0.0.0.0/0` on a management port, record:
- The resource name.
- The port and protocol.
- The intended vs. actual exposure.
- The risk (what an attacker could do with this access).
- The remediation (what specific configuration change closes this exposure).

**Key finding 1 — SSH open to internet:** Find `ops-node-01` with port 22 open to `0.0.0.0/0`. The intended exposure is VPN-CIDR only. Record the remediation: update the firewall rule to restrict source CIDR to the VPN CIDR block (`10.200.0.0/16`).

**Key finding 2 — Object storage public read:** Find `SYN-CR-006` with public read enabled. The intended exposure is internal-only. Record the remediation: disable public read on the bucket and audit recent access logs to determine whether any unauthorized reads occurred.

Document both findings in your `SECURITY_REVIEW_TEMPLATE.md` under "Network Exposure Findings."

---

### Step 5: Build the Risk Register

Using `labs/templates/RISK_REGISTER_TEMPLATE.md`, create a completed risk register with six entries: SYN-RISK-001 through SYN-RISK-006.

For each entry, fill in every column:

| Field | Description |
|-------|-------------|
| `risk_id` | SYN-RISK-001 through SYN-RISK-006 |
| `finding` | Brief description of the finding |
| `source` | Which data file the finding came from |
| `likelihood` | 1–5 (how likely to be exploited or to cause harm in the next 90 days) |
| `impact` | 1–5 (how severe the outcome if the risk materializes) |
| `risk_score` | likelihood × impact |
| `owner` | Who is responsible for remediation (`sre_oncall`, `platform_lead`, `security_reviewer`) |
| `remediation` | Specific action to eliminate or reduce the risk |
| `compensating_control` | Interim control while remediation is prepared (if applicable) |
| `target_date` | Target completion date for remediation |

**Reference scoring for the six findings:**

| Risk ID | Finding | Likelihood | Impact | Score |
|---------|---------|------------|--------|-------|
| SYN-RISK-001 | SYN-CR-006 object storage public read enabled | 3 | 5 | 15 |
| SYN-RISK-002 | SSH port 22 open to 0.0.0.0/0 on ops-node-01 | 4 | 5 | 20 |
| SYN-RISK-003 | user_alpha after-hours secret access (unverified) | 2 | 4 | 8 |
| SYN-RISK-004 | user_beta 3 failed logins; account locked | 2 | 3 | 6 |
| SYN-RISK-005 | Image scanner disabled on container registry | 3 | 4 | 12 |
| SYN-RISK-006 | Critical CVE in opsbridge-api:v2.0.9 in registry | 2 | 5 | 10 |

Do not simply copy these scores — justify each in your risk register with a one-sentence rationale for the likelihood and impact scores you assign.

---

### Step 6: Complete the Security Review Template

Using `labs/templates/SECURITY_REVIEW_TEMPLATE.md`, produce a completed security review document. Required sections:

1. **Executive Summary**: 3–5 sentences covering total findings by severity, the two highest-priority remediations, and the overall security posture assessment (Acceptable / At Risk / Critical).

2. **Audit Log Findings**: Anomaly 1, 2, and 3 from Step 2, each with classification (Immediate Action / Investigate / Accept Risk) and justification.

3. **Vulnerability Findings**: All CVEs from `vulnerabilities.csv`, classified by severity and patch timeline.

4. **Network Exposure Findings**: All unintended exposures from Step 4, with specific remediation steps.

5. **Risk Register**: Completed SYN-RISK-001 through SYN-RISK-006, either embedded or referenced from your separate risk register document.

6. **Remediation Roadmap**: Three time horizons — Immediate (this week), Short-Term (this month), Medium-Term (next quarter) — with owner and estimated effort for each action.

---

## Evidence to Save

- `labs/evidence/SECURITY_REVIEW_TEMPLATE.md` (completed)
- `labs/evidence/RISK_REGISTER_TEMPLATE.md` (completed, SYN-RISK-001 through SYN-RISK-006)

Both are required for Module 12.

---

## Validation

Run the following commands to confirm your evidence is complete and the data is parseable:

```
python tools/capstoneops.py security
```

Expected output: 15 audit events, 4 anomalous events including the user_alpha 02:14 UTC secret access; 8 vulnerabilities (1 critical, 2 high); at least 2 unintended network exposures (public storage bucket and open SSH port).

Confirm your completed templates are saved:
- `labs/evidence/security-review.md` — filled-in SECURITY_REVIEW_TEMPLATE.md
- `labs/evidence/risk-register.md` — filled-in RISK_REGISTER_TEMPLATE.md with at least 5 entries

Run the structural validator to confirm no sections are missing:
```
python tools/validate_capstone.py
```

If you see failures related to module 10, check that all 7 module files exist and that your lab.md contains all required sections.

---

## Cleanup

No infrastructure was provisioned during this lab. The `capstoneops.py security` command is read-only. Ensure your completed templates are saved to `labs/evidence/` before moving to Module 11.

---

## Production Translation

In a real security review:
- The audit log is typically terabytes in size, and anomaly detection is done with SIEM tooling (Splunk, Elastic Security, Chronicle) rather than by hand.
- CVE scanning runs continuously as part of the CI/CD pipeline and container registry lifecycle, not as a one-time manual review.
- Network exposure is checked with automated tools (cloud-provider security posture management, AWS Config rules, GCP Security Command Center) that alert when firewall rules deviate from policy.
- The risk register is maintained as a living document updated weekly by the security team, not created from scratch each quarter.
- The IAM review may cover thousands of principals and hundreds of roles — tooling like IAM Access Analyzer, Prisma Cloud, or OPA policies automate the detection of over-broad permissions.
- A finding like `user_alpha` after-hours access would trigger an automated alert through UEBA (User and Entity Behavior Analytics) before a human ever opened the log file.
