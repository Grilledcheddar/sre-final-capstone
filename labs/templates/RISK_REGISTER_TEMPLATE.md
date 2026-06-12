# Risk Register Template

**Synthetic Data Notice:** All data in this template is synthetic. Services, risks, and personnel reference the OpsBridge simulation platform and do not represent real infrastructure or real vulnerabilities.

---

## Purpose

Document known risks to the platform across security, reliability, cost, and operational domains. For each risk, record its likelihood, impact, current controls, recommended remediation, owner, and target date. A risk register is a living document: risks are added when identified, updated as remediation progresses, and closed when mitigated or accepted.

## When to Use This Template

- Following a security review, architecture review, or incident postmortem
- As part of quarterly reliability planning
- Whenever a new risk is identified during operations

---

## Review Metadata

| Field | Value |
|---|---|
| Review Date | 2026-06-12 |
| Reviewer | security_reviewer |
| Platform | opsbridge.example.test (synthetic) |
| Approved By | platform_lead |

---

## Risk Scoring

Likelihood and impact are scored on a 1–5 scale:

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Very unlikely | Minimal — no user impact |
| 2 | Unlikely | Minor — brief degradation |
| 3 | Possible | Moderate — partial service impact |
| 4 | Likely | Significant — major service impact |
| 5 | Very likely | Severe — full outage or data loss |

Risk score = likelihood × impact. Priority thresholds:

- **Critical:** score 16–25
- **High:** score 10–15
- **Medium:** score 5–9
- **Low:** score 1–4

---

## Risk Register

| risk_id | description | category | likelihood | impact | risk_score | current_controls | recommended_remediation | owner | priority | target_date | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SYN-RISK-001 | Object storage bucket (opsbridge-media-store) has public read access enabled. No content in this bucket is intended for public consumption. Public read access exposes all stored objects to the internet without authentication. | Security | 4 | 4 | 16 | None — no access restriction is currently configured | Disable public read access on opsbridge-media-store immediately. Audit existing objects for sensitive content. Enable access logging. Configure bucket policy to restrict access to service accounts only. | security_reviewer | Critical | 2026-06-19 | Open |
| SYN-RISK-002 | SSH port 22 is exposed on the opsbridge-gateway ingress to the public internet. SSH should be restricted to the VPN CIDR or disabled entirely in favor of API-based access controls. | Security | 3 | 5 | 15 | VPN is required for production access to most services, but the firewall rule for port 22 on opsbridge-gateway is not VPN-restricted. | Modify the firewall rule to allow SSH only from the corporate VPN CIDR (192.168.10.0/24 in the synthetic environment). Conduct a review of all other publicly exposed ports. | platform_lead | Critical | 2026-06-19 | Open |
| SYN-RISK-003 | opsbridge-db runs as a single replica with no high-availability configuration. A database restart or node failure will cause complete database unavailability for all dependent services (opsbridge-api, opsbridge-auth, opsbridge-worker). | Reliability | 3 | 5 | 15 | Daily synthetic backups are configured. Restore time is estimated at 15–30 minutes. | Add a read replica for failover. Configure automated failover with a 60-second detection window. Alternatively, document the single-replica risk as accepted and set an SLO target consistent with the expected availability (not 99.9%). | platform_lead | High | 2026-07-10 | Open |
| SYN-RISK-004 | 4 of 5 platform secrets lack rotation configuration. SEC-001 (database connection string) and SEC-002 (JWT signing key) are particularly high risk because they are used by Tier 1 services and have no known last-rotation date. | Security | 3 | 4 | 12 | Secrets are stored in the platform secrets store, not in plaintext. Access is logged. | Configure automatic rotation for all secrets. Manually rotate SEC-001, SEC-002, and SEC-005 immediately. Set a rotation schedule of 90 days for high-risk secrets. | security_reviewer | High | 2026-06-19 | Open |
| SYN-RISK-005 | opsbridge-api container runs as root. If the container is compromised, the attacker would have root access on the host node, significantly increasing the blast radius of a container escape. | Security | 2 | 5 | 10 | No privileged: true flag is set. Network policies restrict pod-to-pod traffic. | Update the opsbridge-api Dockerfile to specify a non-root USER. Validate that the application starts correctly under a non-root context. | platform_lead | High | 2026-06-26 | Open |
| SYN-RISK-006 | Staging compute cluster (opsbridge-staging-cluster) is running continuously at full capacity, including during nights and weekends when no development activity occurs. Monthly cost of the staging cluster is $312, approximately 33% of total platform cost. | Cost | 4 | 2 | 8 | None — no automated scaling or scheduled shutdown is configured | Implement scheduled shutdown of the staging cluster during nights (22:00–07:00 local) and weekends. Estimated savings: $156/month (50% reduction). Risk of action: development teams must be notified and workflows updated to accommodate the shutdown schedule. | platform_lead | Medium | 2026-07-10 | Open |

---

## Final Review Checklist

Before submitting this register:

- [ ] Every risk entry has a risk_id, description, category, likelihood, impact, and score
- [ ] Every entry has a current_controls field — if no controls exist, state "None"
- [ ] Every entry has a recommended_remediation that is specific and actionable
- [ ] Every entry has a named owner (not a team name, a specific persona)
- [ ] Every entry has a priority (critical/high/medium/low) consistent with the score
- [ ] Every entry has a target_date and a status
- [ ] Critical risks have target dates within 7 days
- [ ] High risks have target dates within 30 days
- [ ] The register is reviewed by at least one person other than the author
- [ ] The file is saved to `labs/evidence/14-risk-register/`
