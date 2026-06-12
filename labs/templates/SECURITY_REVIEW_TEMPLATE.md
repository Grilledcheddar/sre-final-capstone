# Security Review Template

**Synthetic Data Notice:** All data in this template is synthetic. Services, actors, credentials, and findings reference the OpsBridge simulation platform and do not represent real infrastructure, real vulnerabilities, or real personnel.

---

## Review Metadata

| Field | Value |
|---|---|
| Review Date | 2026-06-12 |
| Reviewer | security_reviewer |
| Scope | Full platform security review: IAM, secrets management, vulnerability summary, network exposure, audit log anomalies, container security |
| Environment | opsbridge.example.test (synthetic) |
| Approved By | platform_lead |

---

## Section 1: IAM Review

Review of identity and access management assignments. Flag any actor with permissions broader than their documented role requires.

| Actor | Permissions | Necessary | Flag |
|---|---|---|---|
| sre_oncall | Read/write on all namespaces; kubectl exec; rollout undo; secret read (ops namespace only) | Yes — required for incident response | No |
| platform_lead | Admin on all namespaces; deployment approve; cost dashboard read | Yes — required for leadership oversight | No |
| user_alpha | Read/write on production database; read on all service configs | Partially — write to production DB is broader than user_alpha's documented role (analytics access) | Yes — review and reduce to read-only |
| user_beta | Read on staging namespace; no production access | Yes — consistent with staging developer role | No |
| security_reviewer | Read-only on all namespaces; audit log read; secret metadata read (no secret values) | Yes — appropriate for security review function | No |

**IAM Summary:** One flag identified. user_alpha has write access to the production database without a documented business justification for that level of access. Recommend reducing to read-only and documenting the access rationale.

---

## Section 2: Secrets Management Review

Review of secrets rotation, access control, and storage practices.

| Secret ID | Description | Rotation Configured | Last Rotated | Risk |
|---|---|---|---|---|
| SEC-001 | opsbridge-api database connection string | No | Unknown | High — no rotation means a compromised credential remains valid indefinitely |
| SEC-002 | opsbridge-auth JWT signing key | No | 2026-01-15 | High — key is 148 days old; no rotation schedule configured |
| SEC-003 | opsbridge-gateway API key for upstream provider | Yes | 2026-05-01 | Low — rotated within the last 45 days |
| SEC-004 | sre_oncall PagerDuty integration token | No | Unknown | Medium — integration token exposure would allow alert suppression |
| SEC-005 | CI/CD pipeline deployment service account key | No | 2025-11-30 | High — key is over 6 months old; service account has deployment permissions |

**Secrets Management Summary:** 4 of 5 secrets lack rotation configuration. SEC-001, SEC-002, and SEC-005 are high risk. Immediate action: configure rotation for all secrets; rotate SEC-001, SEC-002, and SEC-005 immediately.

---

## Section 3: Vulnerability Summary

Summary of known vulnerabilities identified in the platform's synthetic vulnerability scan output.

| Vuln ID | CVE ID | Severity | Service | Status | Remediation | Deadline |
|---|---|---|---|---|---|---|
| SYN-VULN-001 | CVE-2025-11042 | Critical | opsbridge-api | Open | Update base image from node:18.12 to node:20-alpine | 2026-06-19 |
| SYN-VULN-002 | CVE-2025-08813 | High | opsbridge-auth | Open | Patch JWT library from 8.5.1 to 9.0.2 | 2026-06-26 |
| SYN-VULN-003 | CVE-2024-99301 | Medium | opsbridge-worker | In Progress | Update Python runtime from 3.10 to 3.12 | 2026-07-03 |
| SYN-VULN-004 | CVE-2024-77201 | Low | opsbridge-debug | Accepted | Debug service scheduled for decommission; remediation deferred | N/A |

**Vulnerability Summary:** 2 critical/high vulnerabilities are open with near-term deadlines. SYN-VULN-001 affects the primary API gateway and should be treated as the highest priority.

---

## Section 4: Network Exposure Review

Review of network-accessible resources and whether their exposure is appropriate.

| Resource | Port | Public | Intended | Risk |
|---|---|---|---|---|
| opsbridge-api ingress | 443 (HTTPS) | Yes | Yes — user-facing API | None |
| opsbridge-api ingress | 80 (HTTP) | Yes | No — should redirect to HTTPS | Low — HTTP access should be disabled or redirect-only |
| opsbridge-gateway | 22 (SSH) | Yes | No — SSH should be VPN-only | Critical — SSH exposed to the internet is a significant attack surface (SYN-RISK-002) |
| opsbridge-db | 5432 (PostgreSQL) | No | No — internal only | None |
| opsbridge-media-store | Storage API | Yes (public read) | No — no content is intended for public consumption | Critical — public read on object storage exposes all stored objects (SYN-RISK-001) |
| opsbridge-debug | 8080 (HTTP debug interface) | Yes (cluster-internal) | Partially — should be restricted to ops namespace | Medium — debug interface accessible to all namespaces increases blast radius of a compromise |

**Network Exposure Summary:** 2 critical findings. Disable public read on opsbridge-media-store immediately. Restrict SSH on opsbridge-gateway to VPN CIDR immediately.

---

## Section 5: Audit Log Anomaly Review

Review of audit log entries that deviate from expected access patterns.

| Timestamp | Actor | Action | Anomaly Type | Notes |
|---|---|---|---|---|
| 2026-06-10T14:33:00Z | user_beta | Accessed production secrets store (SEC-001) | Unexpected access — user_beta has no documented production access | user_beta has staging access only. This access should not have been possible. Review access control configuration for the secrets store. |
| 2026-06-11T23:47:00Z | sre_oncall | Executed `kubectl exec` into opsbridge-db pod with privilege escalation flag | Undocumented action | kubectl exec to the database pod is not in any runbook. Could indicate legitimate troubleshooting or lateral movement. Confirm with sre_oncall and document. |
| 2026-06-12T01:48:00Z | platform_lead | Approved opsbridge-api v2.4.1 deployment | Normal — logged for completeness | This is the deployment that caused SYN-INC-001. Not an anomaly; included for traceability. |

**Audit Log Summary:** 2 anomalies requiring investigation. user_beta's access to the production secrets store is the higher-priority finding; access should not have been possible given their role.

---

## Section 6: Container Security Summary

| Check | Status | Notes |
|---|---|---|
| Base images use distroless or alpine variants | Partial | opsbridge-api uses node:18.12 (not alpine); others use alpine |
| Containers run as non-root user | Partial | opsbridge-api container runs as root; others run as non-root |
| No privileged containers in production | Pass | No privileged: true in production manifests |
| Resource limits defined for all containers | Fail | opsbridge-worker has no memory limit defined |
| Image tags are pinned (not :latest) | Pass | All production images use specific version tags |
| Secrets not passed as environment variables | Fail | SEC-001 and SEC-002 are mounted as environment variables; should use a secrets manager volume mount |

**Container Security Summary:** 2 failures identified. opsbridge-api runs as root (high risk — container escape would grant root on the host node). Secrets should be mounted via secrets manager, not environment variables.

---

## Overall Risk Rating

**MEDIUM-HIGH**

Two critical risks are open (SYN-RISK-001, SYN-RISK-002). Multiple high-priority items exist in secrets management, container security, and vulnerability remediation. No evidence of active exploitation, but the attack surface is broader than appropriate for a production platform.

---

## Recommended Immediate Actions

1. Disable public read access on opsbridge-media-store (SYN-RISK-001) — Owner: platform_lead — Due: 2026-06-13
2. Restrict SSH (port 22) on opsbridge-gateway to VPN CIDR only (SYN-RISK-002) — Owner: platform_lead — Due: 2026-06-13
3. Rotate SEC-001, SEC-002, and SEC-005 — Owner: security_reviewer — Due: 2026-06-14
4. Update opsbridge-api base image to resolve SYN-VULN-001 — Owner: sre_oncall — Due: 2026-06-19
5. Investigate user_beta audit log anomaly and remediate access control gap — Owner: security_reviewer — Due: 2026-06-14
6. Configure opsbridge-api container to run as non-root user — Owner: platform_lead — Due: 2026-06-26

---

## Final Review Checklist

Before submitting this review:

- [ ] IAM review covers all actors with production access
- [ ] Secrets review covers all secrets with rotation status and risk rating
- [ ] Vulnerability summary includes CVE IDs, severity, and remediation deadlines
- [ ] Network exposure review covers all public-facing endpoints
- [ ] Audit log review covers the most recent 7-day period
- [ ] Container security checks are all documented with pass/fail/partial status
- [ ] Overall risk rating is stated
- [ ] Recommended immediate actions have owners and due dates
- [ ] The file is saved to `labs/evidence/13-security-review/`
