# Module 06 Challenges: Configuration and Automation Review

## Beginner Challenge

Review the Terraform plan output from `python tools/capstoneops.py automation`. Identify each change by type (add / change / destroy) and write a one-sentence risk assessment for each. Use this format:

| Change | Action | Risk | Safe to Apply As-Is? |
|--------|--------|------|---------------------|
| SYN-CR-004 | change | TLS cert rotation — low risk, documented cert renewal | Yes |
| SYN-CR-012 | change | Retention policy update — low risk, no data loss | Yes |
| SYN-CR-011 | add | WAF policy — low risk, adds defense layer | Yes |
| SYN-CR-008-staging-old | destroy | HIGH — irreversible, requires data verification and written approval | No |

Submit this table as part of your `labs/evidence/automation-review.md`.

## Intermediate Challenge

The Terraform plan shows drift on SYN-CR-007 (opsbridge-vpc-prod). Write a 200-word explanation of:

1. What drift means in the context of Terraform
2. Why applying the plan without investigating the drift first could cause an incident
3. What steps you would take to investigate the drift before proceeding
4. What change record you would expect to find if the drift was authorized

Include references to the specific synthetic resource IDs and tool commands.

## Advanced Challenge

The Ansible run has a failed task and an unsafe plaintext variable. Write a complete automation risk report covering:

1. The failed task: host affected, task name, error message, root cause hypothesis, and recommended fix
2. The unsafe plaintext variable: what variable, why it is a risk, how to move it to the secret store, and what SRE process should prevent this from happening again
3. Whether the Ansible run is safe to re-run as-is, and if not, what must be fixed first
4. A two-line summary suitable for inclusion in the executive summary from Module 12

## Stretch Challenge

The platform_lead says: "The staging DB (SYN-CR-008-staging-old) destroy is fine — I approved it verbally yesterday." Write a structured response explaining:

1. Why verbal approval is not sufficient for a production-adjacent destroy action
2. What documentation is required before the destroy can proceed (change record, data verification confirmation, approver sign-off)
3. What could go wrong if the destroy is applied without proper documentation, even if the platform_lead's approval was genuine
4. A proposed change record entry (using the format from `labs/sample-data/change-records.md`) that would constitute proper approval
