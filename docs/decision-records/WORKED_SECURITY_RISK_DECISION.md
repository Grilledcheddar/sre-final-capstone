# Worked Security Risk Decision Record — OpsBridge
# Document: WORKED_SECURITY_RISK_DECISION.md
# Scenario reference: Scenario 07 — Security Risk Triage
# Prepared by: sre_oncall
# Reviewed by: security_reviewer
# Decision date: 2026-06-01
# Status: COMPLETE — study example

---

## Purpose

This document records the triage, reasoning, and decisions for three security risks identified
during the OpsBridge security review. It shows the reasoning process for prioritization and the
specific decisions made for each risk, including remediation steps, owners, and timelines.

---

## Risk Summary Table

| Risk ID      | Description                          | Severity | Decision          | ETA         | Owner             |
|--------------|--------------------------------------|----------|-------------------|-------------|-------------------|
| SYN-CR-006   | Object storage public read enabled   | HIGH     | Remediate now     | 4 hours     | sre_oncall        |
| SYN-SEC-002  | user_alpha secret access at 02:14 UTC | HIGH    | Investigate first | 24 hours    | security_reviewer |
| SYN-SEC-003  | SSH port 22 open to 0.0.0.0/0        | HIGH     | Remediate now     | 2 hours     | sre_oncall        |

---

## Risk 1: SYN-CR-006 — Object Storage Public Read Enabled

### Evidence

```
Resource:     SYN-CR-006 (object storage bucket: opsbridge-logs-prod)
Finding:      Bucket ACL policy allows public read (AllUsers: READ)
Source:       Cloud console bucket policy review, 2026-06-01 14:05 UTC
Confirmed by: sre_oncall via cloud CLI:
              $ cloud storage buckets get-iam-policy gs://opsbridge-logs-prod
              bindings:
                - role: roles/storage.objectViewer
                  members:
                    - allUsers
Risk:         Production log data is readable by anyone on the internet without authentication
Data at risk: Application logs including request paths, user agent strings, internal service names,
              and partial request parameters — no credentials stored, but internal topology exposed
```

### Reasoning for Prioritization

**Why HIGH (not CRITICAL):** No credentials or PII are stored in this bucket — it is a log
archive. The data exposed reveals internal service topology and request patterns, which could
assist an attacker in reconnaissance, but does not provide direct access to user accounts or
production systems.

**Why remediate immediately (not investigate first):** There is no legitimate business reason
for production logs to be publicly readable. This is either a misconfiguration or a mistake.
There is no need to investigate the intent — disable public access first, investigate cause
second.

**Dependency check before remediating:** Before disabling public read, confirm no external
systems depend on it. Query access logs for the bucket:

```bash
cloud storage ls -l gs://opsbridge-logs-prod-access-logs/ | grep allUsers | tail -20
```

**Synthetic finding:** Access logs show only internal service account accesses. No external
IP addresses have read the bucket in the past 30 days. It is safe to disable public read.

### Decision: Remediate Immediately

**Action:**
```bash
# Remove allUsers public read permission
cloud storage buckets remove-iam-binding gs://opsbridge-logs-prod \
  --role=roles/storage.objectViewer \
  --member=allUsers

# Verify public access is removed
cloud storage buckets get-iam-policy gs://opsbridge-logs-prod | grep allUsers
# Expected: no output (allUsers binding removed)

# Verify bucket is no longer publicly accessible
curl -s -o /dev/null -w "%{http_code}" \
  "https://storage.googleapis.com/opsbridge-logs-prod/recent.log"
# Expected: 403
```

**Owner:** sre_oncall
**ETA:** 4 hours (remediation 30 minutes; verification 30 minutes; documentation 3 hours)
**Communication:** Notify security_reviewer on completion. Note finding in incident ticket.

### Risk Register Entry

```
Risk ID:    SYN-CR-006
Category:   Data Exposure
Severity:   HIGH
Status:     REMEDIATION IN PROGRESS
Finding:    Object storage bucket opsbridge-logs-prod has public read enabled
Impact:     Production log data readable by unauthenticated external parties
Action:     Disable allUsers READ binding on bucket ACL
Owner:      sre_oncall
ETA:        2026-06-01 18:00 UTC
Validation: curl returns 403; no allUsers in iam-policy output
```

---

## Risk 2: SYN-SEC-002 — user_alpha Secret Access at 02:14 UTC

### Evidence

```
Event type:   secrets:read
User:         user_alpha
Secret:       opsbridge-db-credentials (SYN-CR-009 group)
Timestamp:    2026-05-31 02:14:37 UTC
Source IP:    192.168.45.23 (internal VPN range)
User agent:   python-requests/2.31.0
Context:      user_alpha is a developer account, not on-call rotation for 2026-05-31
              Normal business hours for user_alpha: 09:00-18:00 UTC (based on 90-day access pattern)
              No incident ticket open at 02:14 UTC on 2026-05-31
              No change record open for that time window
```

### Reasoning for Prioritization

**Why HIGH:** Outside-hours access to production credentials by a non-on-call user is a material
anomaly. The access could be:
1. Unauthorized (compromised credentials, insider threat)
2. Authorized but undocumented (developer working late without filing a ticket)
3. Automated (a script running under user_alpha's credentials — service account misuse)

**Why investigate first (not remediate immediately):** Unlike SYN-CR-006, there is ambiguity here.
Immediately disabling user_alpha would:
- Interrupt the user if they are doing legitimate work
- Alert a malicious actor that they have been detected (if the access is malicious)
- Destroy forensic opportunity

The correct initial action is to investigate quietly, then act decisively once intent is
established.

### Investigation Steps

**Step 1 — Check if user_alpha was on-call at 02:14 UTC**

```bash
# Query on-call rotation for 2026-05-31 02:14 UTC
curl -s https://api.opsbridge.example.test/api/oncall?timestamp=2026-05-31T02:14:00Z | jq '.primary'
```
Expected result: `"sre_oncall"` — confirms user_alpha was NOT on-call.

**Step 2 — Check if there was an open incident or change at that time**

Query incident management system: no open incidents at 02:14 UTC on 2026-05-31.
Query change management system: no open change records for user_alpha on 2026-05-31.

**Step 3 — Check for automation running under user_alpha**

```bash
# Check if any scheduled jobs or service accounts use user_alpha credentials
grep -r "user_alpha" infra/terraform/ infra/k8s/ scripts/ --include="*.yaml" --include="*.tf"
```

**Synthetic finding:** One cron job in `infra/k8s/jobs/db-backup.yaml` uses user_alpha's API token
(not a service account). This is a configuration issue — cron jobs should use service accounts,
not user credentials.

**Step 4 — Check if cron job ran at 02:14 UTC**

```bash
kubectl get cronjobs -n ops-prod db-backup -o jsonpath='{.status.lastScheduleTime}'
# Output: 2026-05-31T02:00:00Z
kubectl get jobs -n ops-prod -l job-name=db-backup --sort-by=.status.startTime | tail -3
# Shows: job db-backup-2026053102 completed at 02:14:37 UTC
```

**Finding:** The 02:14 UTC secret access was the db-backup cron job running under user_alpha's
credentials. This is not malicious access — but it IS a security misconfiguration.

### Decision: Investigate First, Then Remediate Configuration Issue

**Immediate (within 1 hour):** Confirm investigation findings with security_reviewer.
**Within 24 hours:** Create service account for db-backup job, remove user_alpha credential usage.

**Action:**
```bash
# Create dedicated service account
kubectl create serviceaccount db-backup-sa -n ops-prod

# Grant only the specific secret access needed
kubectl create rolebinding db-backup-secret-reader \
  --clusterrole=secret-reader \
  --serviceaccount=ops-prod:db-backup-sa \
  -n ops-prod

# Update cronjob to use service account (edit infra/k8s/jobs/db-backup.yaml)
# Set: spec.template.spec.serviceAccountName: db-backup-sa
```

**Owner:** security_reviewer (investigation), sre_oncall (remediation)
**ETA:** Investigation complete 4 hours; remediation complete 24 hours
**Communication:** Brief platform_lead on finding and remediation plan.

### Risk Register Entry

```
Risk ID:    SYN-SEC-002
Category:   Access Control / Service Account Misuse
Severity:   HIGH (initially); reduced to MEDIUM after investigation
Status:     INVESTIGATING → REMEDIATION PLANNED
Finding:    Cron job uses user_alpha developer credentials instead of service account
Impact:     Developer credential rotation would break production job; audit trail
            shows user access where service access should appear
Action:     Create db-backup-sa service account; update cronjob spec
Owner:      security_reviewer (investigation), sre_oncall (remediation)
ETA:        2026-06-02 14:00 UTC
Validation: Subsequent cron runs show service account in audit log, not user_alpha
```

---

## Risk 3: SYN-SEC-003 — SSH Port 22 Open to 0.0.0.0/0

### Evidence

```
Resource:     Production cluster node security group (sg-ops-prod-nodes)
Finding:      Inbound rule: port 22 (SSH), source: 0.0.0.0/0 (all internet)
Source:       Terraform plan output, 2026-06-01 security review
Confirmed by: sre_oncall via cloud CLI:
              $ cloud compute firewall-rules list --filter="name=sg-ops-prod-nodes"
              ALLOW  tcp:22  0.0.0.0/0
Risk:         Production cluster nodes are directly SSH-accessible from any internet address
              Enables brute-force attacks, credential stuffing, and lateral movement if compromised
VPN CIDR:     10.42.0.0/16 (synthetic VPN range for opsbridge.example.test)
```

### Reasoning for Prioritization

**Why HIGH (not CRITICAL):** SSH access requires valid credentials (key or password). The open
port alone does not grant access. However, open SSH to the internet is a hardening failure —
there is no legitimate operational need to SSH to production nodes from arbitrary internet
addresses. All administrative access should go through the VPN.

**Why remediate immediately:** Unlike SYN-SEC-002, there is no ambiguity. Open SSH to 0.0.0.0/0
on production nodes is never correct configuration. No investigation needed — this is a clear
misconfiguration requiring immediate restriction.

**Before remediating:** Confirm that VPN CIDR is known and that the change will not lock out
the SRE team. Confirm no active SSH sessions from non-VPN addresses:

```bash
cloud compute ssh-in-use --filter="external-ip!=10.42.0.0/16"
# Expected: empty (no sessions from outside VPN)
```

### Decision: Remediate Immediately

**Action:**
```bash
# Update Terraform to restrict SSH to VPN CIDR only
# Edit: infra/terraform/security_groups.tf
# Change:
#   source_ranges = ["0.0.0.0/0"]
# To:
#   source_ranges = ["10.42.0.0/16"]  # VPN CIDR

# Apply change
terraform plan -out=restrict-ssh.plan infra/terraform/
terraform apply restrict-ssh.plan

# Verify rule updated
cloud compute firewall-rules list --filter="name=sg-ops-prod-nodes"
# Expected: ALLOW tcp:22 10.42.0.0/16 (no 0.0.0.0/0 entry)

# Confirm SRE team can still SSH via VPN
ssh -i ~/.ssh/ops-prod-key sre_oncall@10.42.1.15  # VPN IP of test node
# Expected: successful connection
```

**Owner:** sre_oncall
**ETA:** 2 hours (15 minutes to implement; 45 minutes to verify; 1 hour to document)
**Communication:** Notify platform_lead and security_reviewer that SSH restriction is applied.

### Risk Register Entry

```
Risk ID:    SYN-SEC-003
Category:   Network Exposure / Attack Surface
Severity:   HIGH
Status:     REMEDIATION IN PROGRESS
Finding:    SSH port 22 open to 0.0.0.0/0 on production cluster node security group
Impact:     Production nodes exposed to internet-wide SSH brute force and credential attacks
Action:     Restrict SSH source to VPN CIDR (10.42.0.0/16) in Terraform security group rules
Owner:      sre_oncall
ETA:        2026-06-01 16:00 UTC
Validation: firewall-rules list shows no 0.0.0.0/0 entry; VPN SSH access confirmed working
```

---

## Prioritization Reasoning Summary

**Why SYN-CR-006 and SYN-SEC-003 were remediated immediately:**
- No ambiguity about intent — clearly misconfigured, never correct
- No legitimate dependency on the insecure state
- Remediation is low-risk (disabling access does not break functioning systems)
- Every minute the exposure remains open is additional risk

**Why SYN-SEC-002 was investigated first:**
- Ambiguity about intent (human, automation, malicious, or legitimate)
- Immediate account disable could destroy forensic opportunity
- Rash action (disabling user_alpha) could interrupt legitimate work
- Investigation took 4 hours and revealed a non-malicious cause
- Remediation then proceeded confidently with full context

**General rule for security triage:**
- Clear misconfiguration + no legitimate dependency = remediate now, document after
- Anomalous behavior = investigate first, establish intent, then remediate specifically
- When in doubt: take the action that preserves the most options (investigate before disabling)

---

## Validation Checklist

- [x] All 3 risks have severity ratings with reasoning
- [x] All 3 risks have explicit decisions with rationale
- [x] All 3 risks have exact remediation commands
- [x] All 3 risks have owners and ETAs
- [x] All 3 risks have validation steps
- [x] Risk register entries created for all 3
- [x] Prioritization logic is explicitly explained
- [x] Investigation vs. immediate-remediation decision is justified
