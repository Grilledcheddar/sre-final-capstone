# Module 04 Solution — Cloud Infrastructure Review

## Complete Answer

Module 04 requires four evidence documents: a completed cloud resource inventory, a ranked security risk findings list, a backup coverage analysis, and a change record cross-reference. What follows is the complete reasoning path, the key factual answers from the source data, and annotated guidance on what distinguishes strong evidence from weak evidence.

---

## Reasoning Path

**Step 1: Count correctly from cloud-resources.csv.**

The correct answers from the source file:
- Total resources: 12 (SYN-CR-001 through SYN-CR-012)
- Production resources: 10 (SYN-CR-001, SYN-CR-002, SYN-CR-003, SYN-CR-004, SYN-CR-006, SYN-CR-007, SYN-CR-009, SYN-CR-010, SYN-CR-011, SYN-CR-012)
- Staging resources: 2 (SYN-CR-005, SYN-CR-008)
- Resources with backup enabled: 2 (SYN-CR-001 and SYN-CR-002 — daily backup; SYN-CR-009 — continuous backup)
- Resources with no backup: 9 (SYN-CR-003, SYN-CR-004, SYN-CR-005, SYN-CR-006, SYN-CR-007, SYN-CR-008, SYN-CR-010, SYN-CR-011, SYN-CR-012)
- Owner platform_lead: 7 resources (SYN-CR-001, SYN-CR-002, SYN-CR-004, SYN-CR-006, SYN-CR-007, SYN-CR-010, SYN-CR-011)
- Owner sre_oncall: 4 resources (SYN-CR-003, SYN-CR-005, SYN-CR-008, SYN-CR-012)
- Owner security_reviewer: 1 resource (SYN-CR-009)

A common error is claiming the backup-gap count is 10. Double-check: backup_enabled=yes appears for SYN-CR-001 (yes, daily), SYN-CR-002 (yes, daily), and SYN-CR-009 (yes, continuous). That is 3 resources with backup, leaving 9 without. If a learner counts 10 resources with no backup, they have miscounted the backup=yes column.

**Step 2: Apply the four boundaries and identify findings.**

The three HIGH-severity findings, in priority order:

**Finding 1 — SYN-CR-006 (public read access):** This is the most time-sensitive finding. A production object storage bucket with public read enabled is a data exposure risk that is active right now. Every object in `opsbridge-artifacts` is readable by anyone who knows or guesses the object URL. The `last_change` date is 2026-02-14, which is approximately four months before the review date. This means the exposure has potentially been active for four months without detection. A strong answer identifies this and flags it as both a security finding and a process finding — why did it take four months for a public read exposure to be caught in a review?

**Finding 2 — SYN-CR-002 (no HA on production database):** This is the highest availability risk in the inventory. A failure of the production database instance requires manual intervention. Cross-referencing with the dependency map from Module 03: opsbridge-db (SYN-SVC-003 running on SYN-CR-002) is the highest blast-radius single point of failure in the OpsBridge platform. Its failure cascades to opsbridge-api, opsbridge-frontend, and ticket-service. A strong answer connects this finding to the Module 03 blast radius evidence and quantifies the potential impact: all user-facing journeys break, all ticket creation breaks, manual recovery takes at minimum 45 minutes.

**Finding 3 — SYN-CR-008 (no encryption at rest on staging database):** Staging databases are frequently treated as low-priority. The risk note explicitly states that this staging database contains anonymized production samples. "Anonymized" does not mean "safe" — re-identification attacks against anonymized datasets are well-documented. A compliance framework that requires encryption at rest on production data (GDPR, SOC 2, PCI-DSS) would apply to any dataset derived from production, even if anonymized.

**Step 3: Document time-sensitive findings with specific deadlines.**

SYN-CR-004 TLS expiry: expires 2026-09-01. From the review date of 2026-06-12, that is 81 days. The finding must include a specific action deadline — not "soon" or "before expiry" but "begin certificate renewal process by 2026-07-15 to allow 47 days for coordination, testing, and deployment."

SYN-CR-001 Kubernetes end-of-support: 90 days from review date = approximately 2026-09-10. Same principle — specify the date and identify the action required (upgrade the cluster version).

---

## Evidence References

Strong Module 04 evidence will reference:

- Specific resource IDs for every finding (SYN-CR-006, SYN-CR-002, SYN-CR-008, not just "the database" or "the bucket")
- The `last_change` dates from cloud-resources.csv, cross-referenced against change-records.md
- The backup_enabled values for each resource, with counts matching the file
- The TLS expiry date (2026-09-01) and the number of days to expiry from the review date
- The Module 03 blast radius analysis for context on SYN-CR-002's impact
- The exact output of `python tools/capstoneops.py cloud`

---

## Common Wrong Approaches

**Wrong approach 1: Treating SYN-CR-006 as a MEDIUM risk because the bucket is labeled "artifacts."**

The word "artifacts" suggests the bucket contains build artifacts or deployment packages — content that might seem less sensitive than user data. This reasoning is flawed for two reasons. First, build artifacts often contain compiled binaries, configuration files, deployment scripts, or container layers that could reveal internal system details. Second, the risk is not just data exposure — a publicly writable or readable artifact bucket could be used to stage a supply chain attack by replacing a legitimate artifact with a malicious one. The public read designation is HIGH risk regardless of the presumed content, because the intent was never verified and the exposure is immediate and active.

**Wrong approach 2: Concluding that the staging database finding (SYN-CR-008) is LOW priority because "it is only staging."**

Staging environments are not production, but they are not sandboxes either. A staging database that contains anonymized production samples is within scope for most compliance frameworks. A learner who files SYN-CR-008 as LOW priority without acknowledging the production-data note is missing the point. The finding is elevated specifically because of what the data is, not because of the environment label.

**Wrong approach 3: Not cross-referencing findings with the dependency map.**

The highest-value insight from Module 04 is that SYN-CR-002 (no HA on prod database) is not just a cloud infrastructure finding — it is a platform reliability finding. The blast radius of a prod database failure cascades through the entire application layer. A cloud review document that treats SYN-CR-002 as an isolated infrastructure risk without connecting it to the service dependency map is incomplete. Strong evidence draws this connection explicitly: "SYN-CR-002 has no HA configuration. Per the Module 03 blast radius analysis, a failure of this resource would cause SYN-SVC-003, SYN-SVC-002, SYN-SVC-001, and SYN-SVC-007 to fail or degrade, breaking all user-facing journeys."

**Wrong approach 4: Leaving the change record cross-reference blank because "everything seems fine."**

The change record cross-reference is not an exercise in finding problems with the change process — it is a systematic verification that every resource's last_change date corresponds to a documented, authorized change. If the cross-reference shows that all last_change dates have matching records, that is a positive finding and should be documented as such. "I cross-referenced all 12 last_change dates against change-records.md. Eleven of twelve dates had corresponding records. SYN-CR-007's last_change date of 2026-01-05 does not match any record; however, the terraform-plan-summary.json for Module 06 indicates a manual console change was made on 2026-05-30 that also lacks a change record. This represents two gap findings for SYN-CR-007."

---

## What a Strong Portfolio Answer Looks Like

In the final portfolio defense, the reviewer may ask: "What are the top three risks you found in the cloud infrastructure review, and what is your recommended remediation priority?"

A strong answer:

"My top three findings are documented in `labs/evidence/04-cloud-infrastructure-review/security-risk-findings.md`. Number one is SYN-CR-006 — the production object storage bucket `opsbridge-artifacts` has public read access enabled. This has been active since at least 2026-02-14, which is four months before the review. I classified this as HIGH because any object in the bucket is readable by anyone with the URL, and the intent of the public access was never verified or documented. My recommendation is immediate: disable public read, audit the access logs for the four-month exposure window, and require platform_lead to confirm whether any objects in the bucket were intended to be public. Number two is SYN-CR-002 — the production database has no HA configuration. I connected this to my Module 03 blast radius analysis: a db failure cascades to opsbridge-api, opsbridge-frontend, and ticket-service, breaking all user-facing journeys. Manual recovery takes at minimum 45 minutes. I built a cost-of-downtime analysis in the intermediate challenge that shows one HA-preventable outage costs more than several months of HA infrastructure. My recommendation is a cost-of-downtime business case for platform_lead to approve HA enablement. Number three is SYN-CR-008 — the staging database has no encryption at rest, and the risk note explicitly states it contains anonymized production samples. I classified this as HIGH for compliance, not MEDIUM, because anonymized production data is still production-derived data under most compliance frameworks. Remediation requires re-provisioning the database with encryption enabled."

A weak answer:

"The biggest risk is the database because it has no backup. The bucket might be a problem too."
