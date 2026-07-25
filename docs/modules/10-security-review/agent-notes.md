# Agent Notes: Module 10 — Security Review

---

## How to Expand This Module

### Adding a Threat Modeling Exercise

The current module is a reactive review: learners respond to findings that already exist in the data. An expansion track could introduce threat modeling — a proactive exercise where learners build a data flow diagram for OpsBridge and identify potential attack paths before any vulnerability is confirmed. The STRIDE framework (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) provides a structured way to enumerate threats for each component in the diagram.

To implement this: add `labs/09-threat-model/` with a partially completed data flow diagram (`dfd-opsbridge.md`) and a threat modeling worksheet. Ask learners to complete the threat list for SYN-SVC-001 (auth service) and SYN-SVC-002 (API gateway), then score each threat using DREAD or STRIDE-with-CVSS.

### Adding a Tabletop Scenario

A tabletop is a facilitated discussion exercise where participants walk through a hypothetical security scenario to test their response processes. Add a tabletop scenario file (`labs/10-tabletop-scenario.md`) that presents: "At 03:47 UTC, the SIEM fires an alert for user_alpha accessing 47 distinct secrets in 4 minutes from an IP address not associated with any known employee workstation." The learner must write their response at each time step (T+0, T+15, T+30, T+60 minutes): who they notify, what they investigate, what containment actions they take, and when they escalate.

### Adding a SIEM Query Exercise

In production, audit log review is done with query languages (Splunk SPL, KQL, Elastic DSL). Add a supplemental exercise where learners write queries against `audit-log.jsonl` using a command-line tool (e.g., `jq`) to answer specific investigation questions: "List all secret_access events by user_alpha in the last 7 days," "Count login_failure events by actor in the last 30 days," "Find all permission_grant events occurring outside business hours (before 07:00 or after 19:00 UTC)." This bridges the module from document review to operational tooling.

---

## Sample Data Requirements

The following files must be present in `labs/sample-data/` for this module to function as written.

**`audit-log.jsonl`** — required fields per line:
- `timestamp`: ISO 8601 (e.g., `2026-05-20T02:14:00Z`)
- `actor`: string (one of: `user_alpha`, `user_beta`, `sre_oncall`, `platform_lead`, `security_reviewer`)
- `action`: string (one of: `secret_access`, `login_failure`, `login_success`, `permission_grant`, `deploy`, `config_change`, `bucket_access`)
- `resource`: string (e.g., `secrets/opsbridge-db-password`, `ticket-service`, `SYN-CR-006`)
- `outcome`: string (`success` or `failure`)
- `source_ip`: string (synthetic IP, e.g., `10.4.22.31`)

Required events that must appear in the file:
- `user_alpha` `secret_access` `secrets/opsbridge-db-password` at `2026-05-20T02:14:00Z` outcome `success`
- Three `user_beta` `login_failure` events between `2026-05-18T09:47:00Z` and `2026-05-18T09:51:00Z` from IP `10.4.18.22`
- `platform_lead` `permission_grant` on `ticket-service` to `user_beta` at `2026-05-19T11:03:00Z` outcome `success`
- Normal business-hours events for all actors to establish baseline patterns

**`vulnerabilities.csv`** — required columns:
- `vuln_id`: synthetic string (e.g., `SYN-VULN-001`)
- `cve_id`: synthetic CVE (e.g., `CVE-2026-11247`)
- `cvss_score`: float (e.g., `9.8`)
- `severity`: string (`Critical`, `High`, `Medium`, `Low`)
- `service`: string (e.g., `SYN-SVC-002`)
- `image`: string (e.g., `opsbridge-api:v2.0.9`)
- `status`: string (`active`, `stored`, `mitigated`)
- `remediation`: string

Required entry: one Critical CVE with CVSS score 9.8 in `opsbridge-api:v2.0.9` with status `stored`.

**`network-exposure.csv`** — required columns:
- `resource_id`: string (e.g., `SYN-CR-006`, `ops-node-01`)
- `resource_name`: string
- `port`: integer or string (e.g., `22`, `443`, `public-read`)
- `protocol`: string (`tcp`, `http`, `https`)
- `intended_exposure`: string (`public`, `vpn-only`, `internal-only`)
- `actual_exposure`: string (same enum)
- `source_cidr`: string (e.g., `0.0.0.0/0`, `10.200.0.0/16`)
- `finding`: string (mismatch description or empty if no finding)

Required entries: `ops-node-01` SSH port 22 with `actual_exposure: public` and `intended_exposure: vpn-only`; `SYN-CR-006` with `actual_exposure: public` and `intended_exposure: internal-only`.

---

## What Not to Change

**SYN-RISK identifiers (SYN-RISK-001 through SYN-RISK-006)**: These identifiers are referenced in the lab, challenge, solution, and will be referenced in Module 12's evidence packet. Changing the numbering or scope of any risk ID requires updating all four files.

**user_alpha timestamp (2026-05-20T02:14:00Z)**: This timestamp appears in the lesson, lab, challenge, solution, and quiz. It is also cross-referenced with the incident timeline from Module 09 (SYN-INC-001 occurred on 2026-05-22 — the user_alpha event is two days earlier, establishing that it is a separate, independent anomaly). If the timestamp changes, all references must update.

**Reference risk scores**: The risk scores in `solution.md` (SYN-RISK-002 at score 20, SYN-RISK-001 at score 15) are used as reference values in the quiz, troubleshooting guide, and challenge solutions. Changing the scores invalidates the quiz answer for Q8 and the troubleshooting explanation for Problem 5.

**VPN CIDR `10.200.0.0/16`**: This value appears in the lesson (as the correct SSH remediation CIDR), the lab (as the target for the firewall rule change), and the solution. It must match the `network-exposure.csv` value for `intended_exposure` on `ops-node-01`.

**`security_reviewer` as a named role**: This identifier appears throughout the module as the escalation destination for security findings. It corresponds to a principal in `audit-log.jsonl`. Do not rename this role without updating all file references.

---

## Quality Checklist

- [ ] `audit-log.jsonl` contains all required events with correct timestamps, actors, and outcomes.
- [ ] `vulnerabilities.csv` contains at least one Critical CVE in `opsbridge-api:v2.0.9` with status `stored`.
- [ ] `network-exposure.csv` contains both required mismatches: SSH on ops-node-01 and public read on SYN-CR-006.
- [ ] The risk register in `solution.md` has exactly six entries (SYN-RISK-001 through SYN-RISK-006) with complete scoring rationale.
- [ ] The quiz has exactly 10 numbered questions with a complete answer key.
- [ ] The troubleshooting guide has exactly 5 problems, each with Symptom, Likely Cause, Inspection Step, Fix, and Prevention sections.
- [ ] The lesson covers all seven required topics: IAM review, secrets review, vulnerability review, network exposure review, audit log review, risk register, and compensating controls.
- [ ] The lab references `python tools/capstoneops.py security` as the starting command.
- [ ] No real credentials, real IP addresses, or real cloud account identifiers appear in any file.
- [ ] The challenge has exactly four levels: Beginner, Intermediate, Advanced, Stretch.
- [ ] Evidence artifact names in the lab match what is expected in Module 12 (`SECURITY_REVIEW_TEMPLATE.md`, `RISK_REGISTER_TEMPLATE.md`).
