# Module 07 Quiz: Observability Review

Answer all questions. For multiple choice, select the single best answer unless instructed otherwise. For short answer and scenario questions, write complete sentences.

---

## Section A: Multiple Choice

**Question 1.**
Which of the following best describes the primary advantage of metrics over logs?

A. Metrics contain more detailed event information than logs.
B. Metrics are cheaper to store and faster to query at scale.
C. Metrics can identify the root cause of a failure automatically.
D. Metrics replace the need for distributed tracing.

---

**Question 2.**
An alert fires 200 times in a week. On-call engineers take action on 10 of those firings. The remaining 190 auto-resolve within 2 minutes. What is this situation called?

A. Alert saturation
B. Alert coverage gap
C. Alert fatigue (noise)
D. Alert escalation failure

---

**Question 3.**
Which alert is best aligned with the principle of symptom-based alerting?

A. `MemoryUsage_SYN-SVC-002` — fires when memory exceeds 85%
B. `PodRestart_SYN-SVC-002` — fires when a pod restarts more than 3 times per hour
C. `ErrorRate_SYN-SVC-002` — fires when HTTP 5xx rate exceeds 5% over 5 minutes
D. `CPUThrottle_SYN-SVC-002` — fires when CPU throttling exceeds 10%

---

**Question 4.**
A service appears in the log stream but with no metrics and no alerts. What is the most accurate description of this service's observability state?

A. Fully observable — logs are sufficient.
B. Partially observable — logs are present but alerting and dashboarding gaps exist.
C. Not observable — logs are not a signal type.
D. Overly observed — having logs without metrics indicates redundant instrumentation.

---

**Question 5.**
What does distributed tracing primarily help you answer?

A. How many errors occurred in a given time window.
B. Which specific log line caused a failure.
C. How a request traveled through multiple services and where latency was introduced.
D. Whether CPU utilization is correlated with error rates.

---

**Question 6.**
An alert has `owner: ""` (empty string). What is the most important immediate remediation?

A. Delete the alert to reduce noise.
B. Increase the alert threshold to prevent false positives.
C. Assign a named owner and an escalation path.
D. Convert the alert to a log-based signal instead.

---

**Question 7.**
Which four metrics are known as the "four golden signals" in SRE practice?

A. CPU, memory, disk, network
B. Availability, latency, throughput, cost
C. Latency, traffic, errors, saturation
D. P50, P95, P99, P999

---

**Question 8.**
SYN-SVC-006 (Scheduler) has no logs, no metrics, no traces, and no alerts. A batch job fails silently at 02:00 UTC. Which service is most likely to surface a symptom that leads to discovery of this failure?

A. SYN-SVC-001 (Auth Service)
B. SYN-SVC-003 (Request Processor), which consumes the Scheduler's output
C. SYN-SVC-008 (Metrics Exporter)
D. The failure will be detected immediately because the pod will crash.

---

**Question 9.**
What is the correct definition of "alert ownership" in an SRE context?

A. The team that built the service the alert monitors.
B. The on-call engineer currently on shift.
C. A named person or rotation that is responsible for responding to the alert, maintaining its threshold, and keeping its runbook current.
D. The engineering manager whose budget pays for the monitoring system.

---

**Question 10.**
A dashboard shows 20 panels of infrastructure metrics (CPU, memory, disk) for each service but no request-level metrics (error rate, latency, request volume). What is the most accurate assessment?

A. This is a well-built dashboard because infrastructure is the root cause of most problems.
B. This dashboard provides good coverage because it monitors all 20 panels.
C. This dashboard is insufficient for incident triage because it cannot show user impact.
D. This dashboard should be replaced with traces only.

---

## Section B: Short Answer

**Question 11.**
In your own words, explain the difference between a "noisy alert" and a "missing alert." Which is more dangerous during an incident and why?

**Question 12.**
The OpsBridge platform runs eight services. After your observability review, you find that SYN-SVC-005 (Notification Service) has no alerts. Write a one-sentence risk statement that explains why this gap matters, referencing at least one specific consequence.

**Question 13.**
Define "observability" in one or two sentences without using the words "log," "metric," or "trace."

**Question 14.**
Explain why alerting on CPU utilization alone is insufficient for an API service. What should be added?

---

## Section C: Scenario Questions

**Question 15.**
At 14:23 UTC, the on-call engineer's phone is silent. No alerts have fired. However, 40% of API requests are returning 503 errors. Based on your observability review, which gap most likely explains why no alert fired?

Write your answer by identifying a specific gap type (log gap, metric gap, alert gap, or threshold misconfiguration) and explaining how that gap allowed the incident to proceed without detection. Use SYN-SVC-002 in your answer.

---

**Question 16.**
You are reviewing the alert configuration and find this alert:

```
alert_name: SYN-SVC-002_AnyError
condition: error_count > 0
severity: critical
owner: ""
runbook_url: ""
```

List every quality problem with this alert and write a corrected version of all five fields.

---

**Question 17.**
A colleague argues that because OpsBridge has comprehensive log coverage for six of eight services, the observability posture is "mostly good" and no urgent action is needed. Construct a counter-argument that explains why partial log coverage plus zero metrics for two services is a significant risk. Reference specific consequences.

---

## Section D: Evidence Interpretation

**Question 18.**
You are looking at a metrics snapshot for SYN-SVC-004 (Data Store Proxy). The only metrics present are:
- `container_cpu_usage_seconds_total`
- `container_memory_working_set_bytes`
- `container_fs_reads_bytes_total`

These are all infrastructure metrics from the container runtime. No application-level metrics are present.

Answer both of the following:
a) What risk does this metric profile create during a database-related incident?
b) What three application-level metrics would you recommend adding for a data store proxy?

---

**Question 19.**
Your observability review document will be read by `platform_lead`, who is not deeply technical. Rewrite the following finding in plain language suitable for a non-technical stakeholder:

Original finding: "SYN-SVC-006 emits no stdout, has no Prometheus scrape target configured, and is absent from all alert rules, resulting in zero observability coverage across all three signal types."

Your rewrite should be no more than two sentences and should make the risk concrete.

---

## Section E: Decision Justification

**Question 20.**
You have time to implement exactly one observability improvement this sprint. You have identified three gaps:

Gap 1: SYN-SVC-006 (Scheduler) has zero observability.
Gap 2: 8 of 15 alerts have no runbook URL.
Gap 3: SYN-SVC-002 (API Gateway) p99 latency is not on any dashboard.

Which gap do you address first and why? Your answer should reference the risk level of each gap, the likely effort required, and the operational impact of the improvement. Write 100–200 words.

---

## Answer Key

**Q1: B** — Metrics are cheap to store (numerical time series) and fast to query. They do not contain the detail of logs and cannot root-cause failures on their own, but they excel at dashboards and alerting at scale.

**Q2: C** — When most alert firings auto-resolve without human action, the alerts are noisy. This creates alert fatigue, training engineers to ignore them. "Alert saturation" is not a standard term; alert coverage gap refers to missing alerts, not excess ones.

**Q3: C** — HTTP 5xx error rate directly measures user impact (symptom). The others measure infrastructure conditions (causes) that may or may not affect users.

**Q4: B** — Logs are one signal type. Without metrics, there is no alerting and no dashboard. Without alerts, failures are not automatically detected. Partial is the accurate descriptor.

**Q5: C** — Distributed tracing follows a request across services to show call paths and per-hop latency. It is the primary tool for diagnosing latency in distributed systems.

**Q6: C** — An ownerless alert pages nobody or pages a dead queue. The immediate remediation is to assign a named owner and escalation path so the alert becomes actionable. Deleting it would remove any coverage.

**Q7: C** — Latency, traffic, errors, and saturation are the four golden signals from the Google SRE Book. They focus on user-impacting symptoms.

**Q8: B** — The Request Processor consumes the Scheduler's output. When the Scheduler fails silently, the Processor will eventually show anomalies (stale data, missing jobs, processing errors). The Auth Service and Metrics Exporter have no dependency on the Scheduler.

**Q9: C** — Ownership means responsibility for response, maintenance, and runbook currency — not just building the service or being on shift. Ownership is durable, not transient.

**Q10: C** — Infrastructure metrics tell you about resource utilization, not user impact. During an incident, the first question is "are users affected?" Infrastructure dashboards cannot answer that. User-impact metrics (error rate, latency, availability) are required for triage.

**Q11:** A noisy alert fires frequently for conditions that do not require action, training engineers to dismiss or delay response. A missing alert means a failure mode has no automatic detection at all. During an incident, a missing alert is more dangerous because the failure goes completely undetected — but a noisy alert can be nearly as dangerous because engineers who receive too many false alarms will hesitate or dismiss alerts during a real event. Both require remediation.

**Q12:** Example: "Without any alerts on SYN-SVC-005, a notification delivery failure will go undetected until users begin reporting that they are not receiving notifications, meaning the platform's first signal of a problem comes from customer support rather than internal monitoring."

**Q13:** Observability is the degree to which engineers can understand the internal state of a running system using the outputs it produces. A highly observable system allows you to ask arbitrary questions about its behavior without requiring prior knowledge of which questions you would need to ask.

**Q14:** CPU utilization tells you that a process is consuming compute resources, but it does not tell you whether users are experiencing errors or latency. An API service can have moderate CPU and still be returning 100% 500 errors. Add symptom-based alerts: HTTP error rate (5xx percentage), p99 request latency, and request success rate.

**Q15:** The most likely gap is an alert gap — SYN-SVC-002 either has no alert on its 5xx error rate, or the alert threshold is set above 40% (which would be misconfiguration). A well-configured observability stack would have an alert on any sustained error rate above 1–5% for this API service. The absence of that alert, or a threshold set too high, is the specific gap that allowed the incident to proceed for 47 minutes undetected by automated systems.

**Q16:** Problems: condition fires on any single error (zero threshold for noise rejection), critical severity with no owner means nobody is paged, no runbook means no guidance for the on-call engineer. Corrected version:
```
alert_name: SYN-SVC-002_HighErrorRate
condition: http_5xx_rate > 5% sustained over 3 minutes
severity: critical
owner: sre_oncall
runbook_url: https://runbooks.opsbridge.example.test/api-error-rate
```

**Q17:** Logs alone do not enable alerting. You cannot automatically detect a problem from logs without a metric derived from those logs and an alert on that metric. For SYN-SVC-005 and SYN-SVC-006, failures would go undetected until a human happened to look at logs, or until a downstream service failed visibly. Specific consequence: the Scheduler (SYN-SVC-006) processes batch jobs every 15 minutes. A silent job failure at 02:00 UTC would not generate any alert, and the on-call engineer would not discover it until 09:00 UTC when a human noticed stale data — a 7-hour detection gap.

**Q18:**
a) If SYN-SVC-004 experiences database connection saturation, query latency spikes, or connection pool exhaustion, none of these conditions will be visible in metrics. The only detectable condition would be CPU or memory anomaly, which is an indirect and late signal. Diagnosis would require log analysis rather than dashboard inspection.
b) Recommended application-level metrics: (1) `db_query_duration_seconds` by query type and status — shows database latency trends; (2) `db_connection_pool_active` and `db_connection_pool_max` — shows saturation risk; (3) `db_errors_total` by error type — shows connection failures and query failures.

**Q19:** Plain language rewrite: "The Scheduler service is completely invisible to our monitoring systems — we have no logs, no dashboards, and no automated alerts for it. If it fails, we will have no way of knowing until something else breaks downstream."

**Q20:** Strong answer: Gap 1 (SYN-SVC-006 zero observability) should be addressed first. The Scheduler is a zero-visibility service that feeds SYN-SVC-003 — a failure here creates a cascading gap. Gap 3 (missing p99 dashboard panel) is a low-effort fix but only improves triage speed for SYN-SVC-002, which already has alert coverage. Gap 2 (missing runbooks) is important but runbooks help after an alert fires — they do not help detect the problem. Adding any observability to SYN-SVC-006 provides the highest risk reduction per unit of effort because the current state is complete blindness for a service with downstream dependencies. The estimated effort for basic log and metric instrumentation of the Scheduler is low to medium, making it a high-value sprint choice.
