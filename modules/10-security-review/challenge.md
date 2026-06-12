# Module 10 Challenges: Security Review

Work through each challenge in order. Use `labs/sample-data/audit-log.jsonl`, `labs/sample-data/vulnerabilities.csv`, and `labs/sample-data/network-exposure.csv` as your primary data sources.

---

## Beginner Challenge

**Prompt:**

The OpsBridge audit log for the past 30 days contains three anomalies that require a classification decision:

1. **Anomaly A — `user_alpha` secret access at 02:14 UTC on 2026-05-20**: `user_alpha` accessed the secret `opsbridge-db-password` outside business hours. The access was successful. `user_alpha` is not listed on the on-call schedule for that date.

2. **Anomaly B — `user_beta` three consecutive login failures**: `user_beta` failed to authenticate three times within a 4-minute window at 09:47 UTC on 2026-05-18. The account was automatically locked after the third failure. All three attempts originated from `user_beta`'s registered workstation IP.

3. **Anomaly C — `user_beta` admin grant on `ticket-service`**: At 11:03 UTC on 2026-05-19, `platform_lead` granted `user_beta` admin-level access to `ticket-service`. No associated ticket or change record appears in `tickets.csv`.

For each anomaly, assign one of three classifications:
- **Immediate Action** — This requires a response within 24 hours regardless of explanation. Something may be actively wrong right now.
- **Investigate** — This requires follow-up within 72 hours to gather more information and determine whether a response is needed.
- **Accept Risk** — There is sufficient evidence to conclude this anomaly is benign, and no further action is required.

For each classification, write 3–5 sentences justifying your choice. Cite specific facts from the anomaly description.

---

## Intermediate Challenge

**Prompt:**

Build a complete risk register for the OpsBridge security review using `labs/templates/RISK_REGISTER_TEMPLATE.md`. Your register must contain five entries using identifiers SYN-RISK-001 through SYN-RISK-005.

Select five of the following findings and score each:

- SYN-CR-006 object storage with public read enabled
- SSH port 22 open to 0.0.0.0/0 on ops-node-01
- `user_alpha` after-hours secret access (status: under investigation)
- `user_beta` three failed login attempts (account currently locked)
- Image scanner disabled on container registry
- Critical CVE (CVSS 9.8) in `opsbridge-api:v2.0.9` stored in container registry

For each entry:

1. **Likelihood score (1–5)**: How likely is this risk to result in harm in the next 90 days? Write one sentence explaining your score.
2. **Impact score (1–5)**: How severe would the outcome be if this risk materializes? Write one sentence explaining your score.
3. **Risk score**: Multiply likelihood × impact.
4. **Owner**: Which team member (`sre_oncall`, `platform_lead`, or `security_reviewer`) is best positioned to own remediation?
5. **Remediation**: State the specific action that would eliminate or substantially reduce this risk.

After completing the register, answer: which two findings are your highest priority, and why?

---

## Advanced Challenge

**Prompt:**

Write a security remediation roadmap for OpsBridge based on the complete set of findings from the lab. The roadmap must cover three time horizons with specific, actionable items in each.

**Immediate — This Week (high risk, low to medium effort):**

For each immediate action:
- Name the finding (by risk ID if applicable).
- State the specific remediation step (a command, a configuration change, a policy action — not a vague direction).
- Name the owner.
- Estimate effort in hours.
- Explain why this cannot wait until next month.

**Short-Term — This Month (medium risk or higher effort):**

For each short-term action:
- Name the finding.
- State the specific remediation step.
- Name the owner.
- Estimate effort in hours or days.
- State any dependency on other actions (e.g., "must complete after the image scanner is re-enabled").

**Medium-Term — Next Quarter (investigation required before action, or systemic changes):**

For each medium-term action:
- Name the finding or system gap.
- Describe the investigation or systemic change needed.
- Name the owner.
- State what would cause this item to be escalated to short-term.

**Presentation requirement:** The roadmap must be formatted so that `platform_lead` or `security_reviewer` can read it in 5 minutes and understand: what is being done, who is doing it, and when it will be complete. Write it as a professional document, not as a homework answer.

---

## Stretch Challenge

**Prompt:**

After you circulate the security review findings, `security_reviewer` says the following about the `user_alpha` 02:14 UTC secret access:

> "I know user_alpha. They're probably just doing some late-night debugging. They have access to that secret legitimately. I wouldn't worry about it."

Write a structured response to `security_reviewer` — professional in tone, respectful, and clear — that explains why this finding still requires documentation and a formal investigation even if the access was authorized.

Your response must address:

1. **The principle at stake**: Why "probably fine" is not an acceptable resolution for an audit log anomaly, even when the person involved is trusted. Reference the concept of non-repudiation — the ability to prove, after the fact, that a given action was authorized.

2. **What "formal investigation" means**: The investigation does not mean accusing `user_alpha` of wrongdoing. It means: checking whether `user_alpha` was on call that night, checking whether any deployment or incident required secrets access at 02:14 UTC, and documenting the result (either "access was authorized for reason X" or "no legitimate reason found, escalate").

3. **What happens if this is not documented**: If the access was legitimate but undocumented, and later an auditor or regulator asks about 02:14 UTC secrets access, the organization has no evidence to show authorization. The investigation is as much about creating a defensible record as it is about catching a breach.

4. **The escalation threshold**: If the investigation finds no legitimate reason for the access, what happens next? Name the next step and the person responsible for it.

Write 200–300 words. Do not accuse `user_alpha`. Do not dismiss `security_reviewer`'s perspective. Make the case on process and evidence grounds.
