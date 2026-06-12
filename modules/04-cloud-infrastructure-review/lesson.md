# Module 04 — Cloud Infrastructure Review

## Learning Objectives

By the end of this module you will be able to:

1. Build a cloud resource inventory from a CSV source file and classify resources by type, environment, owner, and risk.
2. Define and apply the four infrastructure boundary concepts: identity, network, compute, and storage.
3. Identify security risks in a cloud resource inventory, including public exposure, missing encryption, and absent backup coverage.
4. Explain what cloud configuration drift is and why it creates operational and security risk.
5. Interpret a change records document to assess whether recent changes are authorized and documented.
6. Rank identified risks by severity and produce a prioritized remediation list.
7. Describe the operational consequences of a single-replica production database with no high availability configuration.

---

## Plain-English Explanation

A cloud resource inventory is a structured catalog of everything your organization is running in the cloud: virtual machines, managed databases, Kubernetes clusters, storage buckets, load balancers, networks, secrets managers, container registries, CDNs, and monitoring workspaces.

Without a cloud resource inventory, an SRE cannot answer basic questions during an incident:
- Which database instance is the one that just went down?
- Does it have a backup? When was the last backup taken?
- Is this a production resource or a staging resource?
- Who owns it and can authorize changes to it?

Beyond incident response, the cloud resource inventory is the foundation of security review. A storage bucket with public read access that was added six months ago and never reviewed is a data exposure risk. A database with no encryption at rest that uses anonymized production samples is a compliance risk. A cluster that is grossly over-provisioned is a cost risk. The inventory reveals all of these — but only if it is current and complete.

**Cloud configuration drift** occurs when the actual state of a cloud resource diverges from the intended state — the state that is either documented, codified in infrastructure-as-code, or approved through change management. Drift happens when someone makes a manual change through the cloud console without updating the corresponding Terraform code or change record, when automation applies a change the team was not expecting, or when a vendor updates a managed service's configuration automatically.

Drift is dangerous because:
- The infrastructure-as-code no longer reflects reality. The next Terraform apply may undo a necessary manual fix.
- The change is undocumented. No one knows why the resource looks the way it does, making it harder to diagnose problems.
- The change may have introduced a security vulnerability that no one reviewed.

---

## Why This Matters for SRE Work

**Incident response:** When a managed database fails over (or fails to fail over), the SRE needs to know immediately whether the database has high availability enabled, when the last backup was taken, and whether the backup has been tested. The cloud resource inventory provides this information in seconds rather than requiring a console lookup during an incident.

**Security review:** SREs are often the first line of defense for infrastructure security. A storage bucket with public read access may be exposing sensitive data. The cloud resource inventory makes these exposures visible without requiring a manual audit of every resource in the cloud console.

**Cost management:** Over-provisioned resources waste money. An inventory with cost data allows the SRE team to identify and rightsize resources before the finance team asks why the cloud bill went up.

**Change management:** Every change to a production resource should have a corresponding change record. If the inventory shows a resource was last changed on a date that does not correspond to any approved change record, that is a drift indicator — someone changed the resource outside the normal process.

**TLS and certificate management:** Expiring TLS certificates cause outages. A certificate that expires without renewal causes the load balancer to reject all connections. The cloud resource inventory should include certificate expiry dates so the SRE team can alert on upcoming expirations well in advance.

---

## Capstone Context

The OpsBridge cloud infrastructure is hosted in `syn-region-1`. The full resource inventory is in `labs/sample-data/cloud-resources.csv`. The change history is in `labs/sample-data/change-records.md`.

**Environment summary:**

- **Production environment:** 8 resources (SYN-CR-001, SYN-CR-002, SYN-CR-003, SYN-CR-004, SYN-CR-006, SYN-CR-007, SYN-CR-009, SYN-CR-010, SYN-CR-011, SYN-CR-012) — note: count carefully from the CSV; some resources appear in prod.
- **Staging environment:** 2 resources (SYN-CR-005, SYN-CR-008)
- **Total resources:** 12 (SYN-CR-001 through SYN-CR-012)
- **Region:** syn-region-1 (all resources in a single region — a resilience risk if the region has an outage)

**The four infrastructure boundaries:**

| Boundary | What it means | Key questions to ask |
|---|---|---|
| Identity | Who (which user, service account, or role) can access which resource, and with what permissions | Is public access enabled? Are permissions least-privilege? Who can write to this resource? |
| Network | What is reachable from the internet vs. internal only | Is this resource in a public subnet? Are flow logs enabled to audit traffic? Is the VPC isolated correctly? |
| Compute | What is running, how much capacity exists, and what version/patch level is it at | Is the cluster version current? Is it sized correctly for its traffic? Are nodes isolated per environment? |
| Storage / Data | Where data lives, how it is protected, and whether it can be recovered | Is encryption at rest enabled? Is backup enabled? Is there versioning on object storage? |

**Key findings in the OpsBridge inventory:**

- **SYN-CR-006 (opsbridge-artifacts, object storage):** `public read enabled` — this bucket is readable by anyone on the internet. Risk classification: HIGH. Requires immediate investigation to confirm whether this is intentional and, if not, immediate remediation.
- **SYN-CR-008 (opsbridge-db-staging, managed database):** `no encryption at rest` — staging database is unencrypted, despite the note that it contains anonymized production samples. Risk classification: HIGH for compliance.
- **SYN-CR-002 (opsbridge-db-prod, managed database):** `single replica no HA` — the production database has no high availability configuration. A failure of the primary instance requires manual intervention for recovery. Risk classification: HIGH for availability.
- **SYN-CR-005 (opsbridge-k8s-staging, Kubernetes cluster):** over-provisioned — same node count as production with 10% of production traffic. Risk classification: MEDIUM for cost.
- **SYN-CR-004 (opsbridge-lb-prod, load balancer):** TLS certificate expires 2026-09-01 (90 days from the review date in this capstone). Risk classification: MEDIUM — actionable within the sprint.
- **SYN-CR-007 (opsbridge-vpc-prod, virtual network):** no flow logs — network traffic is unauditable. Risk classification: MEDIUM for security visibility.

---

## Mental Model

Think of your cloud infrastructure as a building. The building has:

- **Identity boundary:** Locks and key cards. Who has a key to which room? Is the master key in a drawer anyone can open? Public access to a storage bucket is like leaving the front door unlocked.
- **Network boundary:** The building's external walls and the internal corridors. Is the server room accessible from the street, or only from inside the building? Flow logs are like the building's security camera footage — you need them to know who went where.
- **Compute boundary:** The machines inside the building. Are they the right size for the work being done? Are they running current, patched software? A staging cluster with the same capacity as production is like renting a warehouse to store a bicycle.
- **Storage boundary:** The filing cabinets and safes inside the building. Is the safe locked? (encryption at rest) Is there a backup copy of the important documents kept offsite? (backup enabled) Can you get the documents back if someone shreds them? (versioning)

Configuration drift is the equivalent of a building maintenance contractor changing a lock without telling building management. The contractor had a reason — maybe the old lock was broken — but now no one knows which key opens that door, and the building directory (your Terraform state) is wrong.

---

## Beginner Example

**Reading a cloud-resources.csv row:**

```
SYN-CR-006,object-storage-bucket,opsbridge-artifacts,platform_lead,prod,syn-region-1,no,none,18.00,public read enabled — review needed to confirm intent,2026-02-14
```

This row tells you:
- Resource ID: SYN-CR-006
- Type: object-storage-bucket
- Name: opsbridge-artifacts
- Owner: platform_lead
- Environment: prod (this is a production resource — public read exposure is serious)
- Backup enabled: no
- Cost: $18/month
- Risk note: public read enabled — this bucket is readable by anyone with the URL
- Last change: 2026-02-14 (about four months before the capstone review date)

Immediate questions to ask:
1. What is in opsbridge-artifacts? Is any of this data sensitive?
2. Was public read access intentional? Is there a change record for the 2026-02-14 change?
3. If public read was unintentional, who can remediate it and how quickly?

**Identifying a backup coverage gap:**

Scan the `backup_enabled` column for rows that say `no`. Each `no` row is a resource with no backup — if that resource is corrupted or accidentally deleted, the data may be unrecoverable. For production resources, `backup_enabled: no` is always a finding worth documenting.

---

## Operational Example

`platform_lead` is preparing the quarterly infrastructure review presentation. Using the cloud resource inventory, they identify the following risk summary:

- One resource with a security risk requiring immediate attention (SYN-CR-006, public read)
- Two resources with availability risks (SYN-CR-002, no HA; SYN-CR-004, expiring TLS)
- One resource with a compliance risk (SYN-CR-008, no encryption at rest in staging with prod-adjacent data)
- Three resources with operational risk (SYN-CR-001, version end-of-support; SYN-CR-007, no flow logs; SYN-CR-009, manual secret rotation overdue)

This summary takes 15 minutes to produce from the inventory CSV. Without the inventory, producing the same summary would require manually checking each resource in the cloud console — a process that takes hours and is prone to missing resources.

The quarterly review presentation has a slide for each risk category. The inventory is the single source of truth that drives the slide content.

---

## Common Mistakes

### Mistake 1: Treating staging resources as low priority without checking their data

Staging resources often contain anonymized production samples, QA test data, or development credentials that were never fully cleaned up. SYN-CR-008 (staging database) explicitly notes "staging data includes anonymized prod samples." A staging database with no encryption at rest is a compliance finding, not just a housekeeping item.

**Prevention:** For every staging resource in your inventory, ask: what data does this resource contain? If the answer is any form of production data (even anonymized), apply production-level security requirements.

### Mistake 2: Ignoring the "last change" date

The `last_change` column in `cloud-resources.csv` tells you when the resource was last modified. If a production resource was last changed months ago with no corresponding change record, that is a drift indicator. Resources should not change without a record. A resource that was last changed in January but the most recent change record is from March is a sign that a change was made through the console without going through change management.

**Prevention:** For every resource in your inventory, cross-reference the last_change date against `change-records.md`. Any date without a corresponding change record is a finding.

### Mistake 3: Confusing "backup enabled" with "backup tested"

Having backup enabled means the cloud provider is creating backup snapshots. It does not mean those backups are functional, complete, or restorable in the time window required by your recovery objectives. A backup that has never been restored may be corrupt, incomplete, or stored in a format that requires extra steps to use.

**Prevention:** When documenting backup coverage, note both whether backup is enabled AND when the last backup restore test was performed. If the restore has never been tested, flag it as a finding.

### Mistake 4: Treating TLS certificate expiry as a low-priority finding

A TLS certificate that expires causes an immediate, complete outage for all HTTPS traffic to the affected endpoint. SYN-CR-004's certificate expires 2026-09-01 — 90 days from the review date. Ninety days sounds like a long time, but certificate renewal processes often involve coordination across teams (network, security, platform), purchasing lead time for commercial certificates, and testing the new certificate before deployment. Starting 30 days before expiry is often too late.

**Prevention:** Flag any certificate expiring within 180 days as a finding. For certificates expiring within 90 days, escalate to the owner immediately.

### Mistake 5: Leaving the risk ranking blank or using arbitrary severity labels

A finding with no risk ranking is harder to prioritize than a finding with even a basic severity assessment. "Public read on object storage" and "over-provisioned staging cluster" are both findings, but they have very different urgency levels. Risk ranking — High, Medium, Low — forces the reviewer to make an explicit judgment about severity.

**Prevention:** For every finding in your cloud review, assign a severity level (High, Medium, Low) and write one sentence justifying the assignment. The justification should reference the specific operational or security consequence.

---

## Evidence You Must Produce

For Module 04, produce the following in `labs/evidence/04-cloud-infrastructure-review/`:

1. `cloud-resource-inventory.md` — Completed cloud resource inventory table, one row per resource, with all columns filled. All twelve resources from `cloud-resources.csv` must appear.
2. `security-risk-findings.md` — A ranked list of security and availability risks found in the inventory. Each finding must have: resource ID, finding description, severity (High/Medium/Low), justification, and recommended remediation.
3. `backup-coverage-analysis.md` — A table showing which resources have backup enabled and which do not. For resources without backup, note whether the resource contains persistent data that would be unrecoverable if lost.
4. `change-record-cross-reference.md` — A cross-reference of the `last_change` date for each resource against the change records in `change-records.md`. Flag any resource whose last change date does not correspond to a change record.

---

## Summary

Cloud infrastructure review is the SRE practice of systematically examining everything you are running in the cloud and asking: is this safe? Is it backed up? Is it the right size? Is it current? Is it documented?

The OpsBridge inventory is small — 12 resources — but it contains several realistic findings: a publicly exposed object store, an unencrypted staging database with production-adjacent data, a production database with no high availability, an expiring TLS certificate, and a network with no flow logs. These findings represent exactly the kinds of drift and misconfiguration that accumulate over months in real infrastructure, usually because no one was doing a regular, systematic review.

The habit you build in this module — read the inventory, apply the four boundary lenses, cross-reference change records, rank findings by severity — is the same habit you will apply to an inventory with hundreds or thousands of resources in a production SRE role. The scale changes; the process does not.
