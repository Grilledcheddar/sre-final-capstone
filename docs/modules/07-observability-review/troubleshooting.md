# Module 07 Troubleshooting Guide: Observability Review

This guide covers realistic mistakes learners make during the observability review lab and how to diagnose and fix each one.

---

## Mistake 1: Marking a Service as "Present" in Metrics When Only Infrastructure Metrics Exist

**Symptom:**
The learner marks SYN-SVC-001 (Auth Service) as "Present" in the metrics column, but the review does not identify any application-level metric gaps for that service. Later, when asked to describe what metrics exist for the Auth Service, the learner can only name container CPU and memory metrics.

**Likely Cause:**
Confusion between container runtime metrics (emitted by the container orchestrator and present for every container) and application metrics (emitted by the application itself and reflecting business-level behavior like auth failure rate, token issuance rate, request latency). Container metrics are always present; application metrics must be intentionally instrumented.

**Inspection Step:**
Return to `metrics.csv` and filter for entries where `service = SYN-SVC-001`. Look at the `metric_name` column. If all metric names begin with `container_` or `kube_` or `node_`, these are infrastructure metrics only. Application metrics for an auth service would include names like `auth_requests_total`, `auth_failures_total`, `token_issued_total`, or `login_latency_seconds`.

**Fix:**
Change the rating from "Present" to "Partial." Add a note in the gap analysis: "SYN-SVC-001 has infrastructure metrics only. No application-level auth metrics are instrumented, meaning auth failure rate, session exhaustion, and token rejection rate are not measurable from metrics."

**Prevention Note:**
When reviewing metrics, always explicitly distinguish infrastructure metrics from application metrics. A column label of "Metrics: Present" should require at least one application-level metric (request rate, error rate, or latency) — not just container runtime metrics that the orchestrator provides automatically for all pods.

---

## Mistake 2: Concluding That an Alert Is "Good" Because It Has All Fields Populated

**Symptom:**
The learner reviews an alert like `SYN-SVC-002_AnyError` with `condition: error_count > 0`, `severity: critical`, `owner: sre_oncall`, `runbook_url: https://...`. The learner marks it as "no finding" because all five fields are present.

**Likely Cause:**
The learner is checking for field presence (mechanical validation) rather than evaluating the quality of the field values. A condition of `error_count > 0` will fire on any single error, including transient network hiccups, health check retries, and routine restart errors. This is a noisy alert masquerading as a well-configured one.

**Inspection Step:**
Read the `condition` field value, not just whether it is present. Ask: "Under what normal operational circumstances would this condition be true?" For `error_count > 0`, the answer is "any time any single request fails for any reason, including transient causes." That is too broad for a critical alert.

**Fix:**
Flag the alert in the quality analysis as a finding: "Condition is too broad — fires on any single error. Recommended remediation: change condition to a sustained error rate (e.g., 5xx error rate > 2% over 3 minutes) to reduce noise while preserving sensitivity to real problems."

**Prevention Note:**
Alert quality review requires reading conditions for semantic meaning, not just structural completeness. The most dangerous noisy alerts are those that appear well-formed but fire constantly on irrelevant conditions.

---

## Mistake 3: Skipping Services That Do Not Appear in the Data

**Symptom:**
The learner's coverage matrix has six rows (the services that appear in the data files) instead of eight rows. SYN-SVC-006 and another service are missing from the matrix entirely because they did not appear in any of the three data files.

**Likely Cause:**
The learner built the matrix by scanning the data files and writing down what they found, rather than starting from the authoritative service inventory (SYN-SVC-001 through SYN-SVC-008) and checking each service against the data. Absence in the data is itself a finding — the most important finding — not a reason to omit the row.

**Inspection Step:**
Count the rows in your coverage matrix. If the count is less than eight, you are missing services. Compare your row list against the canonical list: SYN-SVC-001, SYN-SVC-002, SYN-SVC-003, SYN-SVC-004, SYN-SVC-005, SYN-SVC-006, SYN-SVC-007, SYN-SVC-008.

**Fix:**
Add the missing services to the matrix. For any signal type where a service does not appear in the data, mark it "Absent" — not blank. An absent service is a critical finding. Add these services to Gap List A with a note that absence of all signal types indicates a completely unmonitored service.

**Prevention Note:**
Always start gap analysis from the authoritative source of truth (the service inventory), not from what you can find in the data. The gap is the difference between what should be present and what is present.

---

## Mistake 4: Writing a Dashboard Gap List That Describes Existing Dashboards Rather Than Missing Ones

**Symptom:**
The learner's dashboard gap section lists descriptions like "SYN-SVC-002 has a dashboard showing request rate and error rate" and "SYN-SVC-003 has a latency panel." The section is labeled "Dashboard Gaps" but contains no gaps — only descriptions of what exists.

**Likely Cause:**
The learner misunderstood the task. The gap analysis should identify what is missing, not inventory what exists. The learner may have read "dashboard gaps" as "tell me about dashboards."

**Inspection Step:**
Re-read your dashboard gap section. For each entry, ask: "Does this describe something that is missing, or something that exists?" If it describes something that exists, it belongs in a different section (coverage inventory, not gap list).

**Fix:**
Replace the existing content with findings about what is absent or inadequate. Work through the service list and identify: which services have no dashboard at all, which dashboards lack latency panels, which dashboards lack error rate panels, and which dashboards show only infrastructure metrics. Each of these is a gap.

**Prevention Note:**
Gap analysis always describes the delta between the current state and the desired state. Name what is absent, incomplete, or wrong — not what is correct.

---

## Mistake 5: Producing an Observability Review That Reads Like a Data Dump

**Symptom:**
The learner's `observability-review.md` consists of raw tables pasted from the lab steps, with no executive summary, no narrative connecting the findings, and no prioritized recommendations. When asked "what is the most important thing to fix?" the learner cannot answer from the document.

**Likely Cause:**
The learner completed each step of the lab mechanically but did not synthesize the findings into a coherent document. The lab steps produce data; the evidence document should communicate meaning derived from that data.

**Inspection Step:**
Read your document as if you are `platform_lead` opening it for the first time with no other context. Can you tell within 30 seconds: (1) what the overall health of the observability stack is, (2) what the most urgent gap is, and (3) what you should do first? If the answer to any of these is no, the document needs synthesis.

**Fix:**
Add or strengthen the Executive Summary section: two to three sentences stating overall health rating, the top-priority gap, and the recommended first action. Add a Prioritized Improvement Recommendations section that orders findings from highest to lowest risk impact. Add a Risk Summary paragraph connecting the gaps to specific incident scenarios (e.g., "a failure in SYN-SVC-006 would not be detected for an estimated 15 minutes based on current coverage").

**Prevention Note:**
Evidence artifacts are professional handoff documents, not homework answers. Every section should serve the reader who needs to act on the findings. Raw data tables without interpretation are inputs to the document, not the document itself.
