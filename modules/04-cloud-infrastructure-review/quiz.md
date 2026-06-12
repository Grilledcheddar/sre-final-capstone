# Module 04 Quiz — Cloud Infrastructure Review

Answer all questions in writing. For multiple-choice questions, write the letter of your answer and a one-sentence justification. For short-answer and scenario questions, write at least two complete sentences.

Save your answers in `labs/evidence/04-cloud-infrastructure-review/quiz-answers.md`.

---

## Questions

**1.** (Multiple choice) According to `cloud-resources.csv`, how many resources have `backup_enabled` set to `yes`?

A. Two (SYN-CR-001 and SYN-CR-002)
B. Three (SYN-CR-001, SYN-CR-002, and SYN-CR-009)
C. Four (SYN-CR-001, SYN-CR-002, SYN-CR-009, and SYN-CR-012)
D. Zero — no resources have backup enabled

**2.** (Multiple choice) SYN-CR-006 is classified as a HIGH security risk primarily because:

A. It is the most expensive resource in the inventory at $380/month.
B. It is a production object storage bucket with public read access enabled, making its contents readable by anyone on the internet.
C. It is owned by platform_lead, who is responsible for the most resources and is therefore the highest-risk owner.
D. It has no backup enabled, meaning data loss would be unrecoverable.

**3.** (Multiple choice) What does "cloud configuration drift" mean in the context of this module?

A. The cloud provider's hardware gradually moving to different physical locations over time.
B. The divergence between the actual state of a cloud resource and its intended or documented state, typically caused by manual changes made outside of infrastructure-as-code workflows.
C. The process of migrating cloud resources from one region to another over multiple deployment cycles.
D. Automatic updates applied by the cloud provider that change resource behavior without the customer's knowledge.

**4.** (Multiple choice) Which resource in `cloud-resources.csv` has the highest availability risk based on the risk notes?

A. SYN-CR-005 (staging cluster) — over-provisioned, creating unnecessary cost.
B. SYN-CR-007 (prod VPC) — no flow logs, making traffic unauditable.
C. SYN-CR-002 (prod database) — single replica with no HA, requiring manual intervention for failover.
D. SYN-CR-010 (container registry) — image scanning disabled, making vulnerability status unknown.

**5.** (Short answer) Explain why the staging database (SYN-CR-008) is classified as a HIGH risk despite being a staging resource, not a production resource. Reference the specific risk note from `cloud-resources.csv` in your answer.

**6.** (Short answer) The TLS certificate on SYN-CR-004 (opsbridge-lb-prod) expires 2026-09-01. The review date is 2026-06-12. Calculate the number of days until expiry and explain why 81 days is not sufficient lead time for a risk assessment alone — what additional actions must begin immediately?

**7.** (Multiple choice) Which of the following best describes the "identity boundary" as defined in the lesson?

A. The physical boundary of the data center where resources are hosted.
B. The set of access controls, permissions, and roles that determine who can access which cloud resource and with what privilege level.
C. The network perimeter defined by the virtual private cloud's subnet configuration.
D. The organizational boundary between teams that own different cloud resources.

**8.** (Scenario) `sre_oncall` is on call at 01:30 and receives an alert: "opsbridge-db-prod is not responding." According to `cloud-resources.csv`, SYN-CR-002 has no HA configuration. Describe the two most important things `sre_oncall` needs to know immediately, and explain where in the cloud resource inventory that information lives.

**9.** (Multiple choice) A resource that was `last_change`d on 2026-04-01 in `cloud-resources.csv` does not appear in `change-records.md` for that date. What is the most accurate SRE interpretation of this finding?

A. The change record system has a bug and can be ignored.
B. The resource was automatically updated by the cloud provider, which does not require a change record.
C. The resource was changed outside the normal change management process, constituting a configuration drift finding that must be investigated and documented.
D. The resource was changed by a new team member who forgot to write a change record — this is acceptable for staging resources.

**10.** (Evidence interpretation) A learner's security risk findings list contains only two entries:

```
1. SYN-CR-006 — public read — MEDIUM
2. SYN-CR-005 — over-provisioned — LOW
```

Identify at least three problems with this findings list and explain what a correct version would include.

---

## Answer Key

**1. B**

Explanation: Reading `cloud-resources.csv`, backup_enabled=yes appears for SYN-CR-001 (yes, daily), SYN-CR-002 (yes, daily), and SYN-CR-009 (yes, continuous). SYN-CR-012 shows backup_enabled=no. Option A misses SYN-CR-009. Options C and D are wrong counts.

**2. B**

Explanation: The risk note for SYN-CR-006 says "public read enabled — review needed to confirm intent." Public read on a production object storage bucket means any object in the bucket is readable by anyone on the internet who has or can guess the URL. Option A is wrong — SYN-CR-001 (the Kubernetes cluster) is the most expensive resource. Option C confuses ownership with risk. Option D is also true (no backup) but is not the primary reason for the HIGH classification — backup absence is a separate, secondary finding.

**3. B**

Explanation: The lesson defines configuration drift as the divergence between the actual state and the intended or documented state, typically caused by manual changes made outside infrastructure-as-code workflows. The terraform-plan-summary.json for Module 06 provides a concrete example: SYN-CR-007's flow logs were manually enabled via console on 2026-05-30 without a Terraform change, causing the Terraform state to be out of sync with the actual resource state.

**4. C**

Explanation: SYN-CR-002 is the production database with "single replica no HA — failover requires manual intervention." Manual failover means every user-facing journey is broken from the moment the primary instance fails until an engineer manually completes the recovery — a minimum of 45 minutes. Options A, B, and D represent MEDIUM risks that affect cost, security visibility, and vulnerability detection respectively, not immediate availability.

**5.** Strong answers will include:

The risk note for SYN-CR-008 states "no encryption at rest — staging data includes anonymized prod samples." This elevates the finding beyond a typical staging resource issue because the data in the database is derived from production. Encryption at rest is required under most compliance frameworks (GDPR, SOC 2, PCI-DSS) for any data derived from personal or operational data, regardless of environment label. "Anonymized" does not guarantee safety: re-identification attacks against anonymized datasets are documented in security research, and regulatory frameworks may treat anonymized production data as still requiring protection. The risk is therefore HIGH for compliance, not LOW because it is a staging resource.

**6.** Strong answers will include:

2026-09-01 minus 2026-06-12 = 81 days. While 81 days appears to be adequate time, TLS certificate renewal processes in enterprise environments frequently require: identifying the certificate authority and procurement process for the new certificate (1–2 weeks), submitting a change request and obtaining platform_lead approval (3–7 days), generating the certificate signing request, validating domain control, and issuing the new certificate (1–5 days), staging the new certificate in a non-production environment and testing it (1 week), scheduling and executing the production deployment with a change freeze consideration (depends on calendar), and verifying the new certificate is active and the old one is revoked (same day). In practice, 81 days is a tight window. The immediate action is to open a change ticket, identify the certificate authority, and begin the procurement process this week.

**7. B**

Explanation: The lesson defines the identity boundary as controlling "who (which user, service account, or role) can access which resource, and with what permissions." This includes IAM roles, bucket ACLs, database connection credentials, and API keys. Option C describes the network boundary. Options A and D are not defined boundary types in the lesson.

**8.** Strong answers will include:

The two most important pieces of information are: (1) Was the last backup taken recently, and can it be used for recovery? For SYN-CR-002, `backup_enabled=yes` with `backup_frequency=daily`. The `last_change` date (2026-04-20) does not indicate when the last backup snapshot was taken — that would require checking the cloud provider's backup console. However, the inventory confirms backup exists. (2) What is the recovery procedure? SYN-CR-002 has no HA, meaning recovery requires manual intervention. `sre_oncall` needs the runbook for manual database recovery and needs to know whether to escalate to `platform_lead` (the resource owner) immediately. The inventory provides the owner (platform_lead) and the risk note confirming manual intervention is required.

**9. C**

Explanation: An undocumented change is a configuration drift finding. The change management process exists to ensure that every production change is reviewed, approved, and recorded. A change without a record means: someone had access to change the resource outside the approved process, the change is unreviewed (it may have introduced a bug or security vulnerability), and the change cannot be tracked in a post-mortem. Option B is possible but must be investigated, not assumed. Option D is wrong regardless of environment — even staging changes should be documented.

**10.** Problems with the learner's findings list:

1. SYN-CR-006 is classified as MEDIUM but should be HIGH. Public read access on a production object storage bucket is an active data exposure risk, not a medium concern.
2. The list contains only two entries when the inventory has at least six documented findings (SYN-CR-006 public read, SYN-CR-002 no HA, SYN-CR-008 no encryption, SYN-CR-004 TLS expiry, SYN-CR-007 no flow logs, SYN-CR-005 over-provisioned). At minimum, the three HIGH findings must appear.
3. The list omits SYN-CR-002 (no HA on the production database), which is the highest availability risk in the inventory. Omitting this finding from a security/availability review document is a significant gap.

A correct version would have at minimum six entries, with SYN-CR-006 and SYN-CR-002 and SYN-CR-008 all classified as HIGH, followed by SYN-CR-004, SYN-CR-007, and SYN-CR-005 at MEDIUM. Each entry would include the resource ID, the specific finding description, the severity, and a brief justification sentence.
