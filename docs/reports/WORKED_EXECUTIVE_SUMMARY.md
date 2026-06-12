# Worked Executive Summary — OpsBridge Platform Operations
# Document: WORKED_EXECUTIVE_SUMMARY.md
# For: platform_lead
# Prepared by: sre_oncall
# Date: 2026-06-01
# Period covered: 2026-05-01 to 2026-06-01
# Status: COMPLETE — study example

---

## Overall Platform Status: YELLOW

Platform is operational. One service (log-ingestion) is approaching SLO budget exhaustion.
Two HIGH-severity security remediations are in progress. Cost trend (+22% over 3 months)
is being addressed with three identified savings opportunities.

---

## SLO Compliance

**4 of 5 tracked services compliant with SLO targets for the 30-day window ending 2026-06-01.**

| Service               | SLO Target | Budget Consumed | Status    |
|-----------------------|------------|-----------------|-----------|
| opsbridge-api         | 99.5%      | 40.0%           | WATCH     |
| opsbridge-frontend    | 99.5%      | 59.7%           | WATCH     |
| ticket-service        | 99.0%      | 4.2%            | GREEN     |
| log-ingestion         | 99.0%      | 71.8%           | CRITICAL  |
| alert-manager         | 99.9%      | 7.9%            | GREEN     |

**Key callout — API (opsbridge-api):** Consumed 40% of its 30-day error budget due to the
May 22 incident (SYN-INC-001). No further incidents this window before June 1 are required
for the service to close within budget. The incident root cause (missing readiness probe) has
been identified. A re-deployment with the probe fix is scheduled for 2026-06-07.

**Key callout — Log-ingestion:** 71.8% of budget consumed with 9 days remaining.
An SLO ADR has been filed (ADR-2026-004). A burn rate alert is being implemented.
Reliability investment (memory limits, circuit breaker, dead-letter queue) is scheduled for Q3.

---

## Incidents This Month

| Incident ID  | Title                               | Severity | Duration    | Status   |
|--------------|-------------------------------------|----------|-------------|----------|
| SYN-INC-001  | opsbridge-api 503 — readiness probe absent | SEV-2 | 50 min (18 min user-visible) | RESOLVED |
| SYN-INC-002  | opsbridge-frontend nginx config error | SEV-3 | 203 min (partial availability) | RESOLVED |

**Total SEV-2 incidents:** 1 (down from 2 in prior month)
**Total SEV-3 incidents:** 1
**Mean time to detect (SYN-INC-001):** 2 minutes (alert fired at 14:23, incident opened 14:23)
**Mean time to resolve (SYN-INC-001):** 50 minutes (18 minutes user-visible impact)
**Postmortem completed:** Yes — 2026-05-24. Five action items assigned and tracked.

---

## Open Risks

**HIGH Severity (2 — immediate action required):**

1. **Object storage public read (SYN-RISK-001):** Production log bucket SYN-CR-006 had public
   read access enabled — log data was readable by unauthenticated external parties.
   **Status:** Remediation in progress (sre_oncall). Expected complete by end of 2026-06-01.

2. **SSH port 22 open to internet (SYN-RISK-002):** Production cluster nodes were accessible via
   SSH from any internet address. **Status:** Remediation in progress (sre_oncall).
   Expected complete by end of 2026-06-01.

**MEDIUM Severity (2):**

3. **user_beta over-permissioned (SYN-RISK-006):** QA account granted admin on ticket-service.
   **Status:** Planned remediation. Owner: security_reviewer. ETA: 2026-06-05.

4. **3 secrets without rotation (SYN-RISK-003):** DB credentials, JWT secret, SMTP credentials
   all exceed 90-day rotation policy. **Status:** Remediation scheduled. Owner: sre_oncall.
   ETA: 2026-06-08.

**Additional security findings in queue (scheduled, not emergency):**
- 2 HIGH CVEs in deployed images (log-ingestion, frontend) — patch deployments scheduled
- Prometheus monitoring endpoint without MFA — oauth2-proxy deployment scheduled
- Image scanner not in CI pipeline — being added

---

## Cost Trend

**Monthly infrastructure cost (May 2026):** $1,847/mo
**3-month trend:** +22% (from $1,513/mo in March 2026)
**Driver of increase:** Staging cluster over-provisioning after Q4 load tests, monitoring log
volume growth, CDN cache inefficiency.

**Actions being taken (three identified savings opportunities):**

| Opportunity                        | Monthly Saving | Timeline    | Owner      |
|------------------------------------|----------------|-------------|------------|
| Staging cluster: 3 nodes → 1 + autoscaler | ~$63/mo   | 2026-06-06  | sre_oncall |
| CDN cache policy fix (TTL update)  | ~$10/mo        | 2026-06-04  | sre_oncall |
| Staging DB decommission (pending investigation) | ~$55/mo | 2026-06-17 | platform_lead |

**Total confirmed savings:** $73-$128/mo pending investigation outcomes.

---

## Actions Taken This Month

1. **Rollback and re-deployment (SYN-INC-001):** opsbridge-api rolled back from v2.1.4 to
   v2.1.3 at 14:31 UTC on 2026-05-22. User-visible impact ended at 14:41 UTC. Service has
   been stable since.

2. **Postmortem completed (SYN-INC-001):** Blameless postmortem conducted 2026-05-24. Root
   cause: missing readiness probe in deployment template. Five action items assigned with dates.
   Deployment template fix due 2026-06-05; CI manifest linting due 2026-06-12.

3. **Security remediations initiated:** Object storage public read and SSH exposure identified
   during security review. Remediation initiated on 2026-06-01 (same day as discovery).

4. **SLO ADR filed for log-ingestion:** ADR-2026-004 accepted — keep 99.0% SLO, add burn rate
   alert, schedule Q3 reliability investment. Burn rate alert implementation in progress.

5. **Secrets rotation initiated:** opsbridge-db-credentials rotation scheduled for 2026-06-05.

---

## Recommended Next Actions

**Action 1 — Remediate object storage and SSH exposure (IMMEDIATE)**
Both HIGH-severity network exposures must be confirmed closed before end of business 2026-06-01.
Owner: sre_oncall. Verification: cloud CLI commands confirming rule changes applied.

**Action 2 — Add error rate burn rate alerts to prevent user-visible incidents (by 2026-06-12)**
SYN-INC-001 impact lasted 18 minutes. A 5-minute burn rate alert (rather than a 1-minute
instantaneous alert) would have fired earlier in the incident lifecycle, potentially allowing
faster response. The alert would also have caught the log-ingestion budget consumption pattern
before it reached 71.8%. Owner: sre_oncall.

**Action 3 — Review staging cost waste ($150+/mo savings available) (by 2026-06-17)**
Three identified opportunities totaling $73-$128/mo. Staging cluster and CDN changes are
low-risk and should proceed immediately. Staging DB decommission requires stakeholder
sign-off from user_alpha and user_beta. Owner: platform_lead (decision authority).

---

*Prepared by: sre_oncall*
*Date: 2026-06-01*
*Next scheduled review: 2026-07-01*
*Distribution: platform_lead (primary), security_reviewer (cc for security sections)*
