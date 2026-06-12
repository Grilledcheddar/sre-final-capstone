# Worked Defensive Security Review — OpsBridge Platform
# Document: WORKED_DEFENSIVE_SECURITY_REVIEW.md
# Prepared by: sre_oncall
# Reviewed by: security_reviewer
# Review date: 2026-06-01
# Status: COMPLETE — study example

---

## Review Scope

This security review covers the OpsBridge platform infrastructure, IAM configuration, secrets
management, vulnerability posture, network exposure, audit log anomalies, and container security.
The review is conducted using data from the synthetic data directory and infrastructure manifests.

**Review period:** 2026-05-01 to 2026-06-01
**Systems in scope:** All 8 OpsBridge services, supporting infrastructure, IAM accounts,
secrets, network configuration

---

## Section 1 — IAM Review

### Methodology
1. Export all IAM role bindings from cloud provider
2. For each account, list granted roles and compare to least-privilege principle
3. Flag accounts with roles broader than their operational need

### IAM Accounts Reviewed

| Account          | Role(s) Granted                                  | Operational Need                   | Finding           |
|------------------|--------------------------------------------------|------------------------------------|-------------------|
| user_alpha       | developer (ops-prod read, staging read/write)    | Development access                 | APPROPRIATE       |
| user_beta        | developer + ticket-service-admin                 | QA access                          | OVER-PERMISSIONED |
| sre_oncall       | ops-prod read/write, rollback, alert ACK          | On-call response                   | APPROPRIATE       |
| platform_lead    | ops-prod admin (all resources, all namespaces)   | Platform engineering lead          | FLAG — see below  |
| security_reviewer | security-audit-read, IAM-read                   | Security audit access              | APPROPRIATE       |
| db-backup (cron) | user_alpha credential (not service account)      | Database backup job                | OVER-PERMISSIONED |

### Finding 1: user_beta granted admin on ticket-service

**Evidence:**
```
Account:       user_beta
Role binding:  ticket-service-admin (grants: create, read, update, delete on all ticket resources)
Granted by:    platform_lead on 2026-03-12
Justification: "QA needed to reset test tickets" (comment in IAM change log)
Current need:  QA testing — typically needs read + create, not delete or admin functions
```

**Risk:** user_beta with admin access to ticket-service can delete production tickets or modify
ticket status outside of the intended workflow. A compromised user_beta account could corrupt
incident records.

**Recommendation:** Remove ticket-service-admin. Grant ticket-service-qa role (read + create only).
**Owner:** security_reviewer
**ETA:** 2026-06-05

### Finding 2: platform_lead has write on all prod resources

**Evidence:**
```
Account:       platform_lead
Role binding:  ops-prod-admin (grants: all actions on all resources in ops-prod namespace)
Granted by:    admin bootstrap (initial setup)
Current need:  Platform engineering: deployments, config changes, escalation response
```

**Assessment:** platform_lead's ops-prod-admin role is FUNCTIONALLY APPROPRIATE for the role —
a platform lead does need broad production access for emergency response and platform-wide
changes. However, the principle of least privilege recommends breaking admin into specific
capabilities and requiring MFA for destructive operations.

**Flag, not immediate remediation:** This is a correct-but-could-be-improved situation, not a
violation. Flag for Q3 hardening review:
- Consider breaking ops-prod-admin into: ops-prod-deploy, ops-prod-config, ops-prod-emergency
- Require MFA step-up for ops-prod-emergency (destructive operations)

**Recommendation:** Accept current state; schedule least-privilege review for Q3 2026.
**Owner:** platform_lead (self-review with security_reviewer)
**ETA:** 2026-07-31

---

## Section 2 — Secrets Management

### Methodology
1. List all secrets in the secrets manager
2. For each secret, check last rotation date
3. Flag secrets with no rotation or rotation older than 90 days (policy threshold)

### Secrets Inventory (SYN-CR-009 group)

| Secret Name                  | Service          | Last Rotation     | Days Since Rotation | Finding          |
|------------------------------|------------------|-------------------|---------------------|------------------|
| opsbridge-db-credentials     | All services     | 2026-01-15        | 137 days            | NO ROTATION      |
| opsbridge-api-jwt-secret     | auth-service     | 2026-02-28        | 93 days             | NO ROTATION (borderline) |
| opsbridge-smtp-credentials   | notification-svc | 2025-11-20        | 193 days            | NO ROTATION      |
| opsbridge-pagerduty-key      | alert-manager    | 2026-04-01        | 61 days             | WITHIN POLICY    |
| opsbridge-cdn-signing-key    | opsbridge-api    | 2026-05-01        | 31 days             | WITHIN POLICY    |

**Policy:** Secrets must be rotated every 90 days or more frequently.

**Finding:** 3 secrets without rotation (opsbridge-db-credentials, opsbridge-api-jwt-secret,
opsbridge-smtp-credentials) violate the 90-day rotation policy.

**Critical concern:** opsbridge-db-credentials has not been rotated in 137 days. This is the
credential used by all services to connect to the production database. If this credential is
compromised, all services are vulnerable. Additionally, the db-backup cron job uses user_alpha's
credentials to access this secret — an indirect exposure path.

### Remediation Plan

```bash
# Rotate opsbridge-db-credentials (coordinate with all services — requires rolling restart)
# Step 1: Generate new password
NEW_DB_PASS=$(openssl rand -base64 32)

# Step 2: Update secret in secrets manager
cloud secrets versions add opsbridge-db-credentials --data-file=<(echo -n "$NEW_DB_PASS")

# Step 3: Update DB user password
psql -h db.opsbridge.example.test -U admin -c \
  "ALTER USER opsbridge_app PASSWORD '$NEW_DB_PASS';"

# Step 4: Rolling restart of all services to pick up new secret version
kubectl rollout restart deployment/opsbridge-api -n ops-prod
kubectl rollout restart deployment/ticket-service -n ops-prod
# [repeat for all services that use this credential]

# Step 5: Verify old credential version is disabled
cloud secrets versions disable opsbridge-db-credentials/versions/previous
```

**Owner:** sre_oncall
**ETA:** Rotate db-credentials by 2026-06-05; JWT secret by 2026-06-08; SMTP by 2026-06-08

---

## Section 3 — Vulnerability Summary

### Methodology
1. Run container image scanner against all images in the registry
2. Identify CVEs with CVSS score >= 7.0 (HIGH or CRITICAL)
3. Check if the image version with the CVE is currently deployed

### Scan Results

| Image                          | Version | CVE          | CVSS | Severity | Deployed? | Action Required        |
|--------------------------------|---------|--------------|------|----------|-----------|------------------------|
| opsbridge-api                  | v2.0.9  | CVE-2025-1847 | 9.8  | CRITICAL | NO        | Remove from registry   |
| opsbridge-api                  | v2.1.3  | none          | —    | CLEAN    | YES       | Current stable version |
| log-ingestion                  | v1.4.2  | CVE-2025-3391 | 7.5  | HIGH     | YES       | Patch or upgrade       |
| opsbridge-frontend             | v3.2.1  | CVE-2026-0012 | 8.1  | HIGH     | YES       | Patch or upgrade       |
| ticket-service                 | v2.0.1  | none          | —    | CLEAN    | YES       | No action              |
| auth-service                   | v1.9.4  | none          | —    | CLEAN    | YES       | No action              |
| alert-manager                  | v1.1.0  | none          | —    | CLEAN    | YES       | No action              |
| metrics-collector              | v0.8.3  | none          | —    | CLEAN    | YES       | No action              |
| notification-svc               | v0.4.1  | none          | —    | CLEAN    | YES       | No action              |

**Finding 1 (CRITICAL — old image still in registry):**
opsbridge-api v2.0.9 has a CRITICAL CVE (CVE-2025-1847, CVSS 9.8 — remote code execution in
HTTP parsing library) but is NOT currently deployed. However, it remains in the container
registry. If it were accidentally deployed (via tag override or CI error), it would expose a
critical RCE vulnerability. Old images with critical CVEs must be removed from the registry.

```bash
# Remove old vulnerable image from registry
cloud container images delete registry.opsbridge.example.test/opsbridge-api:v2.0.9 --quiet
# Verify removal
cloud container images list-tags registry.opsbridge.example.test/opsbridge-api | grep v2.0.9
# Expected: no output
```

**Finding 2 (HIGH — log-ingestion, deployed):**
CVE-2025-3391 in log-ingestion v1.4.2: Server-Side Request Forgery (SSRF) in gRPC library.
CVSS 7.5. Service is deployed and receiving data from all other services.

**Remediation:** Upgrade log-ingestion base image to v1.4.3 (patch available). Schedule for
next maintenance window (2026-06-07 09:00-11:00 UTC, low-traffic window).

**Finding 3 (HIGH — frontend, deployed):**
CVE-2026-0012 in opsbridge-frontend v3.2.1: Prototype pollution in bundled npm dependency.
CVSS 8.1. The vulnerable code path is in server-side rendering — if opsbridge-frontend uses
SSR, this is actively exploitable.

**Remediation:** Run `npm audit fix` in frontend build, rebuild image, deploy patch version.
Check if SSR is enabled — if not, risk is reduced but image should still be patched.

**Owner:** sre_oncall (registry cleanup, image builds), platform_lead (deployment coordination)
**ETA:** Registry cleanup: 2 hours. Log-ingestion patch: 2026-06-07. Frontend patch: 2026-06-10.

---

## Section 4 — Network Exposure

### Findings Summary

| Exposure ID  | Resource                        | Finding                              | Severity | Remediation              |
|--------------|---------------------------------|--------------------------------------|----------|--------------------------|
| NET-001      | SYN-CR-006 (object storage)     | Public read enabled                  | HIGH     | Disable — see decision record |
| NET-002      | sg-ops-prod-nodes               | SSH port 22 open to 0.0.0.0/0        | HIGH     | Restrict to VPN — see decision record |
| NET-003      | metrics.opsbridge.example.test  | Prometheus endpoint without MFA      | MEDIUM   | Add OAuth2 proxy or restrict to internal |
| NET-004      | SYN-SVC-008 notification-svc    | No NetworkPolicy — can reach all pods | MEDIUM   | Add restricting NetworkPolicy |
| NET-005      | SYN-SVC-007 metrics-collector   | Reachable from outside ops-prod namespace | LOW  | Add namespace egress restriction |

**NET-001 and NET-002** are addressed in `WORKED_SECURITY_RISK_DECISION.md`.

**NET-003 — Prometheus without MFA:**
The metrics endpoint at `metrics.opsbridge.example.test` is accessible without multi-factor
authentication. This endpoint exposes:
- Service dependency graphs (via metric labels)
- Request volumes per endpoint (operational intelligence)
- Error rates (may reveal exploitable failure modes)

While not a direct compromise vector, unauthenticated Prometheus access is reconnaissance-enabling.

**Remediation:** Deploy oauth2-proxy in front of Prometheus with SSO requirement.

```yaml
# infra/k8s/monitoring/oauth2-proxy.yaml (simplified)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: oauth2-proxy
  namespace: monitoring
spec:
  template:
    spec:
      containers:
        - name: oauth2-proxy
          image: quay.io/oauth2-proxy/oauth2-proxy:v7.6.0
          args:
            - --upstream=http://prometheus:9090
            - --provider=oidc
            - --oidc-issuer-url=https://auth.opsbridge.example.test
            - --email-domain=opsbridge.example.test
```

**Owner:** sre_oncall, **ETA:** 2026-06-15

---

## Section 5 — Audit Log Anomalies

### Methodology
Review audit logs for the past 30 days for:
- Access outside normal business hours by non-on-call accounts
- Multiple failed authentication attempts
- Privilege escalation events
- Mass data access (unusual volume)

### Anomaly Report

**Anomaly 1: user_alpha secret access at 02:14 UTC (2026-05-31)**

Documented and investigated in `WORKED_SECURITY_RISK_DECISION.md`. Root cause: db-backup cron job
running under user_alpha credentials. Remediation in progress (create service account).
Risk reassessed: MEDIUM (was HIGH before investigation).

**Anomaly 2: user_beta — 3 failed login attempts**

```
Timestamp:  2026-05-29 16:44:12 UTC, 16:44:38 UTC, 16:44:59 UTC
Account:    user_beta
IP:         10.42.87.14 (internal VPN)
Result:     FAILED (invalid MFA token)
4th attempt: 16:45:21 UTC — SUCCESS
Context:    user_beta is QA role; 3 failed MFA attempts in 27 seconds before success
```

**Assessment:** Pattern is consistent with a user fumbling their MFA token (e.g., token expired
between read and entry). Internal IP confirms corporate VPN. Ultimately succeeded with correct
MFA. NOT flagged as account compromise — flagged as noteworthy.

**Observation threshold:** If user_beta fails MFA 3+ times without success within 24 hours,
automatically lock account and alert security_reviewer. Current threshold is 5 failures.

**Recommendation:** Reduce automated lockout threshold from 5 to 3 failed MFA attempts.
**Owner:** security_reviewer, **ETA:** 2026-06-10.

**Anomaly 3: No anomalies found for sre_oncall, platform_lead, security_reviewer**

Access patterns for these accounts were reviewed and are consistent with expected operational
activity. sre_oncall had elevated access on 2026-05-22 (incident response — expected).

---

## Section 6 — Container Security

### Image Scanner Status

**Finding:** Image scanner is disabled in the CI pipeline.

```yaml
# Current .github/workflows/deploy.yaml (simplified)
steps:
  - name: Build image
    run: docker build -t $IMAGE .
  - name: Push image
    run: docker push $IMAGE
  - name: Deploy
    run: kubectl apply -f infra/k8s/
# NOTE: No image scan step present
```

This means CVEs in new images are not detected at build time — only detected by post-deployment
registry scanning (which found the 3 CVEs above, but after images were already pushed to
registry and potentially deployed).

**Recommendation:** Add image scanning to CI pipeline before push step.

```yaml
# Add to .github/workflows/deploy.yaml
  - name: Scan image for vulnerabilities
    uses: aquasecurity/trivy-action@master
    with:
      image-ref: ${{ env.IMAGE }}
      format: 'table'
      exit-code: '1'       # Fail CI if CRITICAL CVEs found
      ignore-unfixed: true
      severity: 'CRITICAL,HIGH'
```

**Owner:** platform_lead, **ETA:** 2026-06-12

**Finding:** Old image with CRITICAL CVE (opsbridge-api v2.0.9) remains in registry.
Addressed in Section 3 above.

---

## Section 7 — Risk Register

| Risk ID      | Category            | Description                                            | Severity | Status              | Owner             | ETA         |
|--------------|---------------------|--------------------------------------------------------|----------|---------------------|-------------------|-------------|
| SYN-RISK-001 | Network Exposure    | Object storage SYN-CR-006 public read enabled          | HIGH     | REMEDIATION STARTED | sre_oncall        | 2026-06-01  |
| SYN-RISK-002 | Network Exposure    | SSH port 22 open to 0.0.0.0/0                          | HIGH     | REMEDIATION STARTED | sre_oncall        | 2026-06-01  |
| SYN-RISK-003 | Secrets Management  | 3 secrets without rotation (db, jwt, smtp)             | HIGH     | REMEDIATION PLANNED | sre_oncall        | 2026-06-08  |
| SYN-RISK-004 | Vulnerability       | HIGH CVE in log-ingestion v1.4.2 (deployed)            | HIGH     | PATCH SCHEDULED     | platform_lead     | 2026-06-07  |
| SYN-RISK-005 | Vulnerability       | HIGH CVE in frontend v3.2.1 (deployed)                 | HIGH     | PATCH SCHEDULED     | platform_lead     | 2026-06-10  |
| SYN-RISK-006 | IAM                 | user_beta over-permissioned on ticket-service          | MEDIUM   | REMEDIATION PLANNED | security_reviewer | 2026-06-05  |

**Additional findings (informational — not in risk register at this time):**
- Prometheus endpoint without MFA (NET-003) — scheduled for 2026-06-15
- Container image scanner disabled in CI — scheduled for 2026-06-12
- platform_lead least-privilege review — scheduled for Q3 2026
- MFA lockout threshold reduction — scheduled for 2026-06-10

---

## Overall Risk Rating: HIGH

**Rationale:**

The platform has two immediate remediations in progress for HIGH-severity network exposures
(SYN-RISK-001, SYN-RISK-002). Additionally, two HIGH-severity CVEs are present in deployed
images (SYN-RISK-004, SYN-RISK-005). The combination of active network exposures + deployed
vulnerable images = HIGH overall risk rating.

The platform would be rated MEDIUM if:
- Both network exposures are remediated (SYN-RISK-001, SYN-RISK-002)
- Patch deployment is completed for log-ingestion and frontend

The platform would be rated LOW if, additionally:
- Secrets rotation is complete
- IAM finding remediated
- Image scanner added to CI

**Immediate actions required (within 24 hours):**
1. Disable SYN-CR-006 public read — IN PROGRESS (sre_oncall)
2. Restrict SSH port 22 to VPN CIDR — IN PROGRESS (sre_oncall)

**Actions required within 7 days:**
3. Rotate opsbridge-db-credentials
4. Remove CVE-impacted old image from registry
5. Schedule log-ingestion and frontend patches

---

## Validation Checklist

- [x] IAM review with 2 over-permissioned accounts identified
- [x] platform_lead flagged as correct but review recommended
- [x] Secrets management: 3 secrets without rotation identified
- [x] Vulnerability summary: 1 critical (old image), 2 high (deployed)
- [x] Network exposure: 3 unintended exposures documented
- [x] Audit log anomalies: 2 anomalies investigated
- [x] Container security: scanner disabled finding documented
- [x] Risk register: 6 entries (SYN-RISK-001 through SYN-RISK-006)
- [x] Overall risk rating: HIGH with justification
