# SRE Final Capstone

## Purpose

This repository is the final course in the SRE Academy curriculum. It does not introduce new tools or concepts in isolation. Instead, it requires learners to apply every skill acquired across all prior courses to a single, cohesive operational scenario: the OpsBridge Lab.

The capstone is structured as a realistic junior SRE engagement. You have been assigned to an operations platform called OpsBridge. Your job is to read its architecture, understand how it works, assess its health, investigate its incidents, evaluate its reliability posture, audit its security stance, review its infrastructure automation, and produce a final evidence packet that demonstrates operational readiness across all dimensions of the SRE role.

This is not a quiz. It is a professional simulation. The work you produce here is the same category of work you will be expected to produce in a junior SRE role on day sixty of employment. The skills are real. The judgment is real. The evidence format is real.

---

## Who This Is For

This capstone is designed for learners who have completed the full SRE Academy curriculum and are preparing to enter or advance in a site reliability engineering, platform engineering, DevOps, or cloud operations role. It assumes:

- Comfort reading and writing shell commands in a Linux environment
- Familiarity with networking concepts including DNS, HTTP, TCP, and load balancers
- Practical experience with Git workflows and pull request hygiene
- Working knowledge of SQL and relational data modeling
- Ability to write Python scripts for operational automation
- Experience deploying Node.js services backed by PostgreSQL
- Understanding of container images, Dockerfiles, and container registries
- Kubernetes operations experience including deployments, services, configmaps, and namespaces
- Terraform experience including plan, apply, state, and module composition
- Ansible experience including playbooks, roles, inventories, and variable handling
- Observability engineering experience including metrics, logs, traces, and dashboards
- Cloud infrastructure knowledge including IAM, networking, storage, and managed services
- Reliability engineering experience including SLI definition, SLO design, and error budget math
- Incident response experience including triage, escalation, timelines, and postmortems
- Security fundamentals for SRE including vulnerability classification, IAM risk, secrets hygiene, and network exposure

If any of these areas feel uncertain, return to the corresponding prerequisite course before beginning the capstone.

---

## Academy Placement

This is course 16 of 16 in the SRE Academy. The 15 prerequisite repositories must be completed before beginning this capstone:

| Order | Repository |
|-------|------------|
| 01 | `linux-for-sre` |
| 02 | `networking-for-sre` |
| 03 | `git-github-for-sre` |
| 04 | `sql-data-workflows-for-ops` |
| 05 | `python-automation-sre` |
| 06 | `node-postgres-backend-foundations` |
| 07 | `containers-zero-to-production` |
| 08 | `kubernetes-for-sre` |
| 09 | `terraform-for-sre` |
| 10 | `ansible-for-sre` |
| 11 | `observability-engineering` |
| 12 | `cloud-infrastructure-foundations` |
| 13 | `reliability-engineering-slos` |
| 14 | `incident-response-sre` |
| 15 | `sre-security-basics` |
| 16 | **`sre-final-capstone`** ← you are here |

Each prerequisite builds foundational knowledge that the capstone expects you to apply without re-explanation. If a module in this capstone references Kubernetes namespaces, Terraform state drift, Ansible idempotency, or burn rate calculation, it assumes you already know what those terms mean from the relevant prerequisite.

---

## What You Will Build

You will produce the **OpsBridge Evidence Packet**: a complete set of operational artifacts demonstrating that you can operate, assess, and improve a real-world operations platform as a junior SRE.

The OpsBridge Lab is a fictional but realistic operations platform consisting of:

- A frontend web application serving operational dashboards
- A REST API handling authentication, data queries, and control actions
- A PostgreSQL-style database storing operational state, user records, and event history
- A log ingestion service collecting structured logs from all platform components
- A metrics collection path aggregating telemetry from services and infrastructure
- An alert manager evaluating rule conditions and routing notifications
- A ticketing service managing incidents, changes, and service requests
- A synthetic reporting pipeline generating scheduled summaries
- Cloud-style infrastructure spanning multiple synthetic zones and VPCs
- Container-based workloads orchestrated by Kubernetes
- Infrastructure provisioned with Terraform-style configuration
- Configuration managed with Ansible-style automation
- Observability dashboards covering availability, latency, error rate, and saturation
- SLO definitions for critical user journeys
- Incident response artifacts from a simulated major incident
- Security review artifacts covering IAM, secrets, vulnerabilities, and network exposure

All data in the OpsBridge Lab is synthetic and fictional. No real credentials, real cloud accounts, real employee names, or real customer data appear anywhere in this repository.

---

## What You Prove

By completing this capstone, you demonstrate that you can:

1. **Read architecture** — interpret a multi-service system description and identify its components, their roles, and their relationships
2. **Map dependencies** — trace how services depend on each other, identify upstream and downstream relationships, and understand what breaks when a dependency fails
3. **Understand cloud boundaries** — identify what is in the public tier, the internal tier, and the data tier, and explain what trust boundaries exist between them
4. **Inspect logs, metrics, alerts, tickets, and audit evidence** — read synthetic operational data and extract accurate, meaningful information from it
5. **Produce runbooks** — write clear, imperative, step-by-step operational procedures that another engineer could follow without interpretation
6. **Define SLIs and SLOs** — specify what is measured, how it is measured, what the target is, and over what window, with alerting logic
7. **Calculate error budgets** — apply error budget math correctly, interpret burn rate, and reason about whether budget consumption is acceptable
8. **Classify incidents** — assign severity and priority to incidents using a structured framework, and justify the classification with evidence
9. **Write status updates** — produce clear, factual, audience-appropriate status updates during and after an incident
10. **Create postmortems** — write blameless, systems-thinking postmortems that identify contributing factors, not individual fault
11. **Review security risks** — evaluate IAM configuration, secrets hygiene, vulnerability findings, and network exposure; classify and prioritize risks
12. **Prioritize remediation** — produce a risk register with prioritized action items and realistic timelines
13. **Produce an executive report** — synthesize operational findings into a clear, jargon-free summary for a non-technical audience
14. **Defend decisions with evidence** — explain the reasoning behind every artifact you produce, citing the specific evidence that led to each conclusion

---

## Capstone Scenario Summary

**OpsBridge** is a fictional internal operations platform used by a synthetic company to monitor infrastructure, respond to incidents, and manage operational workflows. It is not based on any real system, company, or product.

The platform serves three categories of users:

- **Operations engineers** who use the dashboard to view system health, investigate alerts, and manage incidents
- **On-call responders** who receive and act on alert notifications routed through the alert manager and ticketing system
- **Leadership stakeholders** who consume the reporting pipeline output to understand operational performance

The system has been running in production for approximately eighteen months. It has accumulated a history of incidents, configuration drift, observability gaps, and deferred remediation items. Your role as the junior SRE assigned to this engagement is to assess the current state, document what you find, and produce a clear picture of the platform's reliability posture, security stance, and operational readiness.

You are not expected to fix everything. You are expected to see clearly, document honestly, and communicate effectively.

---

## Repository Map

```
sre-final-capstone/
├── README.md                        # This file
├── CAPSTONE_BRIEF.md                # Full project brief and scenario
├── AGENT_GUIDE.md                   # Guide for AI agents assisting learners
├── STYLE_GUIDE.md                   # Writing standards for all artifacts
├── CHECKLIST.md                     # Module and evidence completion checklists
├── GLOSSARY.md                      # Definitions for all key SRE terms
├── TROUBLESHOOTING_INDEX.md         # Common problems and fixes
├── REFERENCE_ARCHITECTURE.md        # OpsBridge system architecture reference
├── PORTFOLIO_GUIDE.md               # How to present this capstone professionally
├── VALIDATION_GUIDE.md              # How to run validation and interpret results
│
├── data/                            # Synthetic operational data
│   ├── logs/                        # Structured log samples
│   ├── metrics/                     # Time-series metric samples
│   ├── alerts/                      # Alert history samples
│   ├── tickets/                     # Incident and change ticket samples
│   ├── audit/                       # Audit log samples
│   └── reports/                     # Synthetic report outputs
│
├── infra/                           # Synthetic infrastructure artifacts
│   ├── terraform/                   # Terraform-style configuration files
│   ├── ansible/                     # Ansible-style playbooks and roles
│   └── kubernetes/                  # Kubernetes manifest samples
│
├── modules/                         # Capstone modules 00-13
│   ├── 00-orientation/
│   ├── 01-architecture-review/
│   ├── 02-dependency-mapping/
│   ├── 03-cloud-review/
│   ├── 04-kubernetes-review/
│   ├── 05-automation-review/
│   ├── 06-observability-review/
│   ├── 07-slo-definition/
│   ├── 08-error-budget-review/
│   ├── 09-incident-triage/
│   ├── 10-incident-postmortem/
│   ├── 11-security-review/
│   ├── 12-remediation-roadmap/
│   └── 13-executive-report/
│
├── evidence/                        # Your completed artifacts go here
│   ├── service-inventory.md
│   ├── dependency-map.md
│   ├── architecture-review.md
│   ├── cloud-review.md
│   ├── kubernetes-review.md
│   ├── automation-review.md
│   ├── observability-review.md
│   ├── sli-slo-spec.md
│   ├── error-budget-review.md
│   ├── incident-timeline.md
│   ├── status-updates.md
│   ├── postmortem.md
│   ├── security-review.md
│   ├── risk-register.md
│   ├── cost-review.md
│   ├── remediation-roadmap.md
│   ├── executive-summary.md
│   └── interview-defense-notes.md
│
├── tools/                           # Helper scripts
│   ├── capstoneops.py               # Main helper tool
│   └── validate_capstone.py         # Evidence packet validator
│
└── tests/                           # Automated tests
    ├── test_tools.py
    ├── test_data_integrity.py
    └── test_evidence_schema.py
```

---

## Module Roadmap

| Module | Directory | Description |
|--------|-----------|-------------|
| 00 | `00-orientation` | Get oriented to OpsBridge, understand the synthetic data, and confirm environment setup |
| 01 | `01-architecture-review` | Read the system architecture, identify all components, and produce the service inventory |
| 02 | `02-dependency-mapping` | Trace service dependencies, identify failure domains, and produce the dependency map |
| 03 | `03-cloud-review` | Review synthetic cloud infrastructure for cost, quota usage, zone distribution, and change control |
| 04 | `04-kubernetes-review` | Inspect Kubernetes manifests and cluster layout for resource limits, namespace hygiene, and deployment risk |
| 05 | `05-automation-review` | Review Terraform and Ansible artifacts for drift, idempotency, secret handling, and change safety |
| 06 | `06-observability-review` | Audit log, metric, alert, and dashboard coverage; identify gaps and produce recommendations |
| 07 | `07-slo-definition` | Define SLIs and SLOs for all critical user journeys; specify alerting thresholds |
| 08 | `08-error-budget-review` | Calculate error budgets, assess burn rate, and determine whether feature work should continue |
| 09 | `09-incident-triage` | Triage the simulated major incident; classify severity, produce timeline, write status updates |
| 10 | `10-incident-postmortem` | Write a complete blameless postmortem for the simulated incident with action items |
| 11 | `11-security-review` | Review IAM, secrets management, vulnerability findings, and network exposure; produce risk register |
| 12 | `12-remediation-roadmap` | Prioritize all findings across all modules; produce a sequenced remediation roadmap |
| 13 | `13-executive-report` | Synthesize all findings into an executive summary suitable for leadership review |

---

## Helper Tool Commands

All helper commands are invoked through `python tools/capstoneops.py`. Each command operates on the synthetic OpsBridge data and produces structured output for analysis.

| Command | Description |
|---------|-------------|
| `python tools/capstoneops.py list-services` | List all OpsBridge services with ID, name, tier, and status |
| `python tools/capstoneops.py show-dependencies` | Print the service dependency graph in text format |
| `python tools/capstoneops.py query-logs --service <id> --window <hours>` | Query synthetic log entries for a service within a time window |
| `python tools/capstoneops.py query-metrics --service <id> --metric <name>` | Query synthetic metric time series for a service |
| `python tools/capstoneops.py list-alerts --severity <level>` | List alert events filtered by severity level |
| `python tools/capstoneops.py list-tickets --type <incident\|change\|request>` | List tickets from the synthetic ticketing system |
| `python tools/capstoneops.py show-incident --id <ticket-id>` | Display full detail for a specific incident ticket |
| `python tools/capstoneops.py query-audit --actor <id> --action <type>` | Query the synthetic audit log by actor or action type |
| `python tools/capstoneops.py show-slo --service <id>` | Show current SLO definition and compliance data for a service |
| `python tools/capstoneops.py calc-error-budget --service <id> --window <days>` | Calculate remaining error budget for a service over a window |
| `python tools/capstoneops.py show-infra-summary` | Display synthetic cloud infrastructure summary including zones, VPCs, and resources |
| `python tools/capstoneops.py show-security-findings` | Display synthetic security findings from the most recent scan |
| `python tools/capstoneops.py export-evidence --module <number>` | Export a formatted evidence template for the specified module |

---

## Validation Command

Run the full evidence packet validator to check that all required artifacts are present and structurally complete:

```
python tools/validate_capstone.py
```

The validator checks:

- All 18 evidence files exist in the `evidence/` directory
- Each file meets the minimum content length requirement for its type
- Required sections are present in each document
- No prohibited content appears (placeholder text, lorem ipsum, AI attribution markers)
- All referenced service IDs are valid synthetic identifiers
- Timestamps in incident timeline follow ISO 8601 format

A passing validation does not guarantee quality. It guarantees completeness. Quality is assessed by a human reviewer or an AI agent using the evaluation criteria in `CAPSTONE_BRIEF.md`.

---

## Testing Command

Run automated tests to verify that the helper tools and data files are functioning correctly:

```
python -m unittest discover -s tests
```

Expected output on a passing run:

```
...
----------------------------------------------------------------------
Ran 27 tests in 0.84s

OK
```

Test failures indicate a problem with the repository setup or a broken helper tool. They do not reflect on the quality of your evidence artifacts. If tests are failing, consult `TROUBLESHOOTING_INDEX.md` before proceeding.

---

## Final Portfolio Artifacts

The following 18 artifacts constitute the complete OpsBridge Evidence Packet. All must be present in the `evidence/` directory for the capstone to be considered complete.

| # | Artifact | Description |
|---|----------|-------------|
| 01 | `service-inventory.md` | Complete list of all OpsBridge services with owner, tier, dependencies, and health status |
| 02 | `dependency-map.md` | Text-based dependency graph showing all service relationships and failure domains |
| 03 | `architecture-review.md` | Assessment of system architecture including strengths, gaps, and design risks |
| 04 | `cloud-review.md` | Review of synthetic cloud infrastructure covering cost, quota, zone distribution, and change control |
| 05 | `kubernetes-review.md` | Review of Kubernetes manifests and cluster configuration for operational risk |
| 06 | `automation-review.md` | Review of Terraform and Ansible artifacts for hygiene, safety, and correctness |
| 07 | `observability-review.md` | Audit of log, metric, alert, and dashboard coverage with gap analysis |
| 08 | `sli-slo-spec.md` | Complete SLI and SLO specifications for all critical user journeys |
| 09 | `error-budget-review.md` | Error budget calculations, burn rate analysis, and feature-work recommendation |
| 10 | `incident-timeline.md` | Chronological timeline of the simulated major incident with ISO 8601 timestamps |
| 11 | `status-updates.md` | Three status updates written during the simulated incident (initial, update, resolution) |
| 12 | `postmortem.md` | Complete blameless postmortem with contributing factors and action items |
| 13 | `security-review.md` | Security assessment covering IAM, secrets, vulnerabilities, and network exposure |
| 14 | `risk-register.md` | Prioritized register of all risks found across all modules |
| 15 | `cost-review.md` | Review of synthetic cloud cost data with optimization opportunities identified |
| 16 | `remediation-roadmap.md` | Sequenced, prioritized remediation plan for all significant findings |
| 17 | `executive-summary.md` | Leadership-facing summary of platform health, reliability posture, and recommended actions |
| 18 | `interview-defense-notes.md` | Your personal notes on how you would explain each artifact in an interview setting |

---

## Definition of Done

The capstone is complete when all of the following criteria are met:

**Completeness**
- All 14 modules (00 through 13) have been worked through and their outputs produced
- All 18 evidence artifacts exist in the `evidence/` directory
- No artifact contains placeholder text, TODO markers, or incomplete sections

**Validation**
- `python tools/validate_capstone.py` exits with zero errors
- `python -m unittest discover -s tests` exits with all tests passing

**Quality**
- Each artifact contains specific references to OpsBridge data (service IDs, timestamps, metric values, ticket IDs)
- Findings are supported by evidence, not general statements
- Runbooks are written in imperative form with numbered steps
- The postmortem is blameless and focuses on system factors
- The SLO spec includes CUJ, SLI definition, target, window, and alerting logic
- The executive summary is readable by a non-technical audience
- The risk register has prioritized entries with owner assignments and timelines

**Integrity**
- No real credentials, tokens, API keys, or personal data appear in any file
- No real cloud account IDs, employee names, or customer records appear anywhere
- All synthetic identifiers follow the `SYN-SVC-NNN` or similar pattern from the reference architecture
- The `interview-defense-notes.md` reflects genuine reflection, not copied text from the modules

**Submission**
- The complete `evidence/` directory is committed to a personal fork of this repository
- The commit history shows incremental progress through the modules, not a single bulk commit
- A brief cover note in the commit message describes the engagement from the learner's perspective

---

## Getting Started

1. Read `CAPSTONE_BRIEF.md` in full before opening any module directory
2. Read `REFERENCE_ARCHITECTURE.md` to understand the OpsBridge system
3. Confirm your environment: `python --version` should return 3.9 or later
4. Run `python -m unittest discover -s tests` to verify the repository is functional
5. Run `python tools/capstoneops.py list-services` to see the OpsBridge service inventory
6. Open `modules/00-orientation/README.md` and begin Module 00

Work through the modules in order. Each module builds on prior modules. Skipping ahead will result in evidence artifacts that lack the context established in earlier modules.

---

## A Note on Difficulty

This capstone is intentionally challenging. You will encounter situations where the data is ambiguous, where there is no single correct answer, and where you must make a judgment call and document your reasoning. This is by design.

Real SRE work is full of ambiguity. The skill being tested is not whether you find the objectively correct answer — it is whether you reason carefully, document your assumptions, cite your evidence, and communicate clearly. A well-reasoned response to an ambiguous finding is more valuable than a confident assertion with no supporting evidence.

When you are uncertain, say so. Document what you observed, what you concluded from it, what you assumed, and what you would investigate further if you had more access. This is how senior engineers operate, and it is what the capstone is asking you to practice.

---

## License and Usage

All content in this repository is synthetic and created for educational purposes. No real systems, real companies, real incidents, or real individuals are represented or implied. Synthetic identifiers are used throughout.

This repository is intended for personal learning and portfolio development. Do not use synthetic artifacts from this repository as representations of real professional work without appropriate context.
