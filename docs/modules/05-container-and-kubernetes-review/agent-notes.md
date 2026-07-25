## Module 05 Agent Notes — Container and Kubernetes Review

These notes are for maintainers, instructors, and future contributors who need to update, extend, or quality-check this module. They are not part of the learner-facing content.

---

## How to Expand This Module

- Add a kubectl command simulation: create synthetic terminal output for `kubectl describe pod` and `kubectl get events` commands that learners would use to investigate a probe failure. This gives learners exposure to realistic kubectl output without requiring a live cluster.
- Add a deployment YAML diff exercise: provide two versions of the reporting deployment YAML (before and after the probe fix) and ask learners to describe what changed and why.
- Add an image lifecycle policy exercise: ask learners to write a policy statement for image retention (e.g., "images older than 90 days with no active deployments must be scanned and either retained with documented exception or deleted").
- Add a Node resource pressure scenario: provide a synthetic `kubectl top node` output showing high memory utilization and ask learners to identify which deployment is most likely the cause given no resource limits.

## What Not to Change

- The kubernetes-objects.yaml file: the intentional gap (reporting deployment missing probe and limits) must remain. It is the primary learning objective for this module and is referenced in solution.md, quiz questions, and the worked example.
- The container-images.csv: SYN-IMG-003 (old api image with critical CVE) must remain to provide the registry risk finding. SYN-IMG-006 (metrics-collector with high CVE) must remain as a secondary finding.
- The connection to SYN-INC-001: the readiness probe gap must remain linked to the incident. This cross-module connection is central to the "evidence tells a coherent story" principle of Module 12.

## Quality Checklist

- [ ] solution.md connects the reporting deployment gap to SYN-INC-001 (readiness probe as a proven failure mode)
- [ ] solution.md explains blast radius of missing resource limits (node resource exhaustion)
- [ ] quiz.md has 10 questions in the numbered format the validator expects
- [ ] troubleshooting.md has 5 problems each with Symptom / Likely Cause / Inspection Step / Fix / Prevention
- [ ] agent-notes.md does not duplicate the lesson content — it focuses on expansion ideas
- [ ] No bracket placeholders or unfilled template fields in any file

## Future Enhancement Ideas

- Add a "Kubernetes security review" extension covering Pod Security Admission policies, network policies, RBAC review, and service account token minimization
- Add a synthetic `kubectl audit-log` output for learners to practice detecting suspicious Kubernetes API activity
- Create a "container image promotion pipeline" exercise: learner must approve or reject an image based on its scan report
- Add a "what happens during a rollout" animation description (text-based) so learners understand the sequence of events that readiness probes intercept
