# Agent Notes: Module 08 — SLI/SLO and Error Budget Design

---

## How to Expand This Module

### Adding Multi-Window SLOs
The current module uses a single 30-day window. Production SRE practice often uses multiple window lengths (7-day, 30-day, quarterly) with different budget policies for each. A natural expansion is to add a 7-day window analysis alongside the 30-day window, showing how the same service can appear healthy over 30 days but critical over 7 days if a recent incident consumed most of the short-window budget.

### Adding SLO Compliance Reporting
Add a lab extension where learners compute SLO compliance across multiple historical windows (using additional rows in `slo-windows.csv`) and produce a trend analysis. This shows learners how to identify whether reliability is improving, stable, or degrading over time — a key input to the quarterly SLO review process.

### Adding Customer SLA Integration
Add a section connecting SLOs to a hypothetical customer SLA. The SLA could be set at 99.0% availability — below the internal SLO targets — and learners would need to explain how the internal SLO buffer prevents SLA breaches even when SLOs are periodically missed.

### Sample Data Requirements
The following files must be created in `labs/sample-data/` for the lab to function as written:

`slo-windows.csv` columns:
- `window_start`: ISO 8601 timestamp (e.g., 2026-05-01T00:00:00Z)
- `slo_name`: string (e.g., "api_request_success")
- `total_requests`: integer
- `good_requests`: integer
- `error_rate`: float (e.g., 0.007)
- `budget_consumed_minutes`: float (pre-calculated for learner verification)

Seed data should include:
- Three SLO rows for the current window
- Values that result in: one SLO healthy, one At Risk, one near-breach
- The api_request_success row should reflect ~19.76 minutes consumed (matching the intermediate challenge scenario)

`metrics.csv` columns for this module:
- `timestamp`: ISO 8601
- `service`: service identifier
- `metric_name`: e.g., `http_requests_total`, `http_errors_total`
- `value`: float
- `labels`: JSON string of label key-value pairs

---

## What Not to Change

- **The OpsBridge API SLO values**: 99.5% target, 216-minute budget, 30-day window. These are referenced throughout Module 08, in the Module 09 incident scenario, and in Module 12's evidence packet. Changing them requires updating all three modules plus the solution files.
- **SYN-INC-001 budget impact calculation**: The 47-minute duration, 40% error rate, and 18.8-minute budget consumption figure are referenced in this module's lesson, lab, solution, and quiz. They are also central to Module 09. These values must be internally consistent across both modules.
- **The error budget formula**: (1 - SLO target) × window in minutes. This formula is stated explicitly in both the lesson and the lab. Do not substitute alternative formulations without updating all references.
- **The two-tier alert design pattern**: Fast-burn and slow-burn alerts are a standard SRE pattern. The specific thresholds (14.4 and 3.0 for the API SLO) should not be changed without recalculating and re-verifying the rationale.

---

## Quality Checklist

- [ ] All error budget calculations are mathematically correct and verifiable with a calculator.
- [ ] The 99.5% SLO = 216-minute budget calculation appears in lesson, lab, and solution.
- [ ] SYN-INC-001 budget impact (18.8 minutes = 8.7% of budget) is consistent across all files.
- [ ] Burn rate formula (error_rate / (1 - SLO_target)) is defined and applied correctly in all examples.
- [ ] The quiz answer key includes worked calculations for all math problems.
- [ ] No real credentials, cloud account IDs, or non-synthetic hostnames appear in any file.
- [ ] The sample data file references (`slo-windows.csv`, `metrics.csv`) match the filenames in `labs/sample-data/`.
- [ ] The evidence artifact names (`sli-slo-spec.md`, `error-budget-review.md`) match references in Module 12.
- [ ] The lesson is at least 300 lines.
- [ ] The lab is at least 150 lines.
- [ ] The quiz has at least 10 numbered questions with an answer key.

---

## Future Enhancement Ideas

1. **Interactive burn rate calculator**: Add an HTML or spreadsheet template that takes SLO target and error rate as inputs and automatically computes burn rate, time to exhaustion, and alert thresholds. This gives learners a tool they can reuse in their actual work.

2. **Multi-service composite SLO**: Design a challenge where learners must define a composite SLO for the entire OpsBridge platform (combining multiple service SLOs into an end-to-end user journey SLO). This is advanced but reflects real production complexity.

3. **Budget allocation exercise**: Extend the error budget policy challenge to include budget allocation across planned events — e.g., "you have 216 minutes of budget this month; two planned maintenance windows will consume 30 minutes each; a major deployment is planned for day 10 that has historically consumed 15 minutes; plan the remaining budget for unplanned incidents." This teaches budget management as a planning exercise.

4. **SLO revision justification**: Add a scenario where a service has consistently exceeded its SLO (e.g., 99.8% when the SLO is 99.5%) and ask learners to write a formal proposal for raising the target. This covers the governance process of SLO evolution.

5. **Latency SLO**: The current module focuses on availability SLOs (success rate). Add a parallel worked example for a latency SLO (e.g., "99% of requests must complete within 500ms"). The math and alerting design are similar but the SLI definition requires a different approach (percentile measurement rather than success ratio).
