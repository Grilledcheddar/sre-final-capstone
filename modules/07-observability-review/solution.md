# Module 07 Solutions: Observability Review

This document provides complete reference answers for all challenges and the core lab. Use it to evaluate your own work after completing the lab independently. Do not read this before attempting the lab.

---

## Lab Solution: Observability Review Document

### Reference Coverage Matrix

The following represents a reasonable expected state for the synthetic OpsBridge data. Your exact findings may differ based on what gaps were seeded in the sample data — the key requirement is that your review is internally consistent with what the data shows.

| Service     | Service Name        | Logs     | Metrics  | Traces   | Alerts   |
|-------------|---------------------|----------|----------|----------|----------|
| SYN-SVC-001 | Auth Service        | Present  | Partial  | Absent   | Present  |
| SYN-SVC-002 | API Gateway         | Present  | Present  | Partial  | Present  |
| SYN-SVC-003 | Request Processor   | Present  | Present  | Partial  | Present  |
| SYN-SVC-004 | Data Store Proxy    | Partial  | Partial  | Absent   | Partial  |
| SYN-SVC-005 | Notification Svc    | Present  | Absent   | Absent   | Absent   |
| SYN-SVC-006 | Scheduler           | Absent   | Absent   | Absent   | Absent   |
| SYN-SVC-007 | Admin Console       | Partial  | Partial  | Absent   | Partial  |
| SYN-SVC-008 | Metrics Exporter    | Present  | Present  | Absent   | Present  |

**Key gaps to identify:**
- SYN-SVC-006 (Scheduler): completely dark — no logs, metrics, traces, or alerts.
- SYN-SVC-005 (Notification Service): logs present but no metrics and no alerts. Failures would not be detected automatically.
- Traces are absent or partial for all services — no end-to-end distributed tracing.
- SYN-SVC-001 (Auth Service): metrics are partial (infrastructure only, no request-level auth metrics like failed login rate).

### Reference Alert Quality Analysis

A strong solution identifies:
- At least two alerts with no owner assigned.
- At least one alert that fires on a cause (CPU/memory) rather than a symptom (error rate/latency).
- At least one alert with no runbook URL.
- At least one alert with an overly broad condition (e.g., any error, not a sustained rate).

### Reference Gap Analysis

**Gap A — Missing Signal Coverage (priority order):**

1. SYN-SVC-006 (Scheduler): No observability at all. A scheduling failure would not be detected until downstream data processing (SYN-SVC-003) reports missing or stale data — potentially minutes to hours later. This is the highest-priority gap because the Scheduler is a dependency for request processing.

2. SYN-SVC-005 (Notification Service): No metrics, no alerts. Notification delivery failures would be invisible to on-call. Users would report failed notifications before the platform detected the issue.

3. Distributed tracing: absent or partial across all services. Root-cause analysis for latency issues requires traces. Without them, diagnosing which service in a call chain caused a slowdown is guesswork.

4. SYN-SVC-001 (Auth Service): metrics are infrastructure-only. There is no alert on auth failure rate, token rejection rate, or session exhaustion — critical signals for a security-sensitive service.

**Gap B — Alert Quality Gaps (examples):**

- Any alert with `owner: ""` or `owner: null`: remediation is to assign `sre_oncall` as interim owner and schedule an ownership review.
- Any alert on `cpu_utilization` or `memory_usage` without a companion symptom-based alert: add error rate and latency alerts; consider demoting CPU/memory alerts to informational.
- Any alert with `runbook_url: ""`: create a runbook stub with basic triage steps and link it.

**Gap C — Dashboard Gaps:**

1. No dashboard panel for SYN-SVC-006 Scheduler job success/failure rate. When a batch job fails, there is nowhere to look.
2. No p99 latency panel for SYN-SVC-002 (API Gateway). Latency problems are invisible unless you know the average, which masks tail latency issues.
3. No cross-service error budget burn rate panel. Individual service error rates exist but there is no aggregated view of overall platform health.
4. No auth failure rate panel for SYN-SVC-001. A brute force attack or auth service degradation would not show up on any existing dashboard.

### Reference Improvement Recommendations (priority order)

1. **Add full observability for SYN-SVC-006 (Scheduler)** — logs, metrics, and at minimum two alerts (job failure, job delay). Owner: `sre_oncall`. Estimated effort: medium. Risk if not done: scheduling failures are invisible.

2. **Add metrics and alerts for SYN-SVC-005 (Notification Service)** — at minimum: delivery failure rate alert, delivery latency alert. Owner: `sre_oncall`. Estimated effort: low. Risk if not done: user-reported outages before internal detection.

3. **Implement distributed tracing** for all services starting with the API→Processor→DataStore call path. Owner: `platform_lead`. Estimated effort: high. Risk if not done: latency incidents require manual log correlation.

4. **Assign owners to all ownerless alerts** — conduct a 30-minute triage session with `platform_lead` to assign each unclaimed alert. Estimated effort: very low. Risk if not done: alert fires with no responder.

5. **Add request-level metrics for SYN-SVC-001 (Auth Service)** — auth failure rate, token issuance rate, session count. Owner: `sre_oncall`. Estimated effort: medium.

---

## Beginner Challenge Solution

**Ranking: B > A > C**

Alert B is best: it alerts on a symptom (HTTP 5xx error rate), has a clear threshold, appropriate severity (critical), a named owner, and a runbook. This is the complete package.

Alert A is middle: it alerts on a cause (CPU) rather than a symptom, which is less reliable. It is missing a runbook, which means the on-call engineer has no documented response. However, it has an owner and a reasonable threshold.

Alert C is worst: it alerts on any error at all (zero threshold), guarantees false positives from noise, has critical severity (which cries wolf), has no owner (so nobody is paged), and has no runbook. This alert is worse than having no alert because it would train engineers to ignore critical-severity pages.

---

## Intermediate Challenge Solution

**Three Alert Specifications for SYN-SVC-006 (Scheduler):**

Alert 1:
- Name: `SYN-SVC-006_JobFailure`
- Condition: Any scheduled job exits with a non-zero status code
- Severity: high
- Owner: sre_oncall
- Rationale: A failed scheduler job means SYN-SVC-003 (Request Processor) will not receive its expected batch input, causing stale or missing data in request processing.

Alert 2:
- Name: `SYN-SVC-006_JobDelay`
- Condition: A scheduled job has not started within 5 minutes of its scheduled time
- Severity: medium
- Owner: sre_oncall
- Rationale: A delayed scheduler job will cause SYN-SVC-003 to process data on a delayed cadence, which may violate downstream data freshness requirements.

Alert 3:
- Name: `SYN-SVC-006_NoHeartbeat`
- Condition: The scheduler process has produced no log output for more than 20 minutes
- Severity: critical
- Owner: sre_oncall
- Rationale: Absence of any scheduler heartbeat indicates the process has crashed silently; all downstream services depending on scheduled data (SYN-SVC-003, SYN-SVC-005) will degrade without this being detected by any other alert.

---

## Advanced Challenge Solution

**Noise ratio calculation:**
- Noisy firings: 847 total − 23 actioned = 824 noisy firings
- Noise ratio: 824 / 847 = 97.3%

**Analysis:**

A 97.3% noise ratio means that for every 100 alert firings from SYN-SVC-002, fewer than 3 represent real problems requiring human action. This is a severe alert fatigue situation.

**Operational risk:** On-call engineers who receive this volume of low-signal alerts will develop habituation — they will delay responding, dismiss alerts without investigating, or mute entire alert channels. When a genuine critical event occurs, the response will be slower because engineers have been trained that SYN-SVC-002 alerts are meaningless. This is how critical alerts get missed during real incidents.

**Remediation categories:**
1. Threshold tuning: Raise thresholds that fire on transient spikes. Add a minimum duration requirement (e.g., condition must be true for 3 minutes before firing) to eliminate self-resolving alerts.
2. Condition refinement: Replace cause-based alerts (CPU, memory) with symptom-based alerts (error rate, latency). A CPU spike that does not affect user-facing error rates should not page.
3. Alert consolidation: Identify duplicate coverage — multiple alerts detecting the same underlying failure mode. Consolidate to one alert per failure mode.
4. Silencing rules for known benign conditions: If certain conditions (health check 500s during restart, for example) are known to be harmless, add silencing rules to suppress them explicitly rather than raising the overall threshold.
5. Alert deprecation: Alerts that have fired hundreds of times with zero actionable responses should be evaluated for removal. An alert nobody acts on provides no value.

**Prioritization approach:** Address the alerts with the highest firing frequency first, since these contribute disproportionately to noise volume and engineer fatigue. For each high-volume alert, determine whether it has ever represented a real problem — if not, it is a candidate for removal or major reconfiguration.

**Success metric:** Noise ratio below 20% — meaning at least 80% of alert firings result in an on-call action. Track this monthly for 90 days after remediation.

---

## Stretch Challenge Solution: Observability Readiness Checklist

This checklist should be used by any service owner and the on-call SRE prior to a service reaching production status.

### Logging Requirements
- [ ] Service emits logs in structured JSON format with consistent field names.
- [ ] All log entries include: `timestamp`, `service`, `level`, `message`, `request_id`.
- [ ] ERROR-level log entries include sufficient context for an on-call engineer to understand the failure without additional context.
- [ ] Logs do not contain secrets, credentials, personally identifiable information, or session tokens.
- [ ] Log volume at expected peak load is estimated and confirmed to be within retention budget.

### Metrics Requirements
- [ ] Service exports request rate (requests per second by status code).
- [ ] Service exports request latency (p50, p95, p99).
- [ ] Service exports error rate (errors per second, errors as percentage of requests).
- [ ] Service exports at least one saturation metric (queue depth, connection pool utilization, or equivalent).
- [ ] All metrics include a `service` label matching the canonical service identifier.

### Tracing Requirements
- [ ] Service propagates trace context headers on all inbound and outbound requests.
- [ ] Service creates spans for all outbound calls to downstream services.
- [ ] Trace sampling rate is configured and documented.

### Alert Requirements
- [ ] At least one alert exists for high error rate (symptom-based).
- [ ] At least one alert exists for high latency (symptom-based).
- [ ] At least one alert exists for service unavailability (no healthy pods or instances).
- [ ] Every alert has a named owner (individual or team).
- [ ] Every alert has a severity level assigned (critical, high, medium, or low).
- [ ] Every critical or high severity alert has a runbook URL.

### Dashboard Requirements
- [ ] A service dashboard exists showing error rate, request rate, and p99 latency.
- [ ] The dashboard is linked from the service's documentation page.

### Ownership Requirements
- [ ] The service has a named on-call owner in the team's rotation.
- [ ] Escalation path from on-call to a subject matter expert is documented.

**Common wrong approaches:**

- Completing only the logging checklist and considering the service ready.
- Treating a dashboard with uptime and total request counts as meeting the dashboard requirement — latency and error rate are required.
- Assigning a team email as the owner rather than an on-call rotation.
