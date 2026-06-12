# Worked Final Evidence Packet — OpsBridge SRE Capstone
# Document: WORKED_FINAL_EVIDENCE_PACKET.md
# Candidate: sre_oncall
# Reviewer: platform_lead
# Submission date: 2026-06-01
# Capstone status: COMPLETE — all 18 artifacts present
# Study example status: REFERENCE PACKET — shows what a strong complete submission looks like

---

## Cover Page

**Candidate:** sre_oncall
**Platform:** OpsBridge (synthetic — opsbridge.example.test)
**Submission date:** 2026-06-01
**Review period:** 2026-05-01 to 2026-06-01

**Summary statement:**
This evidence packet documents one full month of SRE operations for the OpsBridge platform,
including architecture review, incident response, SLO management, security review, cost
analysis, and runbook production. All evidence is drawn from the synthetic OpsBridge dataset.
The packet demonstrates end-to-end SRE practice: from identifying risks before incidents, to
responding to incidents with precision, to learning from incidents and improving the system.

**Overall platform status during review period:** YELLOW
**Incidents handled:** 1 SEV-2 (SYN-INC-001), 1 SEV-3 (SYN-INC-002)
**SLOs compliant:** 4/5 services
**Security risks identified:** 6 (2 HIGH remediated, 4 in queue)
**Cost savings identified:** $73-$128/mo

---

## Evidence Table — All 18 Required Artifacts

| # | Artifact Name                          | Path                                                              | Quality | Notes                                         |
|---|----------------------------------------|-------------------------------------------------------------------|---------|-----------------------------------------------|
| 1 | Architecture Review                    | `docs/architecture/WORKED_ARCHITECTURE_REVIEW.md`                | STRONG  | All 8 services, 3 journeys, 3 failure domains |
| 2 | Architecture Review Template           | `docs/architecture/ARCHITECTURE_REVIEW_TEMPLATE.md`              | STRONG  | Template used as basis for worked example     |
| 3 | Rollback Runbook                       | `docs/runbooks/WORKED_ROLLBACK_RUNBOOK.md`                       | STRONG  | 8 steps, exact commands, failure paths        |
| 4 | Observability Gap Runbook              | `docs/runbooks/WORKED_OBSERVABILITY_GAP_RUNBOOK.md`              | STRONG  | Alert + log + metric coverage audit           |
| 5 | SLO Decision ADR                       | `docs/decision-records/WORKED_SLO_DECISION.md`                   | STRONG  | 3 options, quantitative context, review date  |
| 6 | Security Risk Decision Record          | `docs/decision-records/WORKED_SECURITY_RISK_DECISION.md`         | STRONG  | 3 risks, prioritization reasoning explicit    |
| 7 | Cost Risk Decision Record              | `docs/decision-records/WORKED_COST_RISK_DECISION.md`             | STRONG  | 3 candidates, act vs. investigate decisions   |
| 8 | Major Incident Packet                  | `docs/incident-response/WORKED_MAJOR_INCIDENT_PACKET.md`         | STRONG  | Timeline to minute, 5 Whys, 5 action items   |
| 9 | Error Budget Review                    | `docs/reliability/WORKED_ERROR_BUDGET_REVIEW.md`                 | STRONG  | All 5 services, formulas shown, recommendations |
| 10 | Defensive Security Review             | `docs/security/WORKED_DEFENSIVE_SECURITY_REVIEW.md`              | STRONG  | IAM, secrets, CVEs, network, risk register    |
| 11 | Executive Summary                     | `docs/reports/WORKED_EXECUTIVE_SUMMARY.md`                       | STRONG  | One page, quantitative, actionable            |
| 12 | SLO Windows Data                      | `data/slo-windows.csv`                                           | STRONG  | Source data for error budget calculations     |
| 13 | Billing Export Data                   | `data/billing/billing-export-2026-05.csv`                        | STRONG  | Source data for cost analysis                 |
| 14 | Incident Chat Transcript              | `data/incidents/SYN-INC-001-chat-transcript.txt`                 | STRONG  | Timestamped chat log used in postmortem       |
| 15 | Security Scan Results                 | `data/security/scan-results-2026-05-31.json`                     | STRONG  | CVE findings that informed security review    |
| 16 | IAM Policy Export                     | `data/security/iam-policy-export-2026-05-31.json`                | STRONG  | IAM bindings reviewed in security review      |
| 17 | Service Registry                      | `infra/services/registry.yaml`                                   | STRONG  | Source of truth for service inventory         |
| 18 | Academy Update Note                   | `docs/ACADEMY_UPDATE_NOTE.md`                                    | STRONG  | Repository status and validation instructions |

**Artifact count:** 18 of 18 required artifacts present
**Quality rating:** 18 STRONG / 0 WEAK / 0 MISSING

---

## Quality Criteria

### What Makes an Artifact STRONG

A STRONG artifact:
- Contains real (synthetic) data, not placeholders or lorem ipsum
- Shows inputs → reasoning → decision (not just conclusions)
- Cites specific evidence (file paths, commands, timestamps, metric values)
- Is owned (has a named owner)
- Has a validation step or completion criterion
- Would be actionable by another engineer who had not been involved

### What Makes an Artifact WEAK

A WEAK artifact:
- Contains placeholder text ("TBD", "TODO", "add metrics here")
- Asserts conclusions without showing reasoning ("no issues found")
- Has imprecise timestamps ("around noon")
- Has no owner
- Cannot be verified because evidence is not cited
- Would not help an engineer who had not been involved

### What Makes an Artifact MISSING

An artifact is MISSING if:
- The file does not exist
- The file exists but contains only the template (no filled data)
- The file exists but is under 20 lines with no substantive content

---

## Per-Artifact Quality Notes

**Artifact 1 — Architecture Review (STRONG)**
Demonstrates: service inventory with all 8 services, network boundary mapping with gap analysis,
3 user journeys with specific services named, 3 failure domains with blast radius quantified,
risk register with 6 entries, decision with owner and deadline. Explicitly shows weak vs. strong.

**Artifact 3 — Rollback Runbook (STRONG)**
Demonstrates: pre-condition check, stakeholder notification, exact kubectl command with explanation,
expected output for each step, failure paths for each step, escalation path with names, validation
criteria at metric level (not just "check it's working").

**Artifact 5 — SLO Decision ADR (STRONG)**
Demonstrates: quantitative context (error budget minutes calculated), 3 options with pros/cons,
explicit rejection reasoning for options not chosen, risk table for chosen option, consequences
with timelines, approval table with review date. Shows the difference between "we decided X"
and "we decided X because Y, not Z because W, and we'll revisit on date D."

**Artifact 8 — Major Incident Packet (STRONG)**
Demonstrates: minute-level timeline, 3 status updates at defined intervals, 5 Whys that trace
to system conditions (not individual blame), action items that address system conditions with
owners and dates. Explicitly contrasts weak blame-focused root cause with strong systemic analysis.

**Artifact 9 — Error Budget Review (STRONG)**
Demonstrates: formula shown for each service, not just final number; burn rate calculated and
compared to alert threshold; per-service recommendations; overall health status with rationale;
executive one-liner that is specific and quantitative.

**Artifact 10 — Defensive Security Review (STRONG)**
Demonstrates: structured methodology for each section, specific findings with evidence, risk
register with 6 entries, overall risk rating with rationale, immediate vs. scheduled remediation
distinction.

---

## Final Validation Checklist

### Completeness
- [x] All 18 artifacts present (no missing files)
- [x] All artifacts contain synthetic data (no placeholders)
- [x] All artifacts have named owners
- [x] All artifacts have validation steps or completion criteria

### Coverage
- [x] Architecture review covers all 8 services
- [x] Error budget review covers all 5 SLO-tracked services
- [x] Security review covers all 6 risk categories (IAM, secrets, CVE, network, audit, container)
- [x] Incident packet covers full timeline from detection to resolution
- [x] Cost review covers top 3 waste candidates with act/investigate decisions

### Quality Indicators
- [x] All timelines precise to the minute (not "around" or "approximately")
- [x] All commands shown with expected output
- [x] All decisions show reasoning, not just conclusions
- [x] Blameless framing in postmortem
- [x] Weak vs. strong examples shown in key artifacts

### Validation Commands
```bash
# Validate capstone artifacts and data
python tools/validate_capstone.py

# Run unit tests
python -m unittest discover -s tests

# Expected: all checks pass with 0 failures
```

---

## What a WEAK Evidence Packet Looks Like

For contrast, a weak packet would show:

| # | Artifact                | Quality | Problem                                              |
|---|-------------------------|---------|------------------------------------------------------|
| 1 | Architecture Review     | WEAK    | Lists services without dependencies or failure domains |
| 2 | Rollback Runbook        | WEAK    | "Roll back the deployment and check it works"        |
| 3 | Incident Packet         | WEAK    | "Around 2pm the API went down. Developer forgot probe." |
| 4 | Error Budget Review     | WEAK    | "Log-ingestion used most of its budget"              |
| 5 | Security Review         | WEAK    | "Found some issues, will fix later"                  |
| 6 | Cost Decision           | MISSING | File not present                                     |

A weak packet fails to demonstrate SRE competency because:
- Evidence cannot be verified (no commands, no file paths, no metric values)
- Reasoning is not shown (cannot evaluate if the decision was correct)
- It is not actionable by another engineer
- It cannot survive a follow-up question: "How did you know? What would you do if X?"

A strong packet answers these follow-up questions before they are asked.

---

*Packet prepared by: sre_oncall*
*Reviewed by: platform_lead*
*Date: 2026-06-01*
