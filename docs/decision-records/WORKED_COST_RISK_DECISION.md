# Worked Cost Risk Decision Record — OpsBridge Platform
# Document: WORKED_COST_RISK_DECISION.md
# Prepared by: sre_oncall
# Reviewed by: platform_lead
# Decision date: 2026-06-01
# Status: COMPLETE — study example

---

## Purpose

This document records the identification, analysis, and decisions for the top three cost waste
candidates identified in the OpsBridge infrastructure cost review for the 3-month period
ending 2026-05-31.

Cost waste identification is part of the SRE reliability practice — over-provisioned resources
often mask reliability issues, and decommissioning unused resources reduces configuration drift
and attack surface.

---

## Cost Review Context

| Metric                          | Value                              |
|---------------------------------|------------------------------------|
| Review period                   | 2026-03-01 to 2026-05-31 (3 months) |
| Total monthly infrastructure cost | $1,847/mo (average over 3 months) |
| Cost trend                      | +22% over 3 months                 |
| Primary cost driver             | Compute (staging cluster, prod DB) |
| Review conducted by             | sre_oncall                         |
| Data source                     | Synthetic billing export: `data/billing/billing-export-2026-05.csv` |

**Cost trend concern:** A 22% cost increase over 3 months with no corresponding increase in user
traffic or new service deployments indicates waste or uncontrolled growth. This warrants a
structured review.

---

## Cost Category Breakdown (May 2026)

| Category                | Monthly Cost | % of Total | YoY Change |
|-------------------------|-------------|------------|------------|
| Production compute      | $842/mo      | 45.6%      | +8%        |
| Production database     | $387/mo      | 20.9%      | +5%        |
| Staging compute         | $95/mo       | 5.1%       | +45%       |
| Staging database        | $55/mo       | 3.0%       | +10%       |
| CDN / egress            | $31/mo       | 1.7%       | +18%       |
| Object storage          | $28/mo       | 1.5%       | +2%        |
| Monitoring / logging    | $187/mo      | 10.1%      | +35%       |
| Other                   | $222/mo      | 12.0%      | +15%       |

**Top candidates for waste review:** Staging compute (+45%), staging database (+10%), CDN (+18%).

---

## Waste Candidate 1: Staging Cluster Over-Provisioned

### Evidence

```
Resource:           staging-cluster (ops-staging namespace)
Current config:     3 nodes, n2-standard-4 (4 vCPU, 16GB RAM each)
Monthly cost:       $95/mo
Average CPU usage:  8.3% (observed over 30 days via metrics)
Average memory:     14.2% 
Peak CPU:           31% (during CI pipeline runs, ~2x/day, 15-minute bursts)
Active deployments: 4 services (opsbridge-api, ticket-service, log-ingestion, auth-service)
Pods running:       12 (out of capacity for 48)
Node utilization:   4 nodes needed only during CI — 3 nodes idle 94% of the time
```

**Analysis:** Three n2-standard-4 nodes are running at 8% CPU utilization. The staging
environment was originally sized for load testing that was completed in Q4 2025 and not
subsequently re-sized. Current usage is development validation only — not load testing.

**Recommended change:** Reduce from 3 nodes to 1 node in staging cluster.

```bash
# Review current node count
kubectl get nodes -l env=staging

# Update node pool
cloud container node-pools update staging-default \
  --cluster=opsbridge-staging \
  --num-nodes=1 \
  --zone=us-central1-a

# Verify
kubectl get nodes -l env=staging
# Expected: 1 node
```

**Projected saving:**
```
Current: 3 nodes × $31.67/node/mo = $95/mo
After:   1 node × $31.67/node/mo  = $31.67/mo
Monthly saving: ~$63/mo
Annual saving:  ~$756/yr
```

**Risk of this change:**
- CI pipelines may be slower if all 12 pods compete for 1 node's resources during peak
- Load test capability removed (acceptable — load testing uses dedicated pipeline)
- If a developer spins up a resource-heavy test, pod scheduling may fail

**Mitigation:** Add a cluster autoscaler with min=1, max=2 nodes to handle CI burst without
permanent 3-node overhead.

### Decision: Act — Reduce to 1 Node with Autoscaler

**Owner:** sre_oncall
**Timeline:** Implement within 5 business days (by 2026-06-06)
**Validation:** Monitor staging CI run success rate for 1 week post-change. Revert if CI failure
rate exceeds 5%.

---

## Waste Candidate 2: Staging Database — No Encryption, No Backup, Unvalidated Use

### Evidence

```
Resource:           opsbridge-staging-db (PostgreSQL 14.8)
Monthly cost:       $55/mo
Encryption:         DISABLED (at-rest encryption not configured)
Automated backup:   DISABLED
Last backup:        Never
Data freshness:     Production snapshot from 2026-03-15 (synthetic, anonymized)
Active connections: 2-4 (only during business hours, Mon-Fri 09:00-18:00 UTC)
Weekend activity:   0 connections (confirmed over 4 weekends)
Known users:        user_alpha (development), user_beta (QA)
```

**Analysis:** The staging database has two significant issues beyond cost:

1. **Security issue:** No encryption at rest in a DB that contains a production data snapshot.
   Even synthetic/anonymized, this violates the team's data handling policy.

2. **Reliability issue:** No backup means if the staging DB is corrupted, the snapshot must be
   re-generated from production — an operational burden with compliance implications.

3. **Cost issue:** $55/mo for a database with 0 weekend connections is a reasonable decommission
   candidate if staging work can be validated to not require it.

**Options for this resource:**
- **A) Decommission:** If user_alpha and user_beta confirm they don't need persistent staging DB,
  decommission it and use ephemeral test databases (created/destroyed per CI run)
- **B) Keep but fix:** Enable encryption and backup; accept the $55/mo; fix the security issues
- **C) Downsize:** Move to a smaller instance class (~$25/mo) and enable encryption/backup

**Why decommission requires careful investigation:**
Decommissioning a database that is in active (if infrequent) use without stakeholder sign-off
risks breaking developer workflows. The 0-connection weekends may mean the DB is used only
during business hours — not that it is unused. We must get explicit sign-off from user_alpha
and user_beta before decommissioning.

### Decision: Investigate Before Acting — Separate Track

**Immediate action (within 2 days):** Enable encryption at rest and automated backup. This is
a security remediation that cannot wait for the decommission investigation.

```bash
# Enable encryption (requires instance recreation — schedule downtime)
cloud sql instances patch opsbridge-staging-db --database-flags=require_secure_transport=on

# Enable automated backup
cloud sql instances patch opsbridge-staging-db \
  --backup-start-time=02:00 \
  --enable-bin-log
```

**Investigation action (within 5 days):** Contact user_alpha and user_beta to confirm staging
DB requirements. If both confirm they can use ephemeral test databases, schedule decommission.

**If decommission is approved (within 2 weeks):**
- Export final state of staging DB
- Store schema and anonymized seed data in `infra/db/staging-seed/`
- Decommission instance
- Update CI pipeline to use ephemeral PostgreSQL containers
- **Saving: $55/mo**

**If decommission is not approved:**
- Keep instance but move to smaller class: `db-g1-small` (~$25/mo)
- **Saving: ~$30/mo**

**Risk of decommissioning:**
- Breaking developer and QA workflows if they depend on persistent test data
- Data loss if the export is incomplete
- CI failures if ephemeral DB setup is not implemented correctly

**Owner:** platform_lead (decision authority), sre_oncall (implementation)
**Timeline:** Security fix by 2026-06-03; decommission decision by 2026-06-10; implementation
by 2026-06-17 if approved.

---

## Waste Candidate 3: CDN Low Cache Hit Rate

### Evidence

```
Resource:           CDN (cdn.opsbridge.example.test)
Monthly cost:       $31/mo
Cache hit rate:     34% (observed over 30 days)
Industry baseline:  70-85% for static SPA assets
Egress breakdown:
  - Cache HIT:  34% of requests served from edge (cheap: $0.008/GB)
  - Cache MISS: 66% of requests forwarded to origin (expensive: $0.12/GB)
Static asset TTL:   300 seconds (5 minutes) — likely too short
API route TTL:      0 (no caching, correct)
Frontend build:     React SPA — assets are content-hash named, safe to cache long-term
```

**Analysis:** A 34% cache hit rate for a React SPA is abnormally low. React SPAs emit
content-hash-named assets (e.g., `main.a1b2c3d4.js`) that are immutable — a cache miss on
these assets means the CDN TTL is too short or cache keys are incorrectly configured.

The 5-minute TTL on static assets means the CDN is evicting valid cached assets every 5 minutes,
forcing origin fetches. For immutable content-hash assets, the correct TTL is 1 year (31,536,000
seconds).

**Impact of low cache hit rate:**
- Higher origin load (frontend nginx receiving unnecessary traffic)
- Higher egress cost (origin egress at $0.12/GB vs. edge at $0.008/GB — 15x cost difference)
- Slower page loads for users (cache miss adds 80-200ms latency from distant edge nodes)

**Recommended fix:**
```
# infra/cdn/cache-policy.yaml
paths:
  - pattern: "/static/**"
    cache_mode: CACHE_ALL_STATIC
    ttl: 31536000  # 1 year — content-hash assets are immutable
    signed_url_cache: false

  - pattern: "/api/**"
    cache_mode: BYPASS_CACHE  # API responses must not be cached at CDN
    ttl: 0

  - pattern: "/*.html"
    cache_mode: CACHE_ALL_STATIC
    ttl: 300  # HTML files are not content-hash named — keep short TTL
```

**Projected saving:**
```
Current hit rate: 34% → after fix estimate: 80%
Current egress cost breakdown (synthetic):
  Total monthly egress: ~250GB
  Cache hit (34%):  85GB × $0.008 = $0.68
  Cache miss (66%): 165GB × $0.12 = $19.80
  Total: $31/mo (including edge fees)

After fix (80% hit rate):
  Cache hit (80%): 200GB × $0.008 = $1.60
  Cache miss (20%): 50GB × $0.12  = $6.00
  Total: ~$21/mo
  
Monthly saving: ~$10/mo
Annual saving: ~$120/yr
Additional benefit: ~40-150ms page load improvement for users on distant edge nodes
```

### Decision: Act — Update Cache Policy

**Owner:** sre_oncall
**Timeline:** Implement within 3 business days (by 2026-06-04)
**Validation:** Monitor cache hit rate in CDN dashboard for 7 days post-change.
Target: cache hit rate > 75%.

**Risk of this change:**
- If any static assets are NOT content-hash named and are cached for 1 year, updates to those
  assets will not propagate to users until CDN cache is invalidated
- Mitigation: Verify all static assets under `/static/` are content-hash named before applying
  1-year TTL (check `dist/` directory of frontend build output)

---

## Combined Decision Summary

| Candidate            | Decision                          | Monthly Saving | Risk    | Owner        | ETA         |
|----------------------|-----------------------------------|----------------|---------|--------------|-------------|
| Staging cluster      | ACT — reduce to 1 node + autoscaler | ~$63/mo      | LOW     | sre_oncall   | 2026-06-06  |
| Staging DB           | INVESTIGATE — fix security now, decommission decision pending | $0-$55/mo | MEDIUM  | platform_lead | 2026-06-10 |
| CDN cache policy     | ACT — update TTL for static assets | ~$10/mo       | LOW     | sre_oncall   | 2026-06-04  |

**Total confirmed saving (minimum):** $73/mo (~$876/yr)
**Total if staging DB decommissioned:** $128/mo (~$1,536/yr)

---

## Cost Trend Root Cause

The 22% cost increase over 3 months is attributed to:
1. Staging cluster never right-sized after Q4 load testing (+$40/mo vs. appropriate sizing)
2. Monitoring/logging costs grew +35% due to log volume from SYN-INC-001 spike and retained debug
   logs (action: set 30-day log retention policy, estimated saving $18/mo)
3. No automatic review process triggered cost growth going undetected for 3 months

**Recommendation:** Implement monthly cost review as a standing agenda item in the SRE team sync.
Set a budget alert at $2,000/mo to trigger review before overage becomes significant.

---

## Validation Checklist

- [x] Top 3 waste candidates identified with evidence
- [x] Monthly cost figures provided for each candidate
- [x] Decision stated for each candidate (act vs. investigate)
- [x] Risk of each action documented
- [x] Owner and timeline assigned for each
- [x] Validation step for each action
- [x] Overall cost trend root cause identified
- [x] Process improvement recommended to prevent recurrence
