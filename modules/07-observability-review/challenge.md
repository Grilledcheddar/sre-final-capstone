# Module 07 Challenges: Observability Review

Work through each challenge in order. Each builds on the previous. Save your answers alongside your `observability-review.md` evidence artifact.

---

## Beginner Challenge

**Prompt:**

Look at the following three hypothetical alerts and rank them from best to worst quality. Write one sentence explaining each ranking.

Alert A:
- Name: `HighCPU_SYN-SVC-002`
- Condition: CPU utilization > 80% for 5 minutes
- Severity: medium
- Owner: sre_oncall
- Runbook: (none)

Alert B:
- Name: `SYN-SVC-002_ErrorRateHigh`
- Condition: HTTP 5xx error rate > 5% over 2 minutes
- Severity: critical
- Owner: sre_oncall
- Runbook: https://runbooks.opsbridge.example.test/api-error-rate

Alert C:
- Name: `SYN-SVC-007_AnyError`
- Condition: error count > 0
- Severity: critical
- Owner: (none)
- Runbook: (none)

**What to submit:** A ranked list (best to worst) with one sentence of reasoning per alert. No more than 150 words total.

---

## Intermediate Challenge

**Prompt:**

You are reviewing the OpsBridge alert configuration and find that SYN-SVC-006 (Scheduler) has zero alerts configured. The Scheduler runs batch jobs every 15 minutes that feed data into SYN-SVC-003 (Request Processor).

Write three alert specifications for the Scheduler. For each alert, define:
- Alert name
- What condition triggers it (in plain English, not code syntax)
- Severity (critical / high / medium / low)
- Owner
- One-sentence rationale for why this alert is needed

**What to submit:** Three alert specifications in the format above. Each rationale must reference the downstream impact on SYN-SVC-003 or another named service.

---

## Advanced Challenge

**Prompt:**

During the observability review, you find the following situation:

- SYN-SVC-002 (API Gateway) has 12 alerts configured.
- In the past 30 days, these alerts fired a combined total of 847 times.
- Of those 847 firings, the on-call engineer took action on 23.
- The remaining 824 firings auto-resolved within 3 minutes with no human action.

Write a short analysis (250–400 words) that answers the following questions:

1. What is the noise ratio for SYN-SVC-002 alerts? (Calculate: noisy firings / total firings as a percentage.)
2. What operational risk does this noise ratio create?
3. What categories of remediation would you recommend? (Name at least three distinct approaches.)
4. How would you prioritize which of the 12 alerts to address first?
5. What metric would you use to measure success after remediation?

**What to submit:** A structured written analysis with answers to all five questions. Include your noise ratio calculation.

---

## Stretch Challenge

**Prompt:**

The OpsBridge platform is planning to add SYN-SVC-009 (a new real-time event streaming service) in the next quarter. Before it launches, the platform team wants an observability checklist that any new service must pass before it is declared production-ready.

Write an **Observability Readiness Checklist** for new services joining the OpsBridge platform. The checklist must:

1. Cover all three signal types (logs, metrics, traces).
2. Include alert requirements with minimum quality criteria.
3. Include dashboard requirements.
4. Include runbook requirements.
5. Include an ownership requirement.
6. Be written in checklist format with checkboxes so it can be used in a code review or launch review.
7. Contain at least 20 individual checklist items.

Write a two-sentence introduction explaining who should use this checklist and when.

**What to submit:** The complete Observability Readiness Checklist as described. This document can be saved as `observability-readiness-checklist.md` in your evidence directory as a bonus artifact.

## ShopFleet Hybrid Observability Review

Add a ShopFleet observability appendix to your capstone evidence. The appendix should show how a checkout incident would be investigated across Prometheus/Grafana, Cloud Monitoring, Cloud Logging, and traces.

Include:

- A service map for `frontend`, `checkout-api`, `inventory-api`, `orders-api`, `payment-adapter`, and `worker`
- Required metrics: request rate, error rate, latency percentiles, saturation, restarts, queue lag, GKE node/pod health, and log error rate
- A dashboard-to-log correlation path using shared labels or trace/request IDs
- A stakeholder-ready explanation of why these signals protect the checkout journey
