# Change Records

> All data in this file is synthetic and for learning purposes only.

| Change ID | Date | Description | Owner | Environment | Risk | Approved By | Outcome |
|---|---|---|---|---|---|---|---|
| SYN-CHANGE-001 | 2026-05-22 | Deploy opsbridge-api:v2.1.0 — rolling update from v2.0.9; includes new alert routing integration | platform_lead | prod | medium | platform_lead | CAUSED-INCIDENT-SYN-INC-001 — deployment lacked readiness probe; pods added to LB before ready; 47-min outage |
| SYN-CHANGE-002 | 2026-05-22 | Emergency rollback opsbridge-api to v2.0.9 — incident mitigation | sre_oncall | prod | low | platform_lead | success — all pods healthy within 5 minutes of rollback; error rate returned to baseline |
| SYN-CHANGE-003 | 2026-05-25 | Deploy opsbridge-api:v2.1.1 — v2.1.0 features plus readiness probe fix; validated in staging | platform_lead | prod | medium | platform_lead | success — deployment completed with zero errors; readiness probe passed on all pods |
| SYN-CHANGE-004 | 2026-06-01 | TLS certificate rotation on opsbridge-lb-prod — replace cert-v1-expires-2026-03 with cert-v2-expires-2027-03 | platform_lead | prod | low | platform_lead | success — zero-downtime cert swap; new cert validated on 2026-06-01 |
| SYN-CHANGE-005 | 2026-06-01 | Update monitoring workspace retention policy from 30 days to 90 days | sre_oncall | prod | low | platform_lead | success — retention updated; storage cost increase of ~$45/mo projected |
| SYN-CHANGE-006 | 2026-06-03 | Attach WAF policy opsbridge-waf-basic to opsbridge-cdn-prod | platform_lead | prod | medium | platform_lead | pending — awaiting final platform_lead sign-off per SYN-TICKET-008; staged rollout planned |
| SYN-CHANGE-007 | 2026-05-28 | Resize opsbridge-k8s-staging node pool from 6 nodes to 3 nodes — right-size over-provisioned cluster | sre_oncall | staging | low | platform_lead | success — staging cluster running on 3 nodes; all staging workloads healthy; $50/mo saving |
| SYN-CHANGE-008 | 2026-04-12 | Reschedule batch reporting jobs to 02:00-04:00 UTC off-peak window — post-incident SYN-INC-002 action | sre_oncall | prod | low | platform_lead | success — batch jobs running off-peak; no further DB replication lag events correlated with batch jobs |
