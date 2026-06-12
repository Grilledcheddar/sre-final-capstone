# Capstone Completion Checklist

Use this checklist to track your progress through the OpsBridge Lab capstone. Mark each item when it is genuinely complete — not when you have written something, but when you believe what you have written is accurate, complete, and supported by evidence from the synthetic data.

---

## Module Readiness Checklist

Check each module when you have completed its evidence output and are ready to move to the next module. Do not mark a module complete until its corresponding evidence artifact is written and satisfies the quality criteria in the `CAPSTONE_BRIEF.md`.

- [ ] **Module 00 — Orientation:** Environment is set up, synthetic data is accessible, all helper tool commands run without errors, and you have read `REFERENCE_ARCHITECTURE.md` in full.
- [ ] **Module 01 — Architecture Review:** You have read the full system description, identified all eight primary services by ID and function, and produced `evidence/service-inventory.md` with complete entries for each service.
- [ ] **Module 02 — Dependency Mapping:** You have traced all service-to-service dependencies, identified failure domains, mapped the blast radius of each service failure, and produced `evidence/dependency-map.md`.
- [ ] **Module 03 — Cloud Review:** You have reviewed the synthetic cloud infrastructure in `infra/terraform/` and the infra summary tool output, identified zone distribution, cost drivers, and change control gaps, and produced `evidence/cloud-review.md` and `evidence/cost-review.md`.
- [ ] **Module 04 — Kubernetes Review:** You have inspected Kubernetes manifests in `infra/kubernetes/`, identified resource limit gaps, namespace hygiene issues, and missing pod disruption budgets, and produced `evidence/kubernetes-review.md`.
- [ ] **Module 05 — Automation Review:** You have reviewed Terraform and Ansible artifacts in `infra/`, identified drift, idempotency issues, and unsafe variable handling, and produced `evidence/automation-review.md`.
- [ ] **Module 06 — Observability Review:** You have audited log, metric, alert, and dashboard coverage for all eight services, identified specific gaps, and produced `evidence/observability-review.md`.
- [ ] **Module 07 — SLO Definition:** You have defined SLIs and SLOs for all critical user journeys, specified alerting thresholds, and produced `evidence/sli-slo-spec.md` following the format in `STYLE_GUIDE.md`.
- [ ] **Module 08 — Error Budget Review:** You have calculated error budgets for all SLOs defined in Module 07, assessed burn rate, determined whether feature work should continue for each service, and produced `evidence/error-budget-review.md`.
- [ ] **Module 09 — Incident Triage:** You have read the simulated incident data, classified the incident by severity and priority with documented justification, written three status updates, and produced `evidence/incident-timeline.md` and `evidence/status-updates.md`.
- [ ] **Module 10 — Incident Postmortem:** You have written a complete blameless postmortem for the simulated incident including root cause, contributing factors, action items, and lessons learned, and produced `evidence/postmortem.md`.
- [ ] **Module 11 — Security Review:** You have reviewed IAM configuration, secrets hygiene, vulnerability findings, and network exposure from the synthetic security findings data, produced `evidence/security-review.md` and `evidence/risk-register.md`.
- [ ] **Module 12 — Remediation Roadmap:** You have synthesized findings from all prior modules, assigned priorities, sequenced remediation actions, and produced `evidence/remediation-roadmap.md`.
- [ ] **Module 13 — Executive Report:** You have synthesized all findings into a leadership-facing summary readable by a non-technical audience, and produced `evidence/executive-summary.md`.

---

## Final Evidence Packet Checklist

All 18 artifacts must be present and complete in the `evidence/` directory. Check each when the artifact is written, evidenced, and structurally complete.

### Service and Architecture Evidence

<!-- Required artifacts: service inventory, dependency map, architecture review -->

- [ ] **`evidence/service-inventory.md`** — Service inventory: all eight OpsBridge services listed with service ID, name, tier, owner role, primary function, direct dependencies, and current health status from synthetic data.
- [ ] **`evidence/dependency-map.md`** — Text-based dependency graph showing all service relationships, failure domains, and blast radius analysis for each service. At least one "what breaks if X fails" analysis per service.
- [ ] **`evidence/architecture-review.md`** — Assessment of the OpsBridge architecture including identified strengths, design risks, single points of failure, and architectural recommendations. Every finding cited to a specific component or data point.

### Infrastructure Evidence

- [ ] **`evidence/cloud-review.md`** — Review of synthetic cloud infrastructure covering zone distribution, resource allocation, network boundary review, quota concerns, and change control findings. Cited to synthetic resource identifiers.
- [ ] **`evidence/kubernetes-review.md`** — Review of Kubernetes cluster configuration including resource limits coverage, namespace isolation assessment, pod disruption budget gaps, and deployment risk findings. Cited to specific manifest names and namespace identifiers.
- [ ] **`evidence/automation-review.md`** — Review of Terraform and Ansible artifacts covering state drift findings, idempotency issues, unsafe variable handling, and decommissioned inventory entries. Cited to specific file paths in `infra/`.

### Observability Evidence

- [ ] **`evidence/observability-review.md`** — Audit of log, metric, alert, and dashboard coverage for all eight services. Identifies specific services with missing or incomplete coverage. Includes a gap matrix and prioritized remediation recommendations.

### Reliability Evidence

- [ ] **`evidence/sli-slo-spec.md`** — Complete SLI and SLO specifications for all critical user journeys (minimum three: user login, dashboard load, alert-to-ticket flow). Each SLO includes CUJ, SLI definition, target, window, error budget calculation, and alerting thresholds.
- [ ] **`evidence/error-budget-review.md`** — Error budget calculations for all defined SLOs using synthetic metric data. Burn rate analysis for the assessment period. Explicit recommendation on whether feature work should proceed or be paused for each service.

### Cost Evidence

- [ ] **`evidence/cost-review.md`** — Review of synthetic cloud cost data including cost breakdown by service, identified optimization opportunities, and at least two specific remediation recommendations with estimated savings.

### Incident Evidence

- [ ] **`evidence/incident-timeline.md`** — Chronological timeline of the simulated major incident using ISO 8601 timestamps. Covers from first symptom through resolution. Every entry includes a specific, observable event and the role of the actor who performed any action.
- [ ] **`evidence/status-updates.md`** — Three distinct status updates: initial declaration, mid-incident update, and resolution notice. Each update is audience-appropriate (for a non-technical stakeholder audience) and factual.
- [ ] **`evidence/postmortem.md`** — Complete blameless postmortem following the format in `STYLE_GUIDE.md`. Includes summary, impact, timeline reference, root cause (in system terms), contributing factors, what went well, what did not go well, action items with owner roles and due dates, and lessons learned.

### Security Evidence

<!-- Required artifacts: security review, risk register -->

- [ ] **`evidence/security-review.md`** — Security review covering IAM configuration, secrets management hygiene, vulnerability findings from the synthetic scan, and network exposure. Each finding classified by severity and cited to a specific synthetic data point.
- [ ] **`evidence/risk-register.md`** — Risk register: prioritized register of all significant risks identified across all modules. Each entry includes risk description, likelihood, impact, current controls, priority level, recommended mitigation, owner role, and target date.

### Synthesis Evidence

- [ ] **`evidence/remediation-roadmap.md`** — Sequenced, prioritized remediation plan incorporating all significant findings. Includes rationale for sequencing, estimated effort per item, owner role assignments, and dependencies between items.
- [ ] **`evidence/executive-summary.md`** — Leadership-facing summary of platform health, reliability posture, security posture, and recommended actions. Readable without technical background. No unexplained jargon. Specific findings stated in plain language.
- [ ] **`evidence/interview-defense-notes.md`** — Personal notes documenting how you would explain each artifact in an interview, what tradeoffs you made and why, what you would do differently, and what questions you expect to be asked.

---

## Portfolio Readiness Checklist

- [ ] You can describe what OpsBridge is and what you did in one minute without looking at any notes.
- [ ] You can explain what synthetic data means and why the skills are still real.
- [ ] You have at least three resume bullets drafted that describe your capstone work at an appropriate level for your target role.
- [ ] You have identified the two or three artifacts you are most proud of and can explain why they represent good work.
- [ ] You have identified the artifact or section you found most difficult and can explain what you learned from it.
- [ ] You have a prepared answer for "what would you do differently if you did this again?"
- [ ] You have read `PORTFOLIO_GUIDE.md` in full and drafted your LinkedIn project summary.
- [ ] You have practiced explaining the error budget math without looking at your notes.
- [ ] You have practiced explaining the postmortem contributing factors without reading the postmortem.
- [ ] You have a prepared response for "but you didn't actually operate a real system — how is this relevant?"

---

## Interview Readiness Checklist

The following questions represent the kind of scrutiny you should be able to handle. Check each when you are confident you can answer it clearly and without hesitation.

**Architecture and dependencies:**
- [ ] I can explain what each of the eight OpsBridge services does without looking at the reference architecture.
- [ ] I can explain what happens to each other service if SYN-SVC-002 (the API) goes down.
- [ ] I can explain what the difference between a public tier, an internal tier, and a data tier is, and why those boundaries matter.
- [ ] I can explain what a failure domain is and name the failure domains in OpsBridge.

**SLOs and error budgets:**
- [ ] I can explain what a critical user journey is and give an example from OpsBridge.
- [ ] I can explain the difference between an SLI and an SLO.
- [ ] I can explain the error budget math from scratch: what the target is, what the budget is, and how burn rate is calculated.
- [ ] I can explain why an error budget matters operationally: what it enables, what it prevents.
- [ ] I can explain what burn rate is and why a fast burn is more urgent than a slow burn at the same total consumption.

**Incident response:**
- [ ] I can walk through the simulated incident from first symptom to resolution without notes.
- [ ] I can explain why the postmortem is blameless and give a specific example of how I rephrased a blaming statement into a systems-thinking statement.
- [ ] I can explain the difference between mitigation and resolution and give a specific example from the incident.
- [ ] I can explain what I would have done differently in the incident response if I had better observability.

**Security:**
- [ ] I can explain the difference between a vulnerability and a risk.
- [ ] I can explain how I prioritized the security findings and what criteria I used.
- [ ] I can explain what IAM least-privilege means and give an example of what a violation looks like in the synthetic data.
- [ ] I can explain what secrets hygiene means and describe at least one finding from the automation review.

**General SRE:**
- [ ] I can explain what toil is and identify at least two sources of toil in OpsBridge.
- [ ] I can explain what a runbook is for and describe a runbook I wrote during the capstone.
- [ ] I can say "I don't know, but here is how I would investigate" when asked something I genuinely do not know, without evasion or invented answers.

---

## Final Sign-Off Checklist

Complete these steps as the very last actions before submitting your evidence packet.

- [ ] Run `python tools/validate_capstone.py` — zero errors reported.
- [ ] Run `python -m unittest discover -s tests` — all tests pass.
- [ ] Search the entire `evidence/` directory for the strings "TODO", "TBD", "placeholder", "lorem ipsum" — zero occurrences.
- [ ] Search the entire `evidence/` directory for the strings "password", "secret", "token", "api_key", "private_key" — zero occurrences.
- [ ] Confirm that no file in `evidence/` contains any real personal name, real company name, real cloud account ID, or real IP address.
- [ ] Confirm that all service references in evidence files use synthetic identifiers (SYN-SVC-001 through SYN-SVC-008) and not invented identifiers.
- [ ] Confirm that all timestamps in the incident timeline are ISO 8601 format.
- [ ] Review `evidence/interview-defense-notes.md` to confirm it reflects your own reasoning, not copied text from the module instructions.
- [ ] Confirm that your Git commit history shows incremental progress (at least one commit per module) rather than a single bulk commit.
- [ ] Read the executive summary aloud — if you stumble on any sentence, it needs to be rewritten.
- [ ] Read the postmortem contributing factors section — confirm no entry could be read as assigning blame to an individual.
- [ ] Check that the remediation roadmap entries are sequenced and have an explicit rationale for their order.
- [ ] Confirm `evidence/` is committed and pushed to your personal fork of this repository.
