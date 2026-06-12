# Module 12 Lab: Assembling the Final Evidence Packet

## Goal

Compile all 18 required evidence artifacts into a complete, organized, and reviewable final evidence packet in `labs/evidence/`. Complete the `FINAL_EVIDENCE_PACKET_TEMPLATE.md` tracking table and write the executive summary.

---

## Prerequisites

- Modules 01 through 11 completed
- All module labs completed with evidence saved
- `labs/templates/` directory accessible
- Python 3.8+ installed for validation tools

---

## Synthetic Data Notice

All evidence in this lab is based on synthetic OpsBridge platform data. Services are identified as SYN-SVC-001 through SYN-SVC-008. The incident is SYN-INC-001. The platform domain is opsbridge.example.test. Users referenced are user_alpha, user_beta, sre_oncall, platform_lead, and security_reviewer. No real infrastructure, credentials, or production systems are involved.

---

## Step-by-Step Lab

### Step 1: Create the `labs/evidence/` Subdirectory Structure

Create the following directory layout. Each subdirectory groups artifacts by domain.

```
labs/evidence/
├── 01-service-inventory/
├── 02-dependency-map/
├── 03-architecture-review/
├── 04-cloud-review/
├── 05-kubernetes-review/
├── 06-automation-review/
├── 07-observability-review/
├── 08-sli-slo-spec/
├── 09-error-budget-review/
├── 10-incident-timeline/
├── 11-status-updates/
├── 12-postmortem/
├── 13-security-review/
├── 14-risk-register/
├── 15-cost-review/
├── 16-remediation-roadmap/
├── 17-executive-summary/
└── 18-interview-defense-notes/
```

You can create these manually or run:

```bash
for dir in 01-service-inventory 02-dependency-map 03-architecture-review \
  04-cloud-review 05-kubernetes-review 06-automation-review \
  07-observability-review 08-sli-slo-spec 09-error-budget-review \
  10-incident-timeline 11-status-updates 12-postmortem \
  13-security-review 14-risk-register 15-cost-review \
  16-remediation-roadmap 17-executive-summary 18-interview-defense-notes; do
  mkdir -p labs/evidence/$dir
done
```

---

### Step 2: Copy and Complete Each Artifact

For each of the 18 artifacts, do the following:

1. Open the corresponding template from `labs/templates/`.
2. Fill in all fields using your work from the relevant module.
3. Ensure the artifact has: a date, a named owner, any assumptions stated explicitly, and real content (not just template headers).
4. Save the completed file to the appropriate subdirectory in `labs/evidence/`.

Use the artifact-to-template mapping below:

| Artifact | Template | Module Source |
|---|---|---|
| 01 Service Inventory | `SERVICE_INVENTORY_TEMPLATE.md` | Module 01 |
| 02 Dependency Map | `DEPENDENCY_MAP_TEMPLATE.md` | Module 02 |
| 03 Architecture Review | `ARCHITECTURE_REVIEW_TEMPLATE.md` | Module 03 |
| 04 Cloud Review | `CLOUD_REVIEW_TEMPLATE.md` | Module 04 |
| 05 Kubernetes Review | `KUBERNETES_REVIEW_TEMPLATE.md` | Module 05 |
| 06 Automation Review | `AUTOMATION_REVIEW_TEMPLATE.md` | Module 06 |
| 07 Observability Review | `OBSERVABILITY_REVIEW_TEMPLATE.md` | Module 07 |
| 08 SLI/SLO Spec | `SLI_SLO_SPEC_TEMPLATE.md` | Module 08 |
| 09 Error Budget Review | `ERROR_BUDGET_REVIEW_TEMPLATE.md` | Module 09 |
| 10 Incident Timeline | `INCIDENT_TIMELINE_TEMPLATE.md` | Module 10 |
| 11 Status Updates | `STATUS_UPDATE_TEMPLATE.md` | Module 10 |
| 12 Postmortem | `POSTMORTEM_TEMPLATE.md` | Module 10 |
| 13 Security Review | `SECURITY_REVIEW_TEMPLATE.md` | Module 11 |
| 14 Risk Register | `RISK_REGISTER_TEMPLATE.md` | Module 11 |
| 15 Cost Review | `COST_REVIEW_TEMPLATE.md` | Module 04 |
| 16 Remediation Roadmap | `REMEDIATION_ROADMAP_TEMPLATE.md` | All modules |
| 17 Executive Summary | `EXECUTIVE_SUMMARY_TEMPLATE.md` | This module |
| 18 Interview Defense Notes | `INTERVIEW_DEFENSE_TEMPLATE.md` | Module 13 |

Do not leave any artifact as an unfilled template. If you genuinely cannot complete an artifact because of a gap in your module work, go back to the relevant module lab and complete it first.

---

### Step 3: Complete the FINAL_EVIDENCE_PACKET_TEMPLATE.md

Open `labs/templates/FINAL_EVIDENCE_PACKET_TEMPLATE.md` and fill in:

- The cover page (platform name, period, your name as prepared_by, date, reviewer).
- The evidence table: for each of the 18 artifacts, record the file path, status (complete / incomplete / not-started), quality rating (strong / adequate / weak / missing), and any notes.
- The overall packet assessment.

Be honest in your quality ratings. An artifact you marked "complete" but that only has template headers should be rated "weak" or "missing." The self-assessment in this table is evidence of your professional judgment, not a grade.

Save the completed template to `labs/evidence/FINAL_EVIDENCE_PACKET_TEMPLATE.md`.

---

### Step 4: Write the Executive Summary

Open `labs/templates/EXECUTIVE_SUMMARY_TEMPLATE.md`. This is the last artifact you write, because it must reflect your actual findings, not your intentions.

Fill in:

- Platform health table: rate each area (availability, reliability, security, cost, incidents) as green, yellow, or red with a one-line justification based on your evidence.
- Key metrics: pull exact numbers from your other artifacts (SLO compliance count, incident count, open risk count, monthly cost).
- Summary statement: three sentences maximum, leading with the most important finding.
- Actions taken: what was done during this period.
- Recommended next actions: what should happen next, with named owners and target dates.

Save to `labs/evidence/17-executive-summary/executive_summary.md`.

---

### Step 5: Run the Validator and Fix Any Failures

Run both validators against your completed evidence packet:

```bash
python tools/validate_capstone.py
python tools/capstoneops.py evidence-packet
```

The validator checks:

- All 18 artifact directories exist in `labs/evidence/`
- No artifact file is empty
- `FINAL_EVIDENCE_PACKET_TEMPLATE.md` is present and has no blank required fields
- Executive summary is present in `labs/evidence/17-executive-summary/`

Fix any reported failures before marking this module complete. Common failures are listed in `troubleshooting.md`.

---

## Evidence to Save

| File | Location |
|---|---|
| Completed `FINAL_EVIDENCE_PACKET_TEMPLATE.md` | `labs/evidence/` |
| All 18 artifact files | `labs/evidence/01-*/` through `labs/evidence/18-*/` |
| Executive summary | `labs/evidence/17-executive-summary/executive_summary.md` |

---

## Validation

```bash
python tools/validate_capstone.py
python tools/capstoneops.py evidence-packet
```

Both commands should exit with no errors before you consider this module complete.

---

## Cleanup

No cleanup is needed for this module. The `labs/evidence/` directory is your final deliverable and should be preserved.

If you used any scratch files or working notes during assembly, you may delete them, but do not delete any artifact file.

---

## Production Translation

In production SRE organizations, this process is called a **reliability quarterly review** or a **security compliance audit**, depending on the context.

A reliability quarterly review produces exactly the kind of packet you are assembling: a service inventory, incident summary, SLO compliance report, error budget status, cost review, and forward-looking action plan. The evidence is presented to engineering leadership and used to prioritize the next quarter's reliability investments.

A security compliance audit requires the same structure but emphasizes the security review, risk register, and remediation roadmap. Auditors verify that controls exist, that risks are documented and owned, and that action items have target dates.

The assembly and communication skills you practice here transfer directly to both contexts.
