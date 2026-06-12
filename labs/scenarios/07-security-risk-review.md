# Scenario 07 — Security Risk Review

**Scenario ID:** SYN-SCEN-007  
**Estimated Time:** 45–60 minutes  
**Difficulty:** Intermediate  
**Role Context:** You are the SRE on duty. The security_reviewer has shared three findings from a recent audit. You must assess, classify, and recommend action for each.

---

## Background

The OpsBridge security team conducts quarterly security audits of all platform infrastructure. The most recent audit completed on 2026-05-28. The security_reviewer has filed three findings and flagged them for SRE review. Two are already in the risk register; one is new and not yet documented.

Your job is not to remediate these issues yourself — it is to assess the risk level of each, assign a priority, and recommend whether each requires immediate remediation or can be scheduled. You must also identify if any of the three findings represent a current active threat (i.e., something that needs to be acted on right now, not in the next sprint).

---

## Current State

- **Audit completed:** 2026-05-28  
- **Findings raised:** 3  
- **Findings in risk register:** 2 of 3 (one is new)  
- **Environment affected:** production (all three findings)  

---

## Synthetic Evidence Provided

| Artifact | File | What It Contains |
|---|---|---|
| IAM Review Notes | `data/iam-review-notes.txt` | Notes from the most recent IAM audit including user_alpha access log |
| Cloud Inventory | `data/cloud-inventory.csv` | All cloud resources including SYN-CR-006 (object storage bucket) |
| Terraform Plan | `data/terraform-plan-SYN-CR-008.txt` | Network security group definitions including ops-node-01 |
| Incidents Log | `data/incidents.csv` | Any past incidents related to the three findings |
| Tickets | `data/tickets.csv` | Existing tickets for any of the three findings |

---

## The Three Findings

**Finding A — Object Storage Public Read Enabled (SYN-FIND-007-A)**
Resource: SYN-CR-006 (`ops-log-archive-prod` S3-compatible bucket)  
Detail: The bucket has `public_read_acl: true` set. The bucket contains log archives dating back to 2025-09-01.  
Existing ticket: SYN-TICK-019 (filed 2026-03-14, status: open, priority: low)  

**Finding B — Off-Hours Secret Access (SYN-FIND-007-B)**
Resource: Secrets manager, path `/opsbridge/prod/db-credentials`  
Detail: User `user_alpha` accessed the production database credentials at 02:14 UTC on 2026-05-26. This is outside the defined business hours window (07:00–20:00 UTC). `user_alpha` is a human engineer (not a service account).  
Existing ticket: None (new finding)  

**Finding C — SSH Port Open to 0.0.0.0/0 (SYN-FIND-007-C)**
Resource: `ops-node-01` (EC2 instance, operations subnet)  
Detail: Security group `sg-ops-node-01` has an ingress rule allowing TCP port 22 from `0.0.0.0/0` (all internet traffic). This has been in place since the node was provisioned on 2025-11-03.  
Existing ticket: SYN-TICK-011 (filed 2025-12-01, status: open, priority: medium)  

---

## Learner Task

1. For each of the three findings, classify the risk using the risk register schema: likelihood (1–5), impact (1–5), risk score (likelihood × impact), and category (IAM, network, data, identity).
2. For each finding, recommend remediation and state whether it should be: **immediate** (act today, within hours), **scheduled** (address in next sprint, within 2 weeks), or **accepted** (document and monitor, no immediate action).
3. Identify if any finding represents a current active threat vs. a configuration risk.
4. Complete a **Security Review** using `labs/templates/SECURITY_REVIEW_TEMPLATE.md`.
5. Add all three findings to a **Risk Register** using `labs/templates/RISK_REGISTER_TEMPLATE.md`.
6. State your overall risk rating for the platform (low / medium / high / critical).

---

## Required Output

| Output | File Location | Template |
|---|---|---|
| Security Review | `evidence/07-security-review.md` | `SECURITY_REVIEW_TEMPLATE.md` |
| Risk Register | `evidence/07-risk-register.md` | `RISK_REGISTER_TEMPLATE.md` |

Both files must be complete. The risk register must include all three findings plus at least 2 pre-existing risks from the rest of the capstone evidence (minimum 5 rows total).

---

## Decision Required

**Which risk requires immediate action today, and which can be scheduled?**

State a clear priority order for all three findings. For the finding(s) you classify as immediate:
- State exactly what action to take and who takes it
- State what the risk is if action is delayed by 24 hours
- State whether the current evidence suggests the risk is theoretical (configuration exists) or active (evidence of exploitation or misuse)

---

## Hints

1. The three findings are not equal in urgency. One is almost certainly immediate; one is probably schedulable; one requires an investigation before you can determine urgency.
2. Public read on a log archive bucket is a data exposure risk. The severity depends entirely on what is in the logs. Application logs containing request IDs, user IDs, or internal service names are meaningful exposure even if they contain no credentials.
3. Off-hours secret access by a human user is not automatically malicious — engineers work odd hours. But it requires investigation: was user_alpha on-call? Was there an incident at 02:14 UTC? Did they access any other resources around the same time? The answer changes the urgency.
4. SSH open to 0.0.0.0/0 is a configuration risk that has existed since November 2025. If the node has not been compromised in 7 months, it is not an active threat — but it remains a significant exposure surface.
5. Finding B (off-hours access) is the only one that could represent an active threat. The others are configuration risks that require remediation but are not signs of ongoing exploitation.
6. Ticket age matters. SYN-TICK-011 was filed in December 2025 and is still open in June 2026 — that is 6 months of an unresolved medium-priority finding. This escalation pattern should be called out.

---

## Expected Reasoning Path

1. **Assess Finding A (public bucket).** Check `cloud-inventory.csv` for bucket contents and tags. If the bucket contains PII or internal credentials, risk is high. Log archives with internal service details: likelihood 3 (data is accessible but requires knowing the bucket name), impact 3 (moderate exposure of internal log data, no credentials). Risk score: 9. Schedule remediation — disable public read within one week. No evidence of active exploitation.

2. **Assess Finding B (off-hours access).** This requires investigation first. Check `incidents.csv` for any incident at 02:14 UTC on 2026-05-26. Check if `user_alpha` is listed as an on-call contact for that date. Check `iam-review-notes.txt` for any other anomalous user_alpha activity. If 2026-05-26 had no incident and user_alpha was not on-call: likelihood 3 (access was intentional by a real user, could be innocent), impact 5 (production DB credentials, if exfiltrated = full DB compromise). Risk score: 15. **Immediate investigation required.** If user_alpha can provide a legitimate explanation, schedule a policy reminder. If not, revoke credentials and escalate to security.

3. **Assess Finding C (SSH open).** Likelihood 4 (internet-exposed SSH is routinely scanned and probed), impact 4 (SSH access to an operations node = significant privilege). Risk score: 16. However, it has been open since November 2025 with no evidence of compromise. Schedule remediation — restrict to VPN CIDR only — but this is not an active emergency. Note the 6-month ticket age as a process failure.

4. **Priority order:** (1) Finding B — investigate immediately. (2) Finding C — schedule for this sprint, escalate ticket priority to high. (3) Finding A — schedule for next sprint.

5. **Overall risk rating:** Medium. No evidence of active exploitation, but two configuration exposures have been open too long, and one finding requires same-day investigation.

---

## Solution Reference

**Finding A (Public Bucket):**
- Likelihood: 3, Impact: 3, Score: 9, Category: Data
- Priority: Scheduled — remediate within 1 week
- Action: Set `public_read_acl: false`, enable bucket policy requiring internal VPC endpoint access only
- No evidence of active exploitation

**Finding B (Off-Hours Secret Access):**
- Likelihood: 3, Impact: 5, Score: 15, Category: Identity
- Priority: **Immediate investigation today**
- Action: Contact user_alpha to confirm legitimacy of the 02:14 UTC access. Pull full access log for user_alpha for the 24 hours surrounding the event. If no legitimate explanation: rotate production DB credentials immediately, revoke user_alpha's secrets manager access pending investigation.
- This is the only finding that could represent an active threat.

**Finding C (SSH 0.0.0.0/0):**
- Likelihood: 4, Impact: 4, Score: 16, Category: Network
- Priority: Scheduled — this sprint, escalate ticket from medium to high
- Action: Modify `sg-ops-node-01` to restrict port 22 ingress to VPN CIDR `10.0.0.0/8`. Update Terraform and apply via change control.
- Note: SYN-TICK-011 has been open 6 months. Call out the process failure.

**Overall risk rating:** Medium.

---

## Common Mistakes

- **Marking Finding B as "schedule" because off-hours access is "probably innocent."** Off-hours access to production credentials by a human user always requires same-day investigation — not because it is certainly malicious, but because the potential impact of ignoring it for a week is too high.
- **Treating Finding C (SSH) as more urgent than Finding B.** Finding C has been present for 7 months with no evidence of exploitation. Finding B is a recent event with unknown legitimacy. Recency and potential for active threat make B more urgent despite C having a higher raw risk score.
- **Not noting the ticket-age process failure for Finding C.** A medium-priority finding open for 6 months is a process gap that should be called out in the security review.
- **Failing to add pre-existing risks to the risk register.** The template and instructions require at least 5 rows — add risks from other scenarios (e.g., single-replica alertmanager-router, log-ingestion under-resourcing).
- **Assigning overall risk rating without justifying it.** The rating must be linked to the findings — not stated as a standalone opinion.

---

## Portfolio Artifact Produced

Completing this scenario produces two evidence files that demonstrate:
- Security risk classification using a structured framework
- Ability to distinguish active threats from configuration risks
- Prioritization of remediation actions by urgency and impact
- Risk register maintenance as an ongoing SRE practice

These artifacts map directly to the SRE competency: **"Identifies and manages platform security risks."**
