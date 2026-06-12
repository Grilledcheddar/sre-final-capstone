# Module 06 Lab: Configuration and Automation Review

## Goal

Review the synthetic Terraform plan and Ansible run for OpsBridge. Identify unsafe actions, drift, variable safety issues, and failed tasks. Produce a completed AUTOMATION_REVIEW_TEMPLATE.md.

## Prerequisites

- Module 02 complete (repo structure and validation)
- Module 04 complete (cloud infrastructure review — you will cross-reference cloud resources)
- `labs/sample-data/terraform-plan-summary.json` readable
- `labs/sample-data/ansible-run-summary.json` readable

## Synthetic Data Notice

All Terraform plan and Ansible run data in this lab is synthetic and created for learning purposes only. No real infrastructure changes will be made. The plan IDs, resource names, host names, and outcomes are fictional. The review skills you practice here apply directly to real Terraform and Ansible workflows.

## Step-by-Step Lab

### Step 1: Run the Automation Helper Command

```
python tools/capstoneops.py automation
```

Read the full output. Note:
- The Terraform plan ID, environment, and change counts
- Which changes are flagged as unsafe
- Whether drift was detected and on which resource
- The Ansible run statistics (hosts OK, hosts failed, tasks changed, tasks failed)
- Any warnings in the Ansible run

### Step 2: Review the Terraform Plan in Detail

Open `labs/sample-data/terraform-plan-summary.json` and review each change:

For each change in the `changes` array, record:
- Resource ID
- Action (add / change / destroy)
- What attribute is changing
- Whether the change is flagged as `safe: true` or `safe: false`
- The notes field

The destroy action on `SYN-CR-008-staging-old` is flagged `safe: false`. Before this can be approved, you must answer:
1. Is there active data in this resource that has not been backed up or migrated?
2. Are there any active connections to this resource?
3. Who owns this resource and have they confirmed it is safe to delete?
4. Is there a change record approving this destroy?

Record your answers (using the synthetic data available — assume no connections are active and platform_lead has verbally confirmed decommission is safe, but formal approval is not yet recorded).

Review the `variables_review` section. Are all sensitive variables sourced from the secret store? In this plan, both `db_password` and `api_key` source from `secret-store` — this is correct.

Review drift: SYN-CR-007 (opsbridge-vpc-prod) has drift. This means someone changed the VPC settings outside of Terraform. What was changed? (The json shows the drift resource ID but not the specific change — in a real scenario you would run `terraform plan` with verbose output or check cloud audit logs.)

### Step 3: Review the Ansible Run in Detail

Open `labs/sample-data/ansible-run-summary.json` and review:

- Which host had the failed task?
- What was the task name and error message?
- Which task was skipped and why?
- What is the warning about the unsafe variable? (A sensitive value is stored as plain text in the playbook vars — this should be moved to the secret store)
- Is the run idempotent? (Check `idempotent` field)

Record your findings. The failed task requires investigation before the next Ansible run — what needs to be fixed?

### Step 4: Classify Each Finding by Risk

Create a findings table:

| Finding | Source | Risk Level | Safe to Proceed? | Action Required |
|---------|--------|------------|-----------------|-----------------|
| Destroy SYN-CR-008-staging-old | Terraform plan | HIGH | No — requires explicit approval | Get written approval from platform_lead, verify no active data |
| Drift on SYN-CR-007 | Terraform plan | MEDIUM | No — investigate first | Identify who changed VPC and why; codify the change in Terraform |
| Ansible failed task | Ansible run | MEDIUM | No — investigate | Fix the failure before next run |
| Ansible skipped task | Ansible run | LOW | Yes with awareness | Document why it was skipped |
| Unsafe plaintext variable | Ansible run | HIGH | No — security risk | Move variable to secret store before next run |

### Step 5: Fill Out the Automation Review Template

Open `labs/templates/AUTOMATION_REVIEW_TEMPLATE.md` and complete it using your findings from Steps 1-4.

Save the completed template as `labs/evidence/automation-review.md`.

## Evidence to Save

- `labs/evidence/automation-review.md` — completed AUTOMATION_REVIEW_TEMPLATE.md
- Your findings table from Step 4

## Validation

Run:
```
python tools/capstoneops.py automation
```

Confirm you can explain every line of output. Your completed automation review should reference each finding that appears in the command output.

Cross-check with your cloud review from Module 04: SYN-CR-008 (staging DB) appeared in cloud-resources.csv as "no encryption at rest." The Terraform destroy action targets SYN-CR-008-staging-old. Are these the same resource or different? (In this synthetic dataset, treat them as related but not identical — SYN-CR-008 is the active staging DB, SYN-CR-008-staging-old is a deprecated predecessor.)

## Cleanup

No infrastructure was provisioned during this lab. The helper command is read-only. Your evidence file in `labs/evidence/` is the only output.

## Production Translation

In a real SRE organization:

- Terraform plans are reviewed via pull request — an engineer reads the plan output in the PR comment before approving merge
- The `terraform apply` command requires a separate approval step, often in a CI/CD pipeline with an explicit "apply" job that must be manually triggered
- Destroy actions in production require a change management ticket (like SYN-CHANGE-001 format) with explicit approval before the pipeline can proceed
- Drift triggers an investigation before the plan is applied — you do not apply a plan over unexpected drift without understanding what caused it
- Ansible sensitive variables are stored in a secrets management tool (like HashiCorp Vault or the cloud provider's secret store) and injected at runtime — never stored in plaintext in version control
