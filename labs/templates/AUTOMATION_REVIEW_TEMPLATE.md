# Automation Review Template

**Synthetic Data Notice:** All Terraform resource names, Ansible task names, plan outputs, and example data in this template are fabricated for training purposes only. They do not represent real infrastructure code, real automation pipelines, or real organizations.

---

## Purpose

Provide a structured format for reviewing infrastructure automation artifacts — specifically Terraform plans and Ansible playbook runs — before changes are applied and as part of post-run verification. This template ensures automation changes are safe, documented, and reversible where possible.

## When to Use This Template

- When reviewing a Terraform plan before applying (Scenario 02)
- After an Ansible playbook run, to document what changed
- During automation audits to verify drift between declared and actual state
- When onboarding new automation code for review

## Required Inputs

- Terraform plan output (`terraform plan -out=plan.tfplan`)
- Terraform state file (for drift analysis)
- Ansible playbook YAML and inventory file
- Ansible run output (stdout/stderr from the last run)
- Variable files (`.tfvars`, Ansible `vars/`)

## Required Outputs

- Completed Terraform plan summary with per-resource risk assessment
- Drift analysis summary
- Variable safety check (no hardcoded secrets or credentials)
- Ansible run summary with failed task analysis
- Idempotency verification
- Recommendations

## Evidence Required

- Terraform plan output file
- Ansible run log (last run)
- Terraform `.tfvars` files (sanitized — no real credentials)
- Ansible inventory

## Assumptions

- All Terraform changes have been reviewed by at least one person before applying.
- Destroy operations require explicit approval from the platform lead.
- Ansible playbooks are expected to be idempotent — running them twice should produce no additional changes on the second run.
- Hardcoded credentials in `.tfvars` or Ansible vars files are a blocking finding.

## Risks

- Terraform destroy operations are irreversible without a backup.
- Drift between declared and actual state can cause unexpected behavior when `terraform apply` is run.
- Non-idempotent Ansible plays can cause repeated changes or failures on re-run.
- Hardcoded credentials in automation files are a security risk if the repository is accessible to others.

## Decision Required

For each Terraform plan: **Apply, Apply with conditions, or Block?**  
State your recommendation in Section 3.

## Owner

Assigned SRE (learner). In production, the platform SRE lead owns automation review.

## Review Cadence

Per-plan for Terraform changes; per-run for Ansible; quarterly for automation audits.

---

## Review Metadata

| Field | Value |
|---|---|
| Review date | |
| Terraform workspace | |
| Plan ID / filename | |
| Ansible playbook name | |
| Reviewer | |
| Environment | |

---

## Section 1: Terraform Plan Summary

**Total resources in plan:**  
**Resources to create:**  
**Resources to modify (in-place):**  
**Resources to modify (requires replacement):**  
**Resources to destroy:**  

**Per-resource risk table:**

| resource_address | operation | reversible | risk_level | finding | reviewer_action |
|---|---|---|---|---|---|
| | create | yes | | | |
| | modify | yes/no | | | |
| | destroy | no | | | |

**Risk Levels:** critical / high / medium / low / none  
**Reviewer Actions:** approve / approve-with-condition / block / investigate

**Notable flags:**
- [ ] Any destroy operations present
- [ ] Any modifications that force replacement (destroy + create)
- [ ] Any IAM resource modifications
- [ ] Any network/security group modifications
- [ ] Any database or storage modifications

---

## Section 2: Drift Analysis

Compare Terraform declared state (`terraform plan`) against actual cloud resource state.

| resource_address | declared_state | actual_state | drift_detected | drift_description | action_required |
|---|---|---|---|---|---|
| | | | yes/no | | |

**Drift Summary:**  
**Root cause of drift (if identified):**  
**Risk of applying plan over drifted state:**

---

## Section 3: Variable Safety Check

Review all `.tfvars` files and Ansible variable files for unsafe patterns.

| file | variable_name | value_type | finding | action |
|---|---|---|---|---|
| | | literal / reference / vault | | |

**Checks:**

- [ ] No plaintext passwords in `.tfvars` files
- [ ] No plaintext API keys or tokens in variable files
- [ ] Sensitive variables use `sensitive = true` in Terraform variable definitions
- [ ] Ansible secrets are stored in Vault or Ansible Vault, not plaintext vars files
- [ ] No hardcoded account IDs or ARNs that should be variables

**Variable Safety Assessment:**

---

## Section 4: Terraform Apply Recommendation

**Recommendation:**  
[ ] Apply — no issues found  
[ ] Apply with conditions — conditions listed below  
[ ] Block — blocking issue listed below  

**Conditions / blocking issues:**

1.  
2.  
3.  

**Rollback plan for this apply:**  
**Who must approve before apply:**

---

## Section 5: Ansible Run Summary

| playbook | inventory | hosts_targeted | hosts_ok | hosts_changed | hosts_failed | hosts_unreachable | run_timestamp |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Run outcome:** success / partial failure / complete failure

---

## Section 6: Idempotency Check

An idempotent playbook makes no changes when run a second time against a system already in the desired state.

**Was the playbook re-run after the initial run? (yes/no):**  
**If yes — changes on second run:**  

| task_name | changed_on_first_run | changed_on_second_run | idempotency_issue |
|---|---|---|---|
| | | | yes/no |

**Idempotency assessment:**

---

## Section 7: Failed Tasks Analysis

For each failed Ansible task, document the failure and recommended resolution.

| task_name | host | error_message | root_cause | resolution |
|---|---|---|---|---|
| | | | | |

---

## Section 8: Recommendations

| priority | recommendation | risk_addressed | effort | owner |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |

---

## Final Review Checklist

- [ ] All Terraform resources in the plan have a row in the per-resource table
- [ ] All destroy operations are explicitly reviewed and either approved or blocked
- [ ] No hardcoded credentials found in variable files
- [ ] Rollback plan is documented for any destructive change
- [ ] Ansible run summary is complete with host counts
- [ ] Idempotency was verified (or documented as not yet verified)
- [ ] All failed Ansible tasks have a root cause and resolution documented
- [ ] An explicit apply recommendation is stated

---

## Example Rows (Synthetic Data)

**Terraform Per-Resource Risk Table:**

| resource_address | operation | reversible | risk_level | finding | reviewer_action |
|---|---|---|---|---|---|
| aws_db_instance.ops-staging-db-old | destroy | no | medium | Consumer tag present (`consumer: opsbridge-staging-etl`); ETL scheduled June 7; snapshot exists but is 18 days old | approve-with-condition |
| aws_iam_policy_attachment.deploy-assume-role | modify | yes | high | Adds `sts:AssumeRole` to opsbridge-staging-deploy role; requires security team sign-off | investigate |
