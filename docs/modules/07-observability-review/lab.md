# Lab 07: Observability Stack Audit

## Goal

Conduct a structured observability audit of the OpsBridge platform using synthetic log, metric, and alert data. Identify coverage gaps, noisy alerts, ownership gaps, and dashboard weaknesses. Produce a complete observability review document suitable for inclusion in the capstone evidence packet.

---

## Prerequisites

- Completed Module 06 (Configuration and Automation Review) or equivalent familiarity with the OpsBridge service inventory.
- Access to `labs/sample-data/logs.jsonl`, `labs/sample-data/metrics.csv`, and `labs/sample-data/alerts.json`.
- A text editor for producing the review document.
- The service inventory from Module 03 (SYN-SVC-001 through SYN-SVC-008).

---

## Synthetic Data Notice

All data files used in this lab are synthetic. No real infrastructure, credentials, or user data are represented. The log entries, metric values, and alert configurations are constructed to reflect realistic patterns and include intentional gaps for you to find. Do not treat any values in these files as production data.

The synthetic service identifiers are:
- SYN-SVC-001: Auth Service
- SYN-SVC-002: API Gateway
- SYN-SVC-003: Request Processor
- SYN-SVC-004: Data Store Proxy
- SYN-SVC-005: Notification Service
- SYN-SVC-006: Scheduler
- SYN-SVC-007: Admin Console
- SYN-SVC-008: Metrics Exporter

---

## Step-by-Step Lab

### Step 1: Orient to the Data Files

Open each of the three sample data files and spend five minutes reading their structure before beginning analysis.

For `logs.jsonl`, observe:
- What fields are present? (Look for: `timestamp`, `service`, `level`, `message`, `request_id`, `status_code`)
- Which services appear in the log stream?
- Are any of the eight services missing from the log stream entirely?
- Is the log format consistent across services?

For `metrics.csv`, observe:
- What columns are present? (Look for: `timestamp`, `service`, `metric_name`, `value`, `labels`)
- Which services have metric data?
- Are there standard SRE metrics present (error rate, latency, availability)?
- Are there any services with only infrastructure metrics but no request-level metrics?

For `alerts.json`, observe:
- What fields does each alert have? (Look for: `alert_name`, `service`, `condition`, `severity`, `owner`, `runbook_url`)
- How many alerts exist in total?
- Which services have alerts?
- Which alerts have no owner assigned?
- Which alerts have no runbook URL?

Write down your initial observations before moving to the structured steps.

---

### Step 2: Build the Coverage Matrix

Create a table with the following structure. Fill in each cell with one of: Present, Partial, or Absent.

| Service     | Service Name        | Logs     | Metrics  | Traces   | Alerts   |
|-------------|---------------------|----------|----------|----------|----------|
| SYN-SVC-001 | Auth Service        |          |          |          |          |
| SYN-SVC-002 | API Gateway         |          |          |          |          |
| SYN-SVC-003 | Request Processor   |          |          |          |          |
| SYN-SVC-004 | Data Store Proxy    |          |          |          |          |
| SYN-SVC-005 | Notification Svc    |          |          |          |          |
| SYN-SVC-006 | Scheduler           |          |          |          |          |
| SYN-SVC-007 | Admin Console       |          |          |          |          |
| SYN-SVC-008 | Metrics Exporter    |          |          |          |          |

**Guidance for filling in the matrix:**

- **Logs: Present** — the service appears in `logs.jsonl` with structured JSON entries.
- **Logs: Partial** — the service appears but with inconsistent format or missing fields.
- **Logs: Absent** — the service does not appear in the log stream at all.
- **Metrics: Present** — request-level metrics (errors, latency) exist for the service in `metrics.csv`.
- **Metrics: Partial** — only infrastructure metrics (CPU, memory) exist; no request-level metrics.
- **Metrics: Absent** — no metrics exist for this service.
- **Traces: Present** — trace data (trace_id, span data) appears in logs or metrics for this service.
- **Traces: Partial** — some trace correlation exists but spans are incomplete.
- **Traces: Absent** — no trace data for this service.
- **Alerts: Present** — at least one alert exists for this service in `alerts.json` with a named owner and severity.
- **Alerts: Partial** — alerts exist but are missing owner, runbook, or severity.
- **Alerts: Absent** — no alerts configured for this service.

---

### Step 3: Analyze Alert Quality

For each alert in `alerts.json`, evaluate it against the following quality criteria. Record your findings in a table.

| Alert Name | Service | Has Owner | Has Runbook | Severity Set | Actionable | Finding |
|------------|---------|-----------|-------------|--------------|------------|---------|

**Quality criteria to evaluate:**

1. **Has Owner**: Is there a non-empty `owner` field naming a person or team?
2. **Has Runbook**: Is there a `runbook_url` field pointing to documented response steps?
3. **Severity Set**: Is the `severity` field set to one of: critical, high, medium, low?
4. **Actionable**: Does the alert description make it clear what failure mode it detects and what the on-call engineer should do? (Use your judgment based on the alert name and condition.)
5. **Finding**: Summarize in one sentence what is wrong with this alert, or write "No finding" if it passes all criteria.

Identify:
- Alerts that fire on causes (CPU, memory) rather than symptoms (error rate, latency).
- Alerts that have overly broad conditions (e.g., any error at all, rather than a sustained error rate).
- Alerts with duplicate coverage for the same failure mode.
- Alerts that appear to be stale (referencing services or thresholds that no longer match the environment).

---

### Step 4: Identify Gaps

Using the coverage matrix and alert analysis, produce three gap lists:

**Gap List A: Missing Signal Coverage**
List every service that is Absent or Partial in any signal type. For each entry, state: which signal is missing, and what risk this creates. Example:
- SYN-SVC-006 (Scheduler): No logs, no alerts. Risk: A scheduling failure would go undetected until downstream services report missing data. The scheduler is a dependency for SYN-SVC-003 per the dependency map.

**Gap List B: Alert Quality Gaps**
List every alert that failed one or more quality criteria. For each entry, state: which criteria it fails, and what the remediation is. Example:
- Alert `HighCPU_SYN-SVC-004`: No owner assigned. Remediation: assign to `sre_oncall` and add runbook link to standard CPU runbook.

**Gap List C: Dashboard Gaps**
Based on what you can infer from the metrics data, identify at least three missing or inadequate dashboard panels. For each, state: what metric should be shown, which service it covers, and why it matters for triage. Note: you are not being asked to build dashboards, only to identify what is missing.

---

### Step 5: Write the Observability Review Document

Create a file at `labs/evidence/observability-review.md` (or in your local working directory if that path does not exist) with the following sections:

```
# Observability Review — OpsBridge Platform
**Reviewed by:** [your learner identifier]
**Date:** [today's date]
**Scope:** SYN-SVC-001 through SYN-SVC-008

## Executive Summary
[2–3 sentences: what you found, overall health rating (Good/Fair/Poor), top priority gap]

## Coverage Matrix
[paste your completed table from Step 2]

## Alert Quality Analysis
[paste your completed table from Step 3]

## Gap Analysis

### Missing Signal Coverage
[Gap List A from Step 4]

### Alert Quality Gaps
[Gap List B from Step 4]

### Dashboard Gaps
[Gap List C from Step 4]

## Prioritized Improvement Recommendations
[List improvements in priority order, with brief rationale for each]

## Risk Summary
[One paragraph: what is the operational risk posed by the identified gaps, and what incident types would go undetected or be detected late]
```

Your document should be complete enough that `platform_lead` could take it, assign each item to a team member, and track progress without needing to re-read the raw data.

---

### Step 6: Validate Your Review

Before finalizing your document, check it against this validation list:

- [ ] All eight services appear in the coverage matrix.
- [ ] The matrix uses only Present, Partial, or Absent — no blanks.
- [ ] At least one gap is identified in the signal coverage (Missing Signal Coverage section).
- [ ] At least one alert quality gap is identified.
- [ ] At least three dashboard improvement recommendations are made.
- [ ] Every improvement recommendation has a rationale.
- [ ] The document has a date and a reviewer identifier.
- [ ] The executive summary is three sentences or fewer and states the top priority.
- [ ] The risk summary connects gaps to specific incident scenarios.

---

## Evidence to Save

Save the following as your evidence artifact for this module:

**File:** `observability-review.md`
**Location:** `labs/evidence/` (or your local evidence directory)
**Required contents:** All sections from Step 5, fully completed.

This file is listed as required evidence artifact #7 in the Final Evidence Packet (Module 12).

---

## Validation

Your observability review is considered complete when:

1. The coverage matrix covers all eight services with no blank cells.
2. You have identified at least two services with signal gaps.
3. You have identified at least two alert quality issues.
4. Your improvement recommendations are in priority order with stated rationale.
5. The document reads as a professional handoff artifact, not a homework answer.

If you are unsure whether your review meets the quality bar, ask: "Could `platform_lead` read this and immediately understand what needs to be fixed and why?" If yes, it is ready.

---

## Cleanup

This lab produces only documentation artifacts. There is no infrastructure to tear down. Ensure your `observability-review.md` is saved to your evidence directory before moving to Module 08.

---

## Production Translation

In a real SRE engagement, you would perform this same audit using:

- A log aggregation system (such as a SIEM, log management platform, or query interface against your log storage).
- A metrics platform (querying your time-series database or monitoring system's API).
- Your team's alert configuration repository (most teams store alert rules as code alongside their infrastructure-as-code).
- Dashboard configuration files or a dashboard-as-code system.

The process is identical. The tools differ. The gap identification and documentation steps are the same whether you are working with synthetic files or a production monitoring system.

Key differences in production:
- You would have access to alert firing history, which lets you measure noise (how often an alert fires versus how often it represents a real problem).
- You would interview on-call engineers about which alerts they ignore and why.
- You would review on-call rotation coverage to identify time-of-day blind spots.
- You would check whether runbooks are up to date and reflect current system topology.
