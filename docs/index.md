# SRE Final Capstone

Integrate the SRE Transition Academy domains in a portfolio-grade operational review of the fictional OpsBridge Lab system.

This capstone is evidence-driven, local-first, and scenario-based. It uses synthetic logs, metrics, alerts, configuration records, incident evidence, and stakeholder requirements. It does not require production systems, customer data, cloud credentials, paid infrastructure, destructive cleanup, or real service restarts.

## Start here

1. Begin with [Capstone orientation](modules/00-capstone-orientation/lesson.md).
2. Work through Modules 00–13 in order, using focused 15–30 minute study blocks.
3. For each module, read the primer, define unfamiliar cross-domain terms, inspect the supplied evidence, complete the guided lab and independent challenge, and record your reasoning.
4. Finish the final evidence packet and [interview-style defense](modules/13-final-presentation-and-interview-defense/lesson.md).

## What you will demonstrate

- Architecture, Linux operations, networking, cloud, container, Kubernetes, and automation review
- Service and messaging dependency reasoning using synthetic operational evidence
- Logs, metrics, alerting, SLIs, SLOs, and error-budget analysis
- Incident-response, defensive security, runbook, and production-readiness judgment
- Stakeholder communication, a portfolio artifact packet, and an interview-style defense

## Safety boundary

All systems and evidence are fictional or synthetic. Keep security work defensive and review-oriented. Do not use real credentials or customer data, touch production systems, perform destructive cleanup, or restart real services. Any operational action must remain local and simulated.

## Content layout

The repo-level `modules/` directory is the source of truth. `docs/modules/` is the exact MkDocs mirror used by this Academy mini-site. Update source modules first, then refresh and validate the mirror before review.

Existing templates, sample data, worked reviews, reference architecture, glossary, validation guide, and portfolio guide remain part of the capstone package.

## Run locally

```bash
bash scripts/start-site.sh
```

Open `http://localhost:8041`.

Run the complete site and course checks with:

```bash
bash scripts/check-site.sh
```
