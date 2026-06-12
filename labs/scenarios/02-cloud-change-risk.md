# Scenario 02 — Cloud Change Risk Review

**Scenario ID:** SYN-SCEN-002  
**Estimated Time:** 45–60 minutes  
**Difficulty:** Intermediate  
**Role Context:** You are the on-call SRE. The platform_lead has submitted a Terraform change request and is waiting for your sign-off before applying.

---

## Background

The OpsBridge platform uses Terraform for all cloud infrastructure provisioning. All changes to production infrastructure must be reviewed by a second engineer before `terraform apply` is executed. This is enforced by the change control policy (OP-POL-004).

Today is 2026-06-01. The platform_lead has prepared Terraform plan `SYN-TF-PLAN-20260601` and opened change request `SYN-CR-008`. The plan modifies three resources and destroys one: a staging PostgreSQL instance named `ops-staging-db-old` that was decommissioned in a previous sprint.

The platform_lead believes this is a low-risk cleanup. You have been asked to review and either approve or require additional validation before the destroy proceeds.

---

## Current State

- **Change request ID:** SYN-CR-008  
- **Terraform workspace:** `staging`  
- **Plan ID:** SYN-TF-PLAN-20260601  
- **Requested by:** platform_lead  
- **Requested apply window:** 2026-06-01 14:00–16:00 UTC  
- **Target resource to destroy:** `aws_db_instance.ops-staging-db-old`  
- **Other changes in plan:** 2 security group rule modifications, 1 IAM policy attachment update  
- **Environment:** staging (not production, but staging gates production deploys)  

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|---|---|---|
| Terraform Plan | `data/terraform-plan-SYN-CR-008.txt` | Full plan output with resource diff |
| Change Request | `data/tickets.csv` (row SYN-CR-008) | Requestor, approvals, description, linked tickets |
| Cloud Inventory | `data/cloud-inventory.csv` | All cloud resources with tags and owners |
| IAM Review Notes | `data/iam-review-notes.txt` | Notes from last IAM audit on staging resources |
| Incidents History | `data/incidents.csv` | Any past incidents linked to staging DB changes |

---

## Learner Task

1. Review all provided evidence for change request SYN-CR-008.
2. For each of the 4 resource operations in the plan (1 destroy, 2 modify, 1 add), assess the risk and reversibility.
3. Verify that the destroy target (`ops-staging-db-old`) has no active connections, no recent backups worth preserving, and no undocumented consumers.
4. Check whether the security group modifications expose any unintended network paths.
5. Complete a **Cloud Review** using `labs/templates/CLOUD_REVIEW_TEMPLATE.md`.
6. State your recommendation: **Approve**, **Approve with conditions**, or **Reject and require additional validation**.

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Cloud Review | `evidence/02-cloud-review.md` | `CLOUD_REVIEW_TEMPLATE.md` |

The Cloud Review must include a completed change-control evidence section with your explicit recommendation and reasoning.

---

## Decision Required

**Approve the destroy action, or require additional validation before proceeding?**

Your answer must state:
- Whether you approve, approve with conditions, or reject
- The specific condition or blocking concern if not a clean approval
- The evidence that supports your decision
- The rollback plan if the change causes unexpected issues

---

## Hints

1. Terraform destroy operations are irreversible. The question is not whether the resource *should* eventually be deleted — it is whether it is safe to delete it *right now*.
2. Check the `cloud-inventory.csv` tags. Resources with `consumer` tags or `do-not-delete` flags require explicit sign-off from the tagged team.
3. "Staging gates production deploys" means a broken staging environment blocks the release pipeline. Staging downtime has a real cost even if no users are directly affected.
4. Security group modifications that open an ingress rule need more scrutiny than those that tighten one. The direction (open vs. close) and the source CIDR matter.
5. IAM policy attachments are the quietest changes with the most potential for privilege escalation. Check what permissions the attached policy grants and to which principal.
6. A plan that looks low-risk at first glance may contain a combination of changes whose *interaction* creates risk. Evaluate the plan as a whole, not just each resource in isolation.

---

## Expected Reasoning Path

1. **Read the plan output completely.** Do not skim. The destroy line is obvious; the modify lines require careful reading.
2. **Check the destroy target in cloud-inventory.csv.** Does `ops-staging-db-old` have a `consumer` tag? When was it last accessed? Is there a recent snapshot?
3. **Check the security group modifications.** Are the rules opening ingress or closing it? What is the source CIDR for any new ingress rule?
4. **Check the IAM policy attachment.** What policy is being attached? To what principal (role, user, or service account)? Does the policy grant write or admin permissions?
5. **Cross-reference incidents.csv.** Was there ever an incident caused by a staging DB change? If so, what was the blast radius?
6. **Formulate your recommendation.** If any check raises a concern, state the condition that must be met before approval. If all checks pass, approve.

---

## Solution Reference

**Expected recommendation:** Approve with conditions.

**Findings:**
- `ops-staging-db-old` has no active connections and its last backup snapshot is 18 days old (acceptable for staging).
- However, `cloud-inventory.csv` shows the resource has a tag `consumer: opsbridge-staging-etl` — an ETL job that runs monthly. The ETL's next scheduled run is 2026-06-07, six days away. Destroying the DB now would cause the ETL to fail silently.
- The security group modifications close one ingress rule (low risk) and open a new ingress rule on port 5432 from CIDR `10.8.0.0/16` — the internal analytics subnet. This is not dangerous but is undocumented in the change request description and requires confirmation from the requester.
- The IAM policy attachment adds `sts:AssumeRole` to the `opsbridge-staging-deploy` role. This is a meaningful permission escalation and should be reviewed by the security team before applying.

**Conditions before approval:**
1. Confirm with the ETL team that the June 7 ETL job has been updated to use the new data source and does not depend on `ops-staging-db-old`.
2. Add documentation to the change request explaining the port 5432 security group rule.
3. Security team sign-off on the `sts:AssumeRole` addition.

**Rollback plan:** DB destroy is irreversible; restore from the existing snapshot `ops-staging-db-old-snap-20260514` if the ETL check is skipped and the job fails. Snapshot restore ETA: approximately 12 minutes.

---

## Common Mistakes

- **Approving immediately because it is "just staging."** Staging has real downstream consequences, including ETL jobs and gating of production releases.
- **Missing the IAM policy attachment.** Learners focused on the destroy operation often skip over modify-type changes. All four operations need review.
- **Not checking the `consumer` tag on the resource.** Tags are the primary mechanism for recording dependencies outside of Terraform itself.
- **Recommending a flat Reject when conditions could be stated.** A conditional approval is a better outcome than a rejection — it unblocks the work while managing the risk.
- **Forgetting to state a rollback plan.** Every destructive change review must include a rollback or recovery path, even if it is expensive or slow.

---

## Portfolio Artifact Produced

Completing this scenario produces one evidence file that demonstrates:
- Ability to read and interpret Terraform plan output
- Risk assessment for cloud infrastructure changes (destroy, modify, IAM)
- Structured change control review with explicit decision and conditions
- Communication of technical risk to a requester in a way that is actionable

These artifacts map directly to the SRE competency: **"Manages change safely and documents decisions."**
