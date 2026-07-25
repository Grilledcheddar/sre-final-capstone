# Module 07: Observability Review

## Learning Objectives

By the end of this module you will be able to:

1. Distinguish logs, metrics, and traces and explain what each signal type is suited to detect.
2. Evaluate a real alerting configuration for noise, coverage gaps, and ownership gaps.
3. Read a dashboard and identify whether it provides actionable signal or visual noise.
4. Conduct a structured observability gap review against a service inventory.
5. Write a professional observability review document that a platform lead or security reviewer could act on.
6. Explain why alert ownership matters as much as alert firing.
7. Produce the observability review artifact required for the OpsBridge capstone evidence packet.

---

## Plain-English Explanation

Observability is the property of a system that lets you ask questions about its internal state using only the outputs it produces. If you can observe a system well, you can answer: "What is happening right now?", "What happened at 14:23 UTC?", and "Why is this customer experiencing slowness?"

Three kinds of signal feed observability:

**Logs** are timestamped, structured (or semi-structured) records of discrete events. A log entry says "at this exact moment, this thing happened." Logs are great for answering "what exactly went wrong" after the fact, for debugging, and for audit trails. They are expensive to store at high volume and slow to query across long windows.

**Metrics** are numerical measurements sampled at regular intervals. A metric says "at every 15-second interval, here is a number." Metrics are cheap to store, fast to query, and easy to alert on. They are great for dashboards and alerting but they do not tell you why a number changed.

**Traces** connect a single user request as it travels across multiple services. A trace says "this request touched service A, then B, then C, and here is how long each hop took." Traces are essential for debugging latency and for understanding distributed call paths. They are the most expensive to collect and store.

A mature observability stack has all three. A gap in any pillar means blind spots during incidents.

**Dashboards** are visual interfaces that surface metrics in near-real-time. A good dashboard shows exactly what an on-call engineer needs to triage a problem in under two minutes. A bad dashboard shows twenty charts with no context, requires fifteen clicks to get to the relevant chart, or displays metrics that are never acted on.

**Alerts** are automated notifications that fire when a measured signal crosses a threshold. Good alerts are:

- Actionable: the on-call engineer knows what to do when one fires.
- Specific: the alert identifies the affected service and symptom.
- Owned: someone is responsible for the alert and its runbook.
- Low noise: the alert fires on real problems, not on transient spikes or irrelevant fluctuations.
- Appropriately sensitive: important problems are detected quickly; minor fluctuations are not.

Bad alerts are noisy, vague, or owned by nobody. Noisy alerts train on-call engineers to ignore them, which is how critical alerts get missed during real incidents.

---

## Why This Matters for SRE Work

SRE work is fundamentally about maintaining reliability. You cannot maintain what you cannot see. Observability is the lens through which reliability is measured.

In practice, SREs spend enormous time on alert hygiene — tuning thresholds, writing runbooks, silencing flapping alerts, and finding services that have no alerts at all. Every hour spent ignoring a noisy alert is an hour of reduced attention for a real problem. Every uncovered service is a blind spot during an incident.

Conducting an observability review is one of the first things an SRE should do when joining a new team or taking ownership of a new platform. It answers: "Do we know what this system is doing at all times, and would we know immediately if it broke?"

---

## Capstone Context

OpsBridge is an eight-service platform (SYN-SVC-001 through SYN-SVC-008). As of the capstone starting state, the observability stack exists but has not been formally audited. Your job is to:

1. Review the log stream from `labs/sample-data/logs.jsonl` for coverage, structure, and missing services.
2. Review the metrics from `labs/sample-data/metrics.csv` for completeness and dashboarding gaps.
3. Review the alert configuration from `labs/sample-data/alerts.json` for noise, gaps, and ownership.
4. Produce an observability review document covering all eight services.

The synthetic users involved in observability ownership are: `sre_oncall` (primary on-call), `platform_lead` (escalation), and `security_reviewer` (audit log access).

---

## Mental Model

Think of observability as a three-legged stool. Each leg is a signal type: logs, metrics, traces. If any leg is short, the stool tilts. You need all three to be stable.

Now add a second dimension: coverage. Each leg must cover every service. A stool with three full legs but only covering five of eight services is still unstable when the uncovered services break.

A third dimension is freshness. Alerts that are configured but never tested, dashboards that nobody looks at, and log parsers that produce zero results are observability theater — they look like coverage but provide none.

The observable question for any signal is: **"If this service had a catastrophic failure right now, how quickly would we know, and from which signal?"**

Walk that question through every service. Where you cannot answer it confidently, you have found a gap.

---

## Beginner Example

Suppose you have a single web application. You add a log line every time a 500 error occurs. That log line is a log-based signal. Now you count 500 errors per minute and export that count as a metric. You alert when that metric exceeds five per minute. You have a simple, working observability loop: event → log → metric → alert.

The alert is actionable because when it fires, you know: "more than five 500 errors per minute, look at the logs for details." You know exactly what to do.

Now suppose the count of 500 errors is noisy because your health-check endpoint occasionally returns 500 during restart. You would see many false-positive alerts. The fix is to filter out health-check paths from the metric. That is alert tuning.

---

## Operational Example

At 14:23 UTC, SYN-SVC-002 (the API gateway) began returning 503 errors. This will become the incident in Module 09. From an observability standpoint, ask: what would a well-instrumented OpsBridge look like at that moment?

- **Logs**: structured log entries with `service: syn-svc-002`, `status: 503`, `path: /api/v1/*`, and a request ID field that joins to the upstream service's logs.
- **Metrics**: `http_requests_total{status="503", service="syn-svc-002"}` rising sharply; `http_request_duration_seconds` p99 spiking; `pod_ready_ratio{service="syn-svc-002"}` dropping below 1.0.
- **Traces**: distributed traces showing requests entering SYN-SVC-002 and failing before reaching SYN-SVC-003 (the downstream processor).
- **Alerts**: an alert `SYN-SVC-002_HighErrorRate` fires within two minutes, pages `sre_oncall`, and links to a runbook.

If any of these pieces are missing, the incident takes longer to detect, diagnose, or both.

---

## Common Mistakes

**Mistake 1: Treating alert count as a proxy for coverage.**
Having one hundred alerts does not mean you have good coverage. You need to verify that every critical service has alerts for its key failure modes.

**Mistake 2: Alerting on infrastructure without alerting on user impact.**
CPU utilization alerts are useful but insufficient. An alert should fire when users are affected, not just when a CPU is busy. Symptom-based alerting (error rates, latency, availability) is more reliable than cause-based alerting (CPU, memory).

**Mistake 3: Alerts with no owner.**
An alert that pages nobody — or that pages a generic team inbox that nobody monitors — is not an alert. It is noise. Every alert must have a named on-call owner.

**Mistake 4: Dashboards designed for demos, not triage.**
A dashboard full of vanity metrics (uptime, total requests) without error rates, latency percentiles, or pod health is useless during an incident.

**Mistake 5: Assuming absence of alerts means absence of problems.**
If a service has no alert and no incident history, it may simply be unmonitored. Verify that signals exist before concluding a service is healthy.

**Mistake 6: Over-alerting on transient conditions.**
An alert that fires for 10 seconds and auto-resolves with no human action is a noisy alert. It should either be silenced or re-evaluated for a different threshold or duration window.

**Mistake 7: Logs that are unstructured or inconsistently structured.**
If some services log JSON and others log plain text, log aggregation and querying become difficult. Consistency of log format across services is an observability property that is easy to miss during a review.

---

## Evidence You Must Produce

For the capstone evidence packet, this module requires:

**Evidence Artifact: `observability-review.md`**

This document must include:

1. A service-by-service observability coverage matrix (logs, metrics, traces, alerts — present/absent/partial for each of SYN-SVC-001 through SYN-SVC-008).
2. A list of identified alert gaps (services or failure modes with no alert coverage).
3. A list of noisy or low-quality alerts identified from `alerts.json`.
4. A list of ownership gaps (alerts with no named owner).
5. A dashboard quality assessment (at least three specific findings).
6. A prioritized list of observability improvements with rationale.
7. Your name/identifier and the date of review.

The document should be written as if you are handing it to `platform_lead` for action.

---

## Summary

Observability is the foundation of SRE work. Without it, incidents go undetected, diagnoses are guesswork, and post-incident reviews are reconstructions rather than analyses. A structured observability review evaluates three signal types (logs, metrics, traces), alert quality, dashboard quality, and ownership. The output is an actionable document that identifies gaps and prioritizes remediation. In the OpsBridge capstone, this review covers all eight synthetic services and feeds directly into incident response capability in Module 09.

Good observability practice is not about having the most signals — it is about having the right signals, with the right owners, firing the right alerts, pointing to runbooks that enable fast, confident action.

---

## Further Reading Concepts

The following conceptual areas are worth exploring outside this capstone:

- The four golden signals: latency, traffic, errors, saturation (from the Google SRE Book).
- RED method: Rate, Errors, Duration — particularly useful for services.
- USE method: Utilization, Saturation, Errors — particularly useful for infrastructure resources.
- Alerting on symptoms versus causes: prefer symptoms for reliability, add causes for efficiency.
- Cardinality and its impact on metric storage costs.
- Sampling strategies for distributed traces.
- Structured logging standards (JSON log format conventions).
- Alert fatigue and its relationship to on-call burnout.
- Toil reduction through automated alert routing and runbook automation.
- Observability as a product: treating observability tooling as a platform that has SLOs of its own.
