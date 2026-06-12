# Validation Guide — OpsBridge Capstone

> **Synthetic Data Notice:** All commands in this guide operate on synthetic data under
> `labs/sample-data/`. No real cloud credentials, network access, or production systems
> are required or accessed.

---

## Overview

The capstone has three validation layers:

| Layer | Command | What It Checks |
|-------|---------|----------------|
| Helper tool | `python tools/capstoneops.py <command>` | Reads and summarizes synthetic data |
| Test suite | `python -m unittest discover -s tests` | Verifies all helper commands function correctly |
| Structural validator | `python tools/validate_capstone.py` | Checks files, sections, glossary, and prohibited content |

All three must pass before you submit your final evidence packet.

---

## 1. Running Helper Commands

The helper tool reads from `labs/sample-data/` and prints domain summaries. Use it throughout the capstone to explore the synthetic evidence.

### Command Reference

```
python tools/capstoneops.py summary
```
Prints counts of services, dependencies, alerts, incidents, vulnerabilities, and cloud resources.
Expected output: 8 services, 12 dependencies, 10 alerts, 5 incidents, 8 vulnerabilities.

```
python tools/capstoneops.py services
```
Lists all 8 OpsBridge services with owner, tier, criticality, SLO target, and health status.
Expected output: Table of 8 rows. SYN-SVC-004 (log-ingestion) should show status: degraded.

```
python tools/capstoneops.py dependencies
```
Lists all dependency edges and identifies shared failure domains.
Expected output: At least one shared failure domain (opsbridge-db depended on by multiple services).

```
python tools/capstoneops.py cloud
```
Lists all 12 cloud resources with backup status and risk notes.
Expected output: Multiple resources flagged as having no backup; SYN-CR-006 flagged for public read.

```
python tools/capstoneops.py kubernetes
```
Summarizes Kubernetes deployments, services, ingress, and probe/limits coverage.
Expected output: 3 deployments found; readiness and liveness probes present; at least one probe gap.

```
python tools/capstoneops.py automation
```
Summarizes Terraform plan and Ansible run findings.
Expected output: Terraform drift detected on SYN-CR-007; 1 unsafe destroy action; Ansible 1 failed task, 1 warning about an unsafe variable.

```
python tools/capstoneops.py observability
```
Summarizes log, metric, and alert coverage, and identifies observability gaps.
Expected output: 23 log entries, 39 metric data points, 10 alerts; at least one noisy alert flagged.

```
python tools/capstoneops.py slos
```
Summarizes SLO window state, error budgets, and burn rates for all 5 services.
Expected output: log-ingestion at 28.2% budget remaining (status: alert); opsbridge-api at 59.7% (status: watch).

```
python tools/capstoneops.py incidents
```
Summarizes all 5 incidents with severity, timeline completeness, and postmortem status.
Expected output: 5 incidents, 3 postmortems complete, 2 incomplete.

```
python tools/capstoneops.py security
```
Summarizes audit log anomalies, vulnerabilities, and network exposures.
Expected output: 4 anomalous audit events; 8 vulnerabilities (1 critical, 2 high); unintended exposures including public storage bucket and open SSH port.

```
python tools/capstoneops.py costs
```
Summarizes monthly costs, top drivers, and waste candidates.
Expected output: Total $943/mo; staging cluster and staging DB flagged as waste candidates.

```
python tools/capstoneops.py evidence-packet
```
Prints the 18-artifact checklist for the final evidence packet.
Expected output: Numbered list of all 18 required artifacts.

```
python tools/capstoneops.py readiness-score
```
Calculates a data-readiness score based on presence and parseability of sample data.
Expected output: Score of 85-100% if all sample data files are present and valid.

---

## 2. Running Tests

The test suite verifies that all helper commands function correctly.

```
python -m unittest discover -s tests
```

Run from the repository root. Expected output:

```
Ran 31 tests in X.Xs
OK
```

If any tests fail:

| Failure Type | Likely Cause | Fix |
|---|---|---|
| `ModuleNotFoundError` | Running from wrong directory | Run from repo root |
| `FileNotFoundError` | Sample data missing | Check `labs/sample-data/` is populated |
| `AssertionError: summary should print service count` | services.csv empty or unparseable | Open `labs/sample-data/services.csv` and verify format |
| `AssertionError: dependencies command should identify shared failure domains` | dependencies.csv has fewer than 2 rows for any target service | Verify at least 2 services depend on the same target |
| `AssertionError: evidence-packet should list at least 18 items` | capstoneops.py REQUIRED_EVIDENCE list changed | Do not modify this list |

---

## 3. Running the Structural Validator

```
python tools/validate_capstone.py
```

The validator checks:

1. All 10 top-level documentation files exist
2. README contains required sections and commands
3. All 14 module directories exist
4. Each module has all 7 required files (lesson, lab, challenge, solution, quiz, troubleshooting, agent-notes)
5. Each quiz has at least 10 questions
6. Each lab has all 5 required sections (Synthetic Data Notice, Evidence to Save, Validation, Cleanup, Production Translation)
7. All 19 sample data files exist
8. All 9 scenario files exist
9. All 18 template files exist
10. All 12 worked example files exist
11. Tools and tests exist
12. CHECKLIST.md mentions key artifact types
13. GLOSSARY.md defines all 33 required terms
14. No prohibited content (AI attribution, unfilled placeholders, lorem ipsum)

### Interpreting Validator Output

**Green (OK):** Check passed. File exists and content requirement met.

**Red (FAIL):** Check failed. The failure message identifies the specific file or content missing. Fix the failure before submitting.

**Yellow (WARN):** Non-blocking. Usually a pattern that resembles a real secret (e.g., a UUID). Verify the match is synthetic and safe.

### Common Validator Failures and Fixes

| Failure | Fix |
|---------|-----|
| `Missing file: modules/NN-name/quiz.md` | The quiz file is missing. Create it in the correct module directory. |
| `modules/NN-name/quiz.md: only 7 questions found (need >= 10)` | Add more questions to the quiz until there are at least 10 numbered items. |
| `modules/NN-name/lab.md: missing 'Synthetic Data Notice'` | Add a `## Synthetic Data Notice` section to the lab file. |
| `GLOSSARY.md defines 'burn rate'` — FAIL | The term is missing or spelled differently. Add it to GLOSSARY.md. |
| `Found 'Unfilled TODO/TBD'` | Find the TODO line and replace it with real content. |
| `Missing file: docs/ACADEMY_UPDATE_NOTE.md` | Create this file — see the worked example in `docs/`. |
| `Found 'Bracket placeholder'` | Find and remove any text matching `[SOMETHING]` format used as unfilled placeholder. |

---

## 4. Cleaning Evidence Before Committing

Before running `git add` and committing:

### Check for Private Data

Run a manual scan of your `labs/evidence/` folder:

- No real names (only synthetic users: user_alpha, user_beta, sre_oncall, platform_lead, security_reviewer)
- No real cloud provider IDs, subscription IDs, account IDs, or tenant IDs
- No real IP addresses (use 10.10.x.x synthetic range only)
- No API tokens, access keys, or credentials of any kind
- No real customer data or employee data

### Recommended .gitignore Additions

```gitignore
# Never commit real credentials
*.env
.env.local
credentials.json
*.pem
*.key
*.p12

# Personal notes that may contain real data
scratch/
personal-notes/
```

### Manual Pre-Commit Checklist

1. Run `python tools/validate_capstone.py` — all checks pass
2. Run `python -m unittest discover -s tests` — all tests pass
3. Open `labs/evidence/` — verify all files contain only synthetic identifiers
4. Search your evidence files for any real email addresses or names
5. Check that no file contains `AKIA`, `ghp_`, or other credential patterns
6. Verify `git status` shows only expected files being added

---

## 5. Validation Rubric

| Level | Meaning |
|-------|---------|
| Structural Pass | Validator passes: all required files present, all sections present, all terms defined. This is the minimum bar. |
| Content Pass | All artifacts contain real synthetic data — not just template headers. Evidence is specific, dated, and owned. |
| Quality Pass | Evidence tells a coherent story. Decisions are justified. Assumptions are stated. Artifacts cross-reference each other correctly. |
| Portfolio Ready | You can explain every artifact in an interview without notes. You can defend every decision. You can identify where evidence is stronger or weaker. |

The validator only checks structural pass. Content, quality, and portfolio readiness require self-assessment using the rubrics in CHECKLIST.md and module 12.
