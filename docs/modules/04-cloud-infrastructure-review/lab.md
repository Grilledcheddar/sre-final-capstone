# Module 04 Lab — Cloud Infrastructure Review

## Goal

Produce a complete cloud resource inventory, a ranked security risk findings list, a backup coverage analysis, and a change record cross-reference for the OpsBridge platform. By the end of this lab you will have identified the top three security and availability risks and documented them with severity ratings and remediation recommendations.

---

## Prerequisites

- Module 03 completed and all evidence saved.
- `labs/sample-data/cloud-resources.csv` readable.
- `labs/sample-data/change-records.md` readable.
- `labs/templates/CLOUD_REVIEW_TEMPLATE.md` present and unmodified.
- Python 3.8 or later installed and `tools/capstoneops.py` accessible.

---

## Synthetic Data Notice

All resource IDs (SYN-CR-001 through SYN-CR-012), resource names, owner handles, and risk notes in this lab are fabricated for learning purposes only. `opsbridge-artifacts`, `opsbridge-db-prod`, and all other resource names in `cloud-resources.csv` are fictional. The region identifier `syn-region-1` does not correspond to any real cloud provider region. No real cloud account IDs, access keys, or organization identifiers appear in this lab.

---

## Step-by-Step Lab

### Step 1 — Open and read cloud-resources.csv in full

Open `labs/sample-data/cloud-resources.csv` in read-only mode. Read every row.

The file has one header row and twelve data rows (SYN-CR-001 through SYN-CR-012).

Before doing anything else, answer the following questions in your scratch notes:

1. How many resources are in the `prod` environment? How many are in `staging`?
2. How many resources have `backup_enabled` set to `yes`? Which are they?
3. How many resources have `backup_enabled` set to `no`?
4. How many distinct resource types appear in the file?
5. Who owns the most resources: `platform_lead`, `sre_oncall`, or `security_reviewer`?

Record all five answers with specific resource IDs before moving to Step 2.

### Step 2 — Classify resources by the four infrastructure boundaries

For each of the four boundaries (identity, network, compute, storage/data), list the resources in `cloud-resources.csv` that fall under that boundary.

Use the following classification guide:
- **Identity boundary:** secret-store (SYN-CR-009), container-registry (SYN-CR-010) — resources where access control is the primary risk surface
- **Network boundary:** virtual-network (SYN-CR-007), load-balancer (SYN-CR-004), cdn (SYN-CR-011) — resources that control what is publicly reachable
- **Compute boundary:** managed-kubernetes-cluster (SYN-CR-001, SYN-CR-005) — resources where workloads run
- **Storage/Data boundary:** managed-database (SYN-CR-002, SYN-CR-008), object-storage-bucket (SYN-CR-003, SYN-CR-006), monitoring-workspace (SYN-CR-012) — resources where data is persisted

Note: some resources may be relevant to multiple boundaries. A managed database has both a storage boundary (data at rest) and an identity boundary (who can connect). Use your judgment and note the secondary boundary in your inventory.

Write a classification table in your scratch notes before touching the template.

### Step 3 — Identify and document all backup coverage gaps

Scan the `backup_enabled` column in `cloud-resources.csv`. For every resource where `backup_enabled` is `no`, create a backup gap entry in your scratch notes with:
- Resource ID and name
- Environment (prod or staging)
- Resource type
- Whether the resource holds persistent data (databases and object storage buckets hold persistent data; load balancers, networks, and CDNs do not)
- Severity of the gap (a prod database with no backup is higher severity than a staging CDN config with no backup)

The correct count of resources with `backup_enabled: no` is ten. Confirm your count matches ten before proceeding.

### Step 4 — Identify security risks

Read the `risk_notes` column for every resource. Identify the three highest-severity security risks:

**Risk 1: SYN-CR-006 — public read access on object storage**

The `risk_notes` for SYN-CR-006 say "public read enabled — review needed to confirm intent." This is a production object storage bucket. Public read means anyone on the internet can list and read objects in this bucket if they know the bucket URL. This is a HIGH risk finding regardless of whether the content is considered sensitive, because the intent is unverified and the exposure is immediate.

Document:
- What could be exposed (any object in opsbridge-artifacts)
- Why this is HIGH severity (production bucket, public internet access, unverified intent)
- What immediate remediation looks like (disable public read, audit access logs for unauthorized reads, verify whether public access was ever intentional)

**Risk 2: SYN-CR-008 — no encryption at rest on staging database**

The `risk_notes` say "no encryption at rest — staging data includes anonymized prod samples." This is a MEDIUM-to-HIGH risk. Encryption at rest protects data if the underlying storage media is compromised or mishandled. The presence of anonymized production data in staging makes this a compliance finding in addition to a security finding.

Document:
- Why "anonymized" does not eliminate the risk (re-identification is possible with sufficient context)
- Why a staging resource with production-adjacent data must meet production-level security standards
- What remediation looks like (enable encryption at rest; typically requires a database re-provision or migration)

**Risk 3: SYN-CR-002 — production database with no high availability**

The `risk_notes` say "single replica no HA — failover requires manual intervention." This is a HIGH availability risk. If the primary database instance fails (hardware failure, cloud provider incident, accidental deletion), there is no automatic failover. Manual intervention takes time — during which all user journeys that depend on the database are completely broken.

Connect this finding to your Module 03 blast radius analysis: a failure of SYN-SVC-003 (opsbridge-db, which runs on SYN-CR-002) causes opsbridge-api to fail, which causes opsbridge-frontend to fail, breaking all user-facing journeys.

Document:
- The blast radius of a db failure (reference your Module 03 evidence)
- The recovery time implication of manual intervention vs. automatic failover
- What remediation looks like (enable HA/multi-replica configuration; cost-of-downtime analysis to justify the additional cost)

### Step 5 — Check for expiring TLS certificates and other time-sensitive risks

From the `risk_notes` column, identify resources with time-bounded risks:

- SYN-CR-004 (load balancer): TLS certificate expires 2026-09-01. The capstone review date is 2026-06-12. That is 81 days from now. Document this as a MEDIUM risk with a specific action deadline.
- SYN-CR-001 (prod Kubernetes cluster): current version end-of-support in 90 days. Document as MEDIUM — end-of-support means no security patches will be issued for the current version after that date.
- SYN-CR-009 (secret store): rotation not configured for 3 secrets. Document as MEDIUM — stale secrets that are never rotated increase the blast radius of a credential compromise.

### Step 6 — Cross-reference last change dates against change-records.md

Open `labs/sample-data/change-records.md` in read-only mode.

For each resource in `cloud-resources.csv`, note the `last_change` date. Then check whether a corresponding change record exists in `change-records.md` for that date and resource.

Any resource whose `last_change` date does not appear in `change-records.md` is a potential drift indicator. Document each instance.

Pay particular attention to SYN-CR-007 (opsbridge-vpc-prod, last changed 2026-01-05): the `terraform-plan-summary.json` for Module 06 reveals that flow logs were manually enabled on this VPC via the cloud console on 2026-05-30, which does not match the last_change date in the CSV. This suggests the CSV itself may be out of date, or that the manual change on 2026-05-30 was not reflected back into the inventory. Document this discrepancy.

### Step 7 — Fill out CLOUD_REVIEW_TEMPLATE.md

Copy the template to your evidence directory:

```
cp labs/templates/CLOUD_REVIEW_TEMPLATE.md labs/evidence/04-cloud-infrastructure-review/cloud-resource-inventory.md
```

Open the file and fill it in using the data from your scratch notes. Every row must be complete. Every column must have a value.

At the bottom of the document, add a `## Security Risk Findings` section with your ranked risk list (highest severity first). At minimum, document:

1. SYN-CR-006 — public read — HIGH
2. SYN-CR-008 — no encryption at rest — HIGH
3. SYN-CR-002 — no HA on prod database — HIGH
4. SYN-CR-004 — TLS expiry in 81 days — MEDIUM
5. SYN-CR-007 — no flow logs — MEDIUM
6. SYN-CR-005 — over-provisioned staging — MEDIUM

### Step 8 — Run the validation tool

From the repository root, run:

```
python tools/capstoneops.py cloud
```

The tool reads `labs/sample-data/cloud-resources.csv` and reports:
- Resource count by environment
- Resources with no backup
- Resources with security risk notes
- Resources with the public read flag

Compare the tool output to your manual findings. If the tool identifies a risk you did not document, add it to your findings list.

Record the exact tool output in your evidence document.

---

## Evidence to Save

Create the directory `labs/evidence/04-cloud-infrastructure-review/` before saving files.

| File | Location | Required |
|---|---|---|
| `cloud-resource-inventory.md` | `labs/evidence/04-cloud-infrastructure-review/` | Yes |
| `security-risk-findings.md` | `labs/evidence/04-cloud-infrastructure-review/` | Yes |
| `backup-coverage-analysis.md` | `labs/evidence/04-cloud-infrastructure-review/` | Yes |
| `change-record-cross-reference.md` | `labs/evidence/04-cloud-infrastructure-review/` | Yes |

---

## Validation

After completing all steps, run:

```
python tools/capstoneops.py cloud
```

A successful run confirms that the tool can parse `cloud-resources.csv` and your manual resource count matches the tool's count. Check that:
- Your resource count is 12
- Your backup gap count is 10
- Your HIGH-severity findings include SYN-CR-006 and SYN-CR-002

---

## Cleanup

Do not modify any files in `labs/sample-data/`. Your evidence files are permanent.

The `labs/evidence/04-cloud-infrastructure-review/` evidence you produce here will be referenced in Module 10 (Security Review) and Module 11 (Cost and Operational Risk Review). Do not delete it.

---

## Production Translation

In a real SRE environment, the work you did in this lab maps to:

**Step 1 (reading cloud-resources.csv):** Running a cloud inventory script or querying a cloud asset inventory service (AWS Config, GCP Asset Inventory, Azure Resource Graph). In production, the inventory is generated programmatically, not maintained as a CSV. The analysis steps are the same.

**Step 2 (four boundary classification):** Applying a cloud security framework (CSA Cloud Controls Matrix, NIST CSF, CIS Benchmarks) to categorize resources by risk domain. The four boundaries used here correspond roughly to the Access Control, Network Security, Infrastructure Management, and Data Protection domains in standard cloud security frameworks.

**Step 3 (backup gap analysis):** Running a compliance check in a cloud security posture management (CSPM) tool such as Prisma Cloud, Wiz, or AWS Security Hub. The tool would generate a report of resources failing the "backup enabled" check automatically. The habit of checking backup coverage manually is the foundational skill behind interpreting automated CSPM reports.

**Step 4 (security risk identification):** Triaging findings from a CSPM tool or a cloud security audit. The skill of distinguishing HIGH from MEDIUM risk based on environment (prod vs. staging), data sensitivity, and exposure type is exactly what a security-aware SRE does when reviewing audit findings.

**Steps 5–6 (time-sensitive risks and change record cross-reference):** Certificate lifecycle management (automated with tools like cert-manager in Kubernetes) and infrastructure drift detection (automated with Terraform drift checks in CI/CD pipelines). The manual version you did here is what you would do during an unplanned review or when automated tooling is not yet in place.
