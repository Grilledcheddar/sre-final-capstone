# Module 04 Troubleshooting — Cloud Infrastructure Review

Each entry describes a realistic problem a learner might encounter during the Module 04 lab, what it looks like, why it happens, how to diagnose it, and how to fix it.

---

## Problem 1 — My resource count does not match the validation tool output

### Symptom

After running `python tools/capstoneops.py cloud`, the tool reports 12 resources. The learner's inventory has only 10 or 11 rows, and the learner cannot identify which resources are missing.

### Likely Cause

Two resources are frequently missed when reading `cloud-resources.csv`. First, SYN-CR-011 (opsbridge-cdn-prod, CDN) is sometimes overlooked because CDN resources are not as prominent as databases or clusters in learners' mental models of cloud infrastructure. Second, SYN-CR-012 (opsbridge-monitoring, monitoring workspace) is sometimes missed because monitoring is often thought of as an external tool rather than a cloud resource that needs to be inventoried. Both are in the production environment and must appear in the inventory.

### Inspection Step

Open `cloud-resources.csv` and count the data rows manually. Number each row as you count. After counting, list the resource IDs in order (SYN-CR-001 through SYN-CR-012) and confirm you have an inventory row for each one. If any ID in the sequence is missing from your inventory, that is the gap.

### Fix

Add the missing row to your inventory. For SYN-CR-011: type is `cdn`, name is `opsbridge-cdn-prod`, owner is `platform_lead`, environment is `prod`, backup_enabled is `no`, cost is $31.00/month, risk note is "cache hit rate low at 38% — origin receiving excess traffic." For SYN-CR-012: type is `monitoring-workspace`, name is `opsbridge-monitoring`, owner is `sre_oncall`, environment is `prod`, backup_enabled is `no`, cost is $67.00/month, risk note is "data retention 30 days — review for compliance requirements."

### Prevention

After filling an inventory from a CSV, always verify that the count of rows in your inventory document matches the count of data rows in the CSV (excluding the header). Do not close the source file until the counts match.

---

## Problem 2 — I cannot find SYN-CR-007 in the change records

### Symptom

When cross-referencing resource last_change dates against `change-records.md`, the learner cannot find a change record for SYN-CR-007 (opsbridge-vpc-prod) with `last_change` date 2026-01-05. The learner is unsure whether to flag this as a drift finding or whether the change was legitimately unrecorded.

### Likely Cause

The absence of a change record for SYN-CR-007 on 2026-01-05 is a genuine finding, not a data error. The `terraform-plan-summary.json` (which you will review in detail in Module 06) reveals that SYN-CR-007 has a more recent undocumented manual change from 2026-05-30, when flow logs were enabled via the cloud console without a Terraform change or change record. The 2026-01-05 change in the CSV may predate the change management process improvement, or it may itself be an undocumented change. Either way, this is a legitimate drift/documentation finding.

### Inspection Step

Search `labs/sample-data/change-records.md` for any entry referencing SYN-CR-007 or opsbridge-vpc-prod. If no entry exists for 2026-01-05, the absence itself is the finding. Also note that `terraform-plan-summary.json` in `labs/sample-data/` mentions SYN-CR-007 drift explicitly — reading that file (even though Module 06 covers it in detail) provides useful context for this cross-reference.

### Fix

Document the finding: "SYN-CR-007 (opsbridge-vpc-prod) shows last_change date 2026-01-05 in cloud-resources.csv. No corresponding change record found in change-records.md. Additionally, terraform-plan-summary.json indicates a manual console change on 2026-05-30 to enable flow logs, also without a change record. Two change documentation gaps found for this resource." This is a complete, accurate finding.

### Prevention

When a cross-reference gap is found, always note both the absence of the record and the potential reason before concluding whether it is a finding or a data quality issue. Cross-referencing two data sources (cloud-resources.csv and terraform-plan-summary.json) for the same resource produces a more complete picture than consulting either alone.

---

## Problem 3 — I classified SYN-CR-005 as a HIGH security risk because it has no backup

### Symptom

The learner's risk findings list ranks SYN-CR-005 (staging Kubernetes cluster) as a HIGH risk because `backup_enabled` is `no`. The reviewer or solution indicates this should be MEDIUM at most.

### Likely Cause

The learner is applying a blanket rule: "no backup = HIGH risk." This rule is correct for data resources (databases, object storage buckets with important content) but not for compute resources like Kubernetes clusters. A Kubernetes cluster configuration is defined in code (Kubernetes manifests, Helm charts, Terraform). If the cluster is destroyed, it can be rebuilt from code. The risk of losing a Kubernetes cluster is primarily the time to rebuild, not the permanent loss of irreplaceable data. The real risk for SYN-CR-005 is cost (over-provisioned), not data loss.

### Inspection Step

Distinguish between resources that hold unique, irreplaceable data (databases, object storage) and resources that hold replaceable configuration (compute clusters, load balancers, CDNs). For compute resources, the question is not "is backup enabled?" but "can this resource be rebuilt from code in a reasonable time?" If the answer is yes, no-backup is a lower severity finding.

### Fix

Revise the risk classification for SYN-CR-005: the primary finding is MEDIUM for cost (over-provisioned at production node count with 10% of production traffic). The secondary finding is LOW for recovery complexity (no backup, but cluster is rebuildable from Kubernetes manifests). Reserve HIGH for data resources with no backup where data would be permanently lost.

### Prevention

When rating a no-backup finding, always identify the resource type first. Databases and object storage: HIGH if data is production-critical or compliance-relevant. Compute and network resources: assess rebuildability first. If the resource can be fully rebuilt from infrastructure-as-code within a defined RTO, no-backup is a lower-severity finding.

---

## Problem 4 — The `capstoneops.py cloud` tool output does not match my manual count for backup gaps

### Symptom

The learner runs `python tools/capstoneops.py cloud` and the tool reports a different number of resources with no backup than the learner counted manually (for example, the learner counted 10 but the tool says 9).

### Likely Cause

The most common source of the discrepancy is SYN-CR-009 (opsbridge-secrets-prod). Its `backup_enabled` column value is `yes` with `backup_frequency=continuous`. Some learners misread this row because the risk note mentions "rotation not configured" and they mentally associate rotation risk with backup absence. The resource does have backup enabled; the rotation finding is a separate issue.

### Inspection Step

Open `cloud-resources.csv` and read the `backup_enabled` column value for SYN-CR-009 explicitly. The value is `yes`. Confirm the same for SYN-CR-001 and SYN-CR-002. All three should show `yes`. Every other resource (9 total) shows `no` or `none`.

### Fix

Recount the backup_enabled column from scratch, reading each row's value explicitly rather than scanning visually. Write out the resource ID and its backup_enabled value for all 12 resources as a table in your scratch notes. The three resources with backup enabled are SYN-CR-001, SYN-CR-002, and SYN-CR-009. All remaining nine have no backup.

### Prevention

Do not scan CSV columns visually for boolean or yes/no values. Write out the value for every row explicitly when counting. Visual scanning across 12 rows is fast, but it misses one row in approximately every four attempts for human reviewers without systematic checking.

---

## Problem 5 — I listed the TLS certificate expiry as a LOW risk because 81 days is "plenty of time"

### Symptom

The learner's security risk findings list shows the SYN-CR-004 TLS certificate expiry (2026-09-01) as LOW priority because 81 days is over two months away and seems like ample time to act.

### Likely Cause

The learner is thinking about the task as if it is a simple calendar reminder: set a reminder 7 days before expiry and renew the certificate then. In reality, certificate renewal in an enterprise or production environment involves multiple steps with dependencies and lead times that can consume most of the available window.

### Inspection Step

Walk through the certificate renewal process steps that apply to SYN-CR-004 (a production load balancer): (1) Identify the certificate authority and whether the current certificate is commercial or managed/auto-renewed. (2) Generate or request the new certificate (1–5 business days for commercial CA). (3) Test the new certificate in the staging environment (SYN-CR-005) to confirm it works before deploying to production. (4) Submit a change request for the production deployment; this may require platform_lead approval and a change freeze check. (5) Deploy the new certificate during an approved maintenance window. (6) Verify the deployment and update the inventory with the new expiry date. This process realistically takes 3–5 weeks.

### Fix

Reclassify the TLS expiry finding as MEDIUM and add an action deadline: "Begin certificate renewal process by 2026-07-15. Allow 47 days for procurement, staging validation, and production deployment. At 81 days to expiry as of the review date, this is immediately actionable — do not wait for the 30-day standard alert window." MEDIUM is the correct severity because the risk is high if action is not taken, but the risk is zero if the renewal is managed proactively. The time-sensitivity is the key factor.

### Prevention

For all time-bounded findings (certificate expiry, version end-of-support, scheduled maintenance windows), include an action-by date in the finding, not just the event date. "Expires 2026-09-01" is a fact; "action required by 2026-07-15 to allow sufficient lead time" is an operational finding.
