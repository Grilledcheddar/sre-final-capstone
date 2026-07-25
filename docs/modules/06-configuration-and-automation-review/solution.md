## Complete Answer

### Terraform Plan Findings

The plan has four changes. Three are safe to apply. One requires additional verification before proceeding.

**SYN-CR-004 (change):** TLS certificate rotation. Safe — cert renewal is a documented maintenance operation. Change record SYN-CHANGE-004 shows this was completed successfully.

**SYN-CR-012 (change):** Retention policy update from 30 to 90 days. Safe — no data loss, expands retention. Confirmed safe by the `safe: true` flag and the notes field.

**SYN-CR-011 (add):** WAF policy deployment. Safe — adds a security control, does not modify existing resources.

**SYN-CR-008-staging-old (destroy):** NOT SAFE TO APPLY without additional steps. This is an irreversible action. Required before proceeding: (1) confirm platform_lead approval in writing via a change record, (2) verify no active connections to the resource, (3) verify all data has been migrated or is intentionally discarded.

**Drift on SYN-CR-007:** The VPC was changed outside of Terraform. Do not apply the plan until the drift is investigated. If the drift represents an emergency change (e.g., a hotfix to fix a routing issue), it must be codified in Terraform before applying. Applying the plan over unresolved drift could overwrite the emergency change.

**Variables:** Both `db_password` and `api_key` correctly source from the secret store. No variable safety issues in the Terraform plan.

### Ansible Run Findings

The run has one failure, one skipped task, one warning, and was not fully idempotent.

**Failed task:** The task failed on one host. This must be investigated and fixed before the next Ansible run. Running again without a fix will produce the same failure. The error must be read carefully — is it a host-level issue (the host is unreachable or misconfigured) or a task-level issue (the task logic is wrong)?

**Skipped task:** Skipped tasks must be understood. If a task was skipped due to a `when` condition not being met, verify the condition is correct. Skipped tasks that should have run are silent failures.

**Unsafe plaintext variable:** A sensitive value is stored in plain text. This is a security violation — sensitive Ansible variables must be stored in a Vault or cloud secret store and injected at runtime, never committed to version control in plaintext. This must be remediated before the next run.

**Idempotency:** The run was not fully idempotent (tasks_changed > 0 on re-run implies state was modified). Investigate which tasks changed and verify this was intended.

## Reasoning Path

1. Run `python tools/capstoneops.py automation` — get the summary
2. Open `labs/sample-data/terraform-plan-summary.json` — read each change entry with `safe` flag
3. Identify the destroy action — flag immediately as requiring investigation
4. Check `variables_review` — all sensitive vars from secret-store: pass
5. Note drift — do not approve until investigated
6. Open `labs/sample-data/ansible-run-summary.json` — read hosts, tasks, warnings
7. Identify the failed task — flag as blocker for next run
8. Identify the plaintext variable warning — flag as HIGH security risk
9. Classify all findings and produce the AUTOMATION_REVIEW_TEMPLATE

## Evidence References

- `labs/sample-data/terraform-plan-summary.json` — primary source for Terraform findings
- `labs/sample-data/ansible-run-summary.json` — primary source for Ansible findings
- `labs/sample-data/cloud-resources.csv` — cross-reference SYN-CR-008 (staging DB, no encryption)
- `labs/sample-data/change-records.md` — verify what changes have approved records

## Common Wrong Approaches

- Approving the plan because "most changes are safe" without flagging the one unsafe destroy
- Treating the drift as a warning rather than a blocker
- Noting the plaintext variable as a "low priority" finding (it is HIGH — plaintext secrets in automation code are a credential exposure risk)
- Marking the Ansible run as "complete" without noting the failure must be remediated before re-running

## What a Strong Portfolio Answer Looks Like

A strong answer uses the following structure for each finding: (1) what was observed in the data, (2) what the risk is if left unaddressed, (3) what action is required and by when, (4) who owns the action. A strong answer also notes the relationship between findings — the staging DB destroy action and the staging DB no-encryption finding in cloud-resources.csv are related risks for the same resource class.
