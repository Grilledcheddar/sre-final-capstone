# Academy Update Note — sre-final-capstone

## Status

**Created — study-ready after validation passes**

---

## Repository

**Grilledcheddar/sre-final-capstone**

Academy position: **Final** (15th repository)

Placed after: `sre-security-basics`

---

## Portfolio Artifact

Complete **OpsBridge Final Evidence Packet** — 18 analytical artifacts demonstrating junior SRE and platform operations competency across all academy skill domains.

---

## Prerequisites

All 15 previous academy repositories must be completed before starting this capstone:

1. `linux-for-sre`
2. `networking-for-sre`
3. `git-github-for-sre`
4. `sql-data-workflows-for-ops`
5. `python-automation-sre`
6. `node-postgres-backend-foundations`
7. `containers-zero-to-production`
8. `kubernetes-for-sre`
9. `terraform-for-sre`
10. `ansible-for-sre`
11. `observability-engineering`
12. `cloud-infrastructure-foundations`
13. `reliability-engineering-slos`
14. `incident-response-sre`
15. `sre-security-basics`

---

## Commands

### Validation

```
python tools/validate_capstone.py
```

Checks structural completeness: all required files exist, all module sections present, glossary terms defined, no prohibited content. Must pass before submitting evidence packet.

### Tests

```
python -m unittest discover -s tests
```

Runs 31 unit tests against the helper tool. All tests must pass.

### Helper Commands

```
python tools/capstoneops.py summary
python tools/capstoneops.py services
python tools/capstoneops.py dependencies
python tools/capstoneops.py cloud
python tools/capstoneops.py kubernetes
python tools/capstoneops.py automation
python tools/capstoneops.py observability
python tools/capstoneops.py slos
python tools/capstoneops.py incidents
python tools/capstoneops.py security
python tools/capstoneops.py costs
python tools/capstoneops.py evidence-packet
python tools/capstoneops.py readiness-score
```

---

## Capstone Scenario

The learner operates **OpsBridge** — a synthetic multi-service business platform — as a junior SRE. The platform includes 8 services, 12 cloud resources, a Kubernetes cluster, Terraform and Ansible automation artifacts, observability infrastructure, SLO definitions, incident records, security findings, and cost data.

All data is synthetic. No real infrastructure is accessed.

---

## Definition of Done

- All 14 modules completed (00-13)
- All 18 evidence artifacts produced in `labs/evidence/`
- Validator passes: `python tools/validate_capstone.py`
- Tests pass: `python -m unittest discover -s tests`
- Final evidence packet assembled using `labs/templates/FINAL_EVIDENCE_PACKET_TEMPLATE.md`
- Executive summary written and reviewed
- Interview defense notes complete in `labs/evidence/`

---

## Notes for Academy Maintainers

- All sample data is under `labs/sample-data/` — do not modify these files as they are the source of truth for all 13 helper commands and 31 tests.
- The validator checks for prohibited content including AI attribution markers, unfilled placeholders, and lorem ipsum. Keep all files clean.
- Module content references specific synthetic identifiers (SYN-SVC-001 through SYN-SVC-008, SYN-INC-001 through SYN-INC-005) that correspond to data in the sample data files. Maintain consistency between module content and sample data.
- The readiness score from `capstoneops.py readiness-score` reflects data availability only, not evidence quality. Portfolio readiness requires human review against the quality rubric in CHECKLIST.md.
