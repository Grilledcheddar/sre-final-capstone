# Cloud Infrastructure Review Template

**Synthetic Data Notice:** All resource names, account IDs, IAM roles, configurations, and example data in this template are fabricated for training purposes only. They do not represent real cloud accounts, real infrastructure, or real organizations.

---

## Purpose

Provide a structured format for reviewing cloud infrastructure changes, conducting periodic infrastructure audits, or documenting the current state of cloud resources before and after a significant change.

## When to Use This Template

- When reviewing a Terraform plan before applying (Scenario 02)
- During a quarterly cloud infrastructure audit
- Before any major infrastructure change (database resize, VPC change, IAM modification)
- When assessing risk of a change request

## Required Inputs

- Terraform plan output (for change reviews)
- Cloud resource inventory (from cloud provider console or IaC state)
- IAM policy and role documentation
- Network topology / security group definitions
- Backup and recovery configuration
- Cost report (for audits)

## Required Outputs

- Completed review table for all resource categories
- Change-control evidence with explicit recommendation (for change reviews)
- Risk list with severity ratings
- Prioritized recommendations

## Evidence Required

- Terraform plan file or cloud provider resource listing
- IAM role and policy definitions
- Security group / firewall rules
- Backup schedule and retention configuration
- Cost breakdown by resource category

## Assumptions

- Destroy operations are irreversible unless a verified snapshot or backup exists.
- IAM changes require security team review if they add `sts:AssumeRole`, admin policies, or wildcard permissions.
- Security group changes that open new ingress rules require explicit justification in the change request.

## Risks

- Unapproved destroy operations can cause data loss.
- IAM privilege escalation can be introduced subtly through policy attachments.
- Security group misconfigurations can expose internal services to the public internet.

## Decision Required

For change reviews: **Approve, Approve with conditions, or Reject?**  
State your decision in the Change-Control Evidence section.

## Owner

Assigned SRE (learner). In production, the SRE lead and security team co-own cloud reviews.

## Review Cadence

Per-change for change requests; quarterly for full infrastructure audits.

---

## Review Metadata

| Field | Value |
|---|---|
| Review date | |
| Change request ID (if applicable) | |
| Terraform plan ID (if applicable) | |
| Reviewer | |
| Environment | |
| Requested apply window | |

---

## Section 1: Resource Inventory

List all resources in scope for this review (or all cloud resources for an audit).

| resource_id | resource_type | name | region | owner_tag | consumer_tag | last_accessed | status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Status values:** active / idle / orphaned / decommissioned / unknown

---

## Section 2: Identity and IAM Review

| principal | type | policies_attached | notable_permissions | last_used | risk_notes |
|---|---|---|---|---|---|
| | | | | | |

**Notable permissions to flag:** `sts:AssumeRole`, `iam:*`, `s3:*`, `ec2:*` (wildcards), admin policies, cross-account access

**IAM Risk Assessment:**

---

## Section 3: Network Review

| security_group | resource | rule_direction | port | source_cidr | justification | risk |
|---|---|---|---|---|---|---|
| | | | | | | |

**Network Risk Assessment:**

---

## Section 4: Compute Review

| resource_id | instance_type | vcpu | memory_gb | avg_cpu_pct | p95_cpu_pct | avg_mem_pct | right_sized |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Compute Risk Assessment:**

---

## Section 5: Storage and Database Review

| resource_id | type | size_gb | encrypted | backup_enabled | last_backup | retention_days | active_consumers | notes |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

**Storage / Database Risk Assessment:**

---

## Section 6: Backup and Recovery Status

| resource_id | backup_type | schedule | last_successful | retention | recovery_tested | recovery_time_estimate |
|---|---|---|---|---|---|---|
| | | | | | | |

**Backup Risk Assessment:**

---

## Section 7: Cost Summary

| category | current_monthly_cost | prior_month_cost | change_pct | notes |
|---|---|---|---|---|
| | | | | |

**Total monthly cost:**  
**Cost risk assessment:**

---

## Section 8: Change-Control Evidence (For Change Reviews)

Complete this section when reviewing a specific change request.

**Change request ID:**  
**Requested by:**  
**Change description:**  

**Operation-by-operation assessment:**

| operation | resource | reversible | risk_level | finding |
|---|---|---|---|---|
| destroy | | no | | |
| modify | | yes/no | | |
| create | | yes | | |

**Consumer tag check:** (Were all resources checked for consumer tags?)  
**Snapshot/backup check:** (Is a current backup available for any destroyed resource?)  
**Rollback plan:**  

**Recommendation:**  
[ ] Approve  
[ ] Approve with conditions  
[ ] Reject — additional validation required  

**Conditions (if conditional approval):**

1.  
2.  
3.  

---

## Section 9: Identified Risks

| risk_id | description | category | severity | recommendation |
|---|---|---|---|---|
| | | | | |

---

## Section 10: Recommendations

| priority | recommendation | addresses | effort | owner |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |

---

## Final Review Checklist

- [ ] All resource categories are reviewed — no section left blank
- [ ] IAM changes (if any) are explicitly assessed for privilege escalation
- [ ] All destroy operations have a rollback / recovery plan documented
- [ ] Security group changes are assessed for direction (open vs. close) and source CIDR
- [ ] Consumer tags on resources being destroyed have been verified
- [ ] An explicit recommendation (Approve / Approve with conditions / Reject) is stated
- [ ] All risks have a severity rating and a recommendation

---

## Example Row (Synthetic Data)

**Change-Control Operation Assessment:**

| operation | resource | reversible | risk_level | finding |
|---|---|---|---|---|
| destroy | aws_db_instance.ops-staging-db-old | no | medium | Consumer tag `consumer: opsbridge-staging-etl` found; ETL runs 2026-06-07 — confirm ETL has been updated before destroying |
