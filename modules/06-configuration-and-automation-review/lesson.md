# Module 06: Configuration and Automation Review

## Learning Objectives

By the end of this module you will be able to:

1. Read a Terraform plan summary and identify adds, changes, destroys, and drift
2. Identify unsafe Terraform actions (destroy without verification, unapproved changes) and explain the risk
3. Read an Ansible run summary and identify failed tasks, skipped tasks, and unsafe variable handling
4. Explain what idempotency means and why it matters for configuration automation
5. Produce an automation review document that classifies each finding by risk and provides a remediation recommendation

## Plain-English Explanation

Automation tools like Terraform (for infrastructure) and Ansible (for configuration) are how SRE teams apply changes at scale without logging into each server individually. But automation is only safe when it is reviewed before it runs.

Terraform works by comparing what exists in your infrastructure (the current state) to what the code says should exist (desired state). The difference is called a plan. A plan shows you exactly what will be created, changed, or destroyed before you apply it.

Ansible works by running a playbook — a list of tasks — against a group of hosts. Each task should be idempotent, meaning it produces the same result whether you run it once or ten times. If a task is not idempotent, re-running the playbook causes unexpected changes.

This module teaches you to read these artifacts critically: not just "what will change" but "is this safe to apply, and what could go wrong?"

## Why This Matters for SRE Work

Change is the leading cause of incidents. Most production outages trace back to a change — a deployment, a configuration update, a Terraform apply, an Ansible run — that had an unexpected side effect.

Automation review is a safety gate. Before any automation touches production, an SRE should be able to answer:
- What exactly will change?
- Is there any action that cannot be easily undone?
- Are any sensitive values handled safely?
- Has this been tested in a non-production environment?
- Does someone need to approve this before it runs?

## Capstone Context

The OpsBridge synthetic Terraform plan (SYN-TF-PLAN-20260601) has four proposed changes, one of which is a DESTROY action on a staging database resource (SYN-CR-008-staging-old). The plan also shows drift on SYN-CR-007 (the production VPC) — meaning someone changed the VPC outside of Terraform without updating the code.

The synthetic Ansible run shows a failed task on one host, a skipped task, and a warning about a sensitive variable stored in plain text (not from the secret store). These are the findings you will review in this module.

## Mental Model

Think of a Terraform plan like a surgical consent form. The surgeon (Terraform) tells you exactly what they will do before they do it. You sign off (approve) based on what is listed. If the plan says "remove kidney" and you only consented to "remove appendix," you do not sign. Apply only what you understand and consent to.

Think of Ansible idempotency like a light switch. A properly written Ansible task is like a light switch, not a push button. Running it once turns the light on. Running it again leaves the light on — it does not toggle it off. A non-idempotent task is a push button: running it twice produces a different result than running it once.

## Beginner Example

Terraform plan review for a small change:
- Add: 1 new firewall rule (low risk — adds capability)
- Change: TLS certificate rotation on the load balancer (low risk — documented cert renewal)
- Destroy: old staging database (HIGH RISK — irreversible, requires data verification first)
- Drift detected: VPC settings changed outside Terraform (MEDIUM RISK — who changed it? why?)

Before approving this plan, a junior SRE would ask: "Has anyone verified SYN-CR-008-staging-old has no active connections or unreplicated data before we destroy it?"

## Operational Example

In a real SRE organization, Terraform plans are posted as comments on pull requests in version control. A minimum of one additional engineer reviews and approves the plan before `terraform apply` runs in production. The approval is recorded in the change management system (e.g., SYN-CHANGE-001). If drift is detected, the on-call team investigates before the plan is applied — drift could mean someone made an emergency change that Terraform would overwrite.

## Common Mistakes

- Approving a Terraform plan without reading every destroy action line by line
- Assuming idempotency without verifying it (Ansible tasks that use shell commands are often not idempotent)
- Storing sensitive values in plain text Terraform variables or Ansible vars files instead of the secret store
- Applying a plan with detected drift without first understanding what caused the drift
- Treating a failed Ansible task as "just retry it" without understanding why it failed

## Evidence You Must Produce

Using the templates in `labs/templates/`, complete:
- `labs/evidence/automation-review.md` — filled-in AUTOMATION_REVIEW_TEMPLATE.md covering both Terraform and Ansible findings
- A risk classification for each finding (unsafe destroy, drift, failed task, unsafe variable, skipped task)
- A recommendation for each finding: approve, reject, investigate, or remediate before apply

## Summary

Automation review is not about whether the code is correct — it is about whether the change is safe. A Terraform plan that is syntactically valid and passes linting can still destroy data if reviewed carelessly. An Ansible playbook that runs without errors can still introduce security vulnerabilities if sensitive values are handled unsafely. Your job as a reviewing SRE is to evaluate the human risk, not just the technical correctness.
