## Module 06 Agent Notes — Configuration and Automation Review

These notes are for maintainers, instructors, and future contributors who need to update, extend, or quality-check this module. They are not part of the learner-facing content.

---

## How to Expand This Module

- Add a "Terraform state drift investigation" exercise: provide synthetic `terraform show` output before and after the drift to help learners practice identifying what specifically changed on SYN-CR-007.
- Add a "Terraform plan review checklist" artifact that learners fill out line-by-line for the plan, similar to a code review checklist.
- Add a "Ansible idempotency test" exercise: provide two versions of a synthetic task (one idempotent, one not), ask learners to identify which is which and explain why.
- Add a "secrets rotation workflow" exercise: ask learners to write the steps for rotating the plaintext variable — move to secret store, update Ansible to reference the store, rotate the actual credential value, verify the next run succeeds.

## What Not to Change

- The Terraform plan's unsafe destroy action (SYN-CR-008-staging-old with `safe: false`): this is the core learning objective for the module. It must remain unsafe-flagged.
- The drift on SYN-CR-007: this is the second core finding. It must remain unresolved (drift not explained in the plan JSON) so learners must investigate.
- The Ansible plaintext variable warning: this is the security finding that teaches variable safety. It must remain in the run summary.
- The connection to cloud-resources.csv (SYN-CR-008 no encryption): the cross-module finding reinforces the principle that evidence connects across reviews.

## Quality Checklist

- [ ] lesson.md explains what Terraform drift means and why it is a blocker, not just a warning
- [ ] lab.md has a findings table format that learners fill out (each finding, risk level, action required)
- [ ] lab.md's Synthetic Data Notice is present and in the correct location (before the steps)
- [ ] solution.md classifies every finding by risk level and provides a specific action for each
- [ ] quiz.md has 10 numbered questions in the format the validator expects
- [ ] troubleshooting.md has 5 problems each with all 5 sections (Symptom / Likely Cause / Inspection Step / Fix / Prevention)
- [ ] No bracket placeholders or unfilled template fields anywhere

## Future Enhancement Ideas

- Add a "policy-as-code review" extension covering Open Policy Agent (OPA) or Sentinel policies that could catch the unsafe destroy and plaintext variable automatically
- Create a synthetic Terraform state file (terraform.tfstate format) for learners to practice reading state directly
- Add a "Change Advisory Board (CAB) simulation" where learners present their automation review findings to a synthetic CAB for approval
- Add guidance on how to write "destroy justification" documentation that meets enterprise change management requirements
