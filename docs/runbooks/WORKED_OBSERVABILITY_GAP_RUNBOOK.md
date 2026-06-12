# Worked Observability Gap Runbook — OpsBridge Platform
# Document: WORKED_OBSERVABILITY_GAP_RUNBOOK.md
# Prepared by: sre_oncall
# Last validated: 2026-06-01
# Status: COMPLETE — study example

---

## Purpose

This runbook provides a systematic process for auditing and remediating observability gaps across
all OpsBridge services. It covers alert coverage, log coverage, and metric coverage. It shows
the evidence to capture at each step and what to do when gaps are found.

An observability gap is any condition where a service failure or degradation would not be detected
within 5 minutes by automated monitoring.

---

## Runbook Metadata

| Field              | Value                                      |
|--------------------|--------------------------------------------|
| Owner              | sre_oncall                                 |
| Escalation         | platform_lead (if alert platform is down)  |
| Run frequency      | Weekly, and after every new service deployment |
| Estimated duration | 45-90 minutes for full audit               |
| Services in scope  | SYN-SVC-001 through SYN-SVC-008            |

---

## Part 1 — Audit Alert Coverage

### Goal
Every service must have at minimum:
1. An availability alert (service is up/down)
2. A latency alert (p99 latency exceeds threshold)
3. An error rate alert (5xx or equivalent error rate exceeds threshold)

### Step 1.1 — List All Services

```bash
kubectl get deployments -n ops-prod -o custom-columns='NAME:.metadata.name,REPLICAS:.spec.replicas'
```

**Expected output (synthetic):**
```
NAME                    REPLICAS
opsbridge-api           2
opsbridge-frontend      2
ticket-service          1
log-ingestion           2
alert-manager           1
auth-service            2
metrics-collector       1
notification-svc        1
```

### Step 1.2 — Check Each Service for Alert Rules

For each service, query the alert manager configuration:

```bash
curl -s https://metrics.opsbridge.example.test/api/v1/rules | jq '.data.groups[].rules[] | select(.type=="alerting") | {alert: .name, service: .labels.service}'
```

**Evidence to capture — Alert Coverage Matrix:**

| Service ID   | Service Name       | Availability Alert | Latency Alert | Error Rate Alert | GAP? |
|--------------|--------------------|--------------------|---------------|------------------|------|
| SYN-SVC-001  | opsbridge-api      | YES                | YES           | YES              | NO   |
| SYN-SVC-002  | opsbridge-frontend | YES                | NO            | YES              | YES — missing latency |
| SYN-SVC-003  | ticket-service     | YES                | YES           | NO               | YES — missing error rate |
| SYN-SVC-004  | log-ingestion      | YES                | NO            | NO               | YES — missing latency + error rate |
| SYN-SVC-005  | alert-manager      | YES                | YES           | YES              | NO   |
| SYN-SVC-006  | auth-service       | YES                | YES           | YES              | NO   |
| SYN-SVC-007  | metrics-collector  | YES                | NO            | NO               | YES — missing latency + error rate |
| SYN-SVC-008  | notification-svc   | NO                 | NO            | NO               | YES — ALL missing |

**Gaps found:** 5 of 8 services have at least one missing alert type.
**Critical gap:** SYN-SVC-008 notification-svc has zero alert coverage — completely dark.

### Step 1.3 — Verify Alert Routing

For each alert rule found, confirm it routes to a receiver:

```bash
curl -s https://metrics.opsbridge.example.test/api/v1/alertmanager/config | jq '.data.original' | grep -A5 'route:'
```

**Check:** Every alert must route to at least one of: PagerDuty, Slack #ops-incidents, or email.
**Finding:** notification-svc alerts (none exist) would have no route. Alert-manager routes
default receiver to Slack only — PagerDuty is only configured for SEV-1 labels.

---

## Part 2 — Audit Log Coverage

### Goal
Every service must emit structured logs with at minimum these fields:
- `timestamp` (RFC3339 format)
- `service` (service name string)
- `level` (one of: DEBUG, INFO, WARN, ERROR)
- `message` (human-readable string)
- `trace_id` (correlation ID for distributed tracing)

### Step 2.1 — Check Log Format Per Service

For each service, sample recent logs and verify structure:

```bash
kubectl logs -l app=opsbridge-api -n ops-prod --tail=5 | head -1 | jq .
```

**Expected structured log output:**
```json
{
  "timestamp": "2026-06-01T14:23:07Z",
  "service": "opsbridge-api",
  "level": "INFO",
  "message": "Request processed",
  "trace_id": "abc123def456",
  "method": "GET",
  "path": "/api/health",
  "status_code": 200,
  "duration_ms": 12
}
```

**Evidence to capture — Log Coverage Matrix:**

| Service ID   | Service Name       | timestamp | service | level | message | trace_id | GAP?                    |
|--------------|--------------------|-----------|---------|-------|---------|----------|-------------------------|
| SYN-SVC-001  | opsbridge-api      | YES       | YES     | YES   | YES     | YES      | NO                      |
| SYN-SVC-002  | opsbridge-frontend | YES       | YES     | YES   | YES     | NO       | YES — missing trace_id  |
| SYN-SVC-003  | ticket-service     | YES       | YES     | YES   | YES     | YES      | NO                      |
| SYN-SVC-004  | log-ingestion      | YES       | YES     | YES   | YES     | YES      | NO                      |
| SYN-SVC-005  | alert-manager      | YES       | YES     | NO    | YES     | YES      | YES — level is numeric  |
| SYN-SVC-006  | auth-service       | YES       | YES     | YES   | YES     | YES      | NO                      |
| SYN-SVC-007  | metrics-collector  | NO        | YES     | YES   | YES     | NO       | YES — missing timestamp + trace_id |
| SYN-SVC-008  | notification-svc   | YES       | NO      | YES   | YES     | NO       | YES — missing service + trace_id |

**Critical gap:** SYN-SVC-007 metrics-collector logs have no timestamp — logs are unsequenceable
during incident investigation. This was discovered during SYN-INC-001 when log correlation failed.

### Step 2.2 — Verify Logs Flow to Central Store

```bash
curl -s "https://logs.opsbridge.example.test/api/search?service=opsbridge-api&range=15m" | jq '.total'
```

Repeat for each service. A result of 0 when the service is running means logs are not reaching
the central store.

**Finding:** SYN-SVC-008 notification-svc returns 0 results — logs are emitted to stdout but
the log collector sidecar is not configured in its pod spec.

---

## Part 3 — Audit Metric Coverage

### Goal
Every service must emit at minimum:
- `request_count` (counter: total requests served)
- `request_duration` (histogram: request latency in seconds)
- `error_count` (counter: total error responses)

### Step 3.1 — Check Metric Emission Per Service

Query Prometheus for each required metric per service:

```bash
# Check request_count exists for a service
curl -s "https://metrics.opsbridge.example.test/api/v1/query?query=http_requests_total{service=\"opsbridge-api\"}" | jq '.data.result | length'
```

A result of 0 means the metric is not being emitted by that service.

**Evidence to capture — Metric Coverage Matrix:**

| Service ID   | Service Name       | request_count | request_duration | error_count | GAP?                          |
|--------------|--------------------|---------------|------------------|-------------|-------------------------------|
| SYN-SVC-001  | opsbridge-api      | YES           | YES              | YES         | NO                            |
| SYN-SVC-002  | opsbridge-frontend | YES           | NO               | YES         | YES — missing duration        |
| SYN-SVC-003  | ticket-service     | YES           | YES              | YES         | NO                            |
| SYN-SVC-004  | log-ingestion      | YES           | YES              | NO          | YES — missing error_count     |
| SYN-SVC-005  | alert-manager      | YES           | YES              | YES         | NO                            |
| SYN-SVC-006  | auth-service       | YES           | YES              | YES         | NO                            |
| SYN-SVC-007  | metrics-collector  | NO            | NO               | NO          | YES — ALL missing (ironic)    |
| SYN-SVC-008  | notification-svc   | NO            | NO               | NO          | YES — ALL missing             |

**Notable finding:** SYN-SVC-007 metrics-collector does not emit its own metrics — the service
responsible for collecting metrics from other services has no self-instrumentation. This means
metrics-collector failures are invisible until another service's metrics go stale.

---

## Part 4 — Creating New Alert Rules

### Step 4.1 — Write Alert Rule for API Error Rate

When a gap is found, create a new alert rule. Below is an example for SYN-SVC-001 error rate
(already covered, but shown as a template for gaps):

**File:** `infra/monitoring/alerts/opsbridge-api-error-rate.yaml`

```yaml
groups:
  - name: opsbridge-api
    interval: 30s
    rules:
      - alert: OpsBridgeAPIHighErrorRate
        expr: |
          sum(rate(http_requests_total{service="opsbridge-api",status=~"5.."}[5m]))
          /
          sum(rate(http_requests_total{service="opsbridge-api"}[5m]))
          > 0.01
        for: 5m
        labels:
          severity: warning
          service: opsbridge-api
          service_id: SYN-SVC-001
          team: sre
        annotations:
          summary: "opsbridge-api error rate above 1%"
          description: >
            opsbridge-api is returning errors at {{ $value | humanizePercentage }} over the last 5 minutes.
            This exceeds the 1% threshold. Check logs at logs.opsbridge.example.test.
          runbook_url: "https://opsbridge.example.test/runbooks/ROLLBACK_RUNBOOK"
          dashboard_url: "https://metrics.opsbridge.example.test/d/api-overview"
```

**Alert rule structure explanation:**
- `expr`: the PromQL expression that evaluates to true when the alert should fire
- `for: 5m`: the condition must be true for 5 continuous minutes before firing (avoids flapping)
- `labels.severity`: used for routing — "warning" goes to Slack, "critical" goes to PagerDuty
- `annotations.runbook_url`: links the on-call engineer directly to the remediation steps
- `annotations.dashboard_url`: links to the relevant dashboard for immediate context

### Step 4.2 — Apply and Verify New Alert Rule

```bash
# Apply the alert rule
kubectl apply -f infra/monitoring/alerts/opsbridge-api-error-rate.yaml -n monitoring

# Verify it loaded
curl -s https://metrics.opsbridge.example.test/api/v1/rules | jq '.data.groups[].rules[] | select(.name=="OpsBridgeAPIHighErrorRate")'

# Test fire the alert (synthetic — use only in staging)
curl -X POST https://metrics.opsbridge.example.test/api/v1/alerts \
  -H 'Content-Type: application/json' \
  -d '[{"labels":{"alertname":"OpsBridgeAPIHighErrorRate","severity":"warning","service":"opsbridge-api"},"annotations":{"summary":"Test alert"}}]'
```

**Validation:** Confirm alert appears in alert manager UI and routes to #ops-incidents channel.

---

## Part 5 — Documenting Gaps

### Gap Register

After completing the audit, populate the gap register:

| Gap ID  | Service ID   | Gap Type      | Description                              | Priority | Owner        | Target Date  |
|---------|--------------|---------------|------------------------------------------|----------|--------------|--------------|
| GAP-001 | SYN-SVC-008  | All           | notification-svc has zero observability  | P1       | user_beta    | 2026-06-15   |
| GAP-002 | SYN-SVC-007  | All metrics   | metrics-collector emits no self-metrics  | P1       | sre_oncall   | 2026-06-15   |
| GAP-003 | SYN-SVC-007  | Logs          | metrics-collector logs have no timestamp | P1       | sre_oncall   | 2026-06-10   |
| GAP-004 | SYN-SVC-002  | Alert/Metric  | frontend missing latency alert + metric  | P2       | platform_lead | 2026-06-20  |
| GAP-005 | SYN-SVC-003  | Alert         | ticket-service missing error rate alert  | P2       | sre_oncall   | 2026-06-20   |
| GAP-006 | SYN-SVC-004  | Alert         | log-ingestion missing latency + error rate alert | P2 | sre_oncall | 2026-06-20 |

---

## Escalation — Alert Platform Is Down

If the alert platform (Prometheus/Alertmanager) is itself unavailable:

1. **Confirm the platform is down:** Try accessing `https://metrics.opsbridge.example.test` from
   multiple network locations. Check the monitoring namespace pod status:
   ```bash
   kubectl get pods -n monitoring
   ```

2. **Activate manual monitoring protocol:**
   - Every 15 minutes: manually check health endpoints for all Tier-1 services
     - `curl -s https://api.opsbridge.example.test/api/health`
     - `curl -s https://opsbridge.example.test/health`
     - `curl -s https://auth.opsbridge.example.test/health`
   - Log results in #ops-incidents with timestamps

3. **Escalate to platform_lead immediately** — alert platform outage is a SEV-2 incident
   (all monitoring is degraded)

4. **Open incident ticket:** Create new ticket with title "Alert platform down — manual monitoring
   active" — this creates an audit record and ensures the gap is tracked

5. **Do not assume stability during alert platform outage** — increased human monitoring is
   required until platform is restored

---

## Validation Checklist

- [ ] All 8 services checked for alert coverage (availability, latency, error rate)
- [ ] All 8 services checked for log structure (5 required fields)
- [ ] All 8 services checked for metric emission (3 required metrics)
- [ ] Gap register populated with all found gaps
- [ ] New alert rules created for P1 gaps
- [ ] Alert routing verified for new rules
- [ ] Log collection verified (logs reach central store)
- [ ] Gap register reviewed by platform_lead
