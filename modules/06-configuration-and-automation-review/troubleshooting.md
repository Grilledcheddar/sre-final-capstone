## Module 06 Troubleshooting — Configuration and Automation Review

---

### Problem 1: Learner approves the plan without flagging the destroy action

**Symptom:** Automation review marks all four changes as "safe to apply."

**Likely Cause:** Learner focused on the `safe: true` flags for three changes and did not notice the `safe: false` flag on the destroy action.

**Inspection Step:** Open `labs/sample-data/terraform-plan-summary.json`. Find the `changes` array. Check the `safe` field for each entry. The destroy of SYN-CR-008-staging-old has `safe: false`.

**Fix:** Update the automation review to flag the destroy action as requiring additional verification. Add: "Destroy action cannot be applied without explicit written approval and data verification."

**Prevention:** Always read every change individually, not just the summary counts. A plan with 3 safe changes and 1 unsafe destroy is not safe to apply.

---

### Problem 2: Learner treats the Ansible plaintext variable as a low-priority finding

**Symptom:** Risk register or automation review classifies the plaintext variable as MEDIUM or LOW risk.

**Likely Cause:** Learner does not recognize that plaintext sensitive values in Ansible code represent a credential exposure risk.

**Inspection Step:** Check `labs/sample-data/ansible-run-summary.json` warnings. The warning describes a plaintext variable. Ask: if this Ansible code were committed to a version control repository (as it typically is), would the sensitive value be readable by anyone with repository access?

**Fix:** Reclassify as HIGH risk. Sensitive values in automation code must be stored in the secret store. If this were a real credential, it would need to be immediately rotated in addition to being moved to the secret store.

**Prevention:** When reviewing automation, treat any finding that involves sensitive values in plaintext as HIGH risk by default, regardless of other context.

---

### Problem 3: Learner cannot explain what "drift" means to a stakeholder

**Symptom:** Automation review mentions drift but does not explain the risk clearly.

**Likely Cause:** Learner knows drift is flagged but has not thought through the business risk.

**Inspection Step:** Ask yourself: "If Terraform does not know about the VPC change, and someone applies this plan, what happens to that change?" The answer: Terraform may overwrite the undocumented change, depending on what attribute was modified.

**Fix:** Add a plain-English drift explanation to the automation review: "SYN-CR-007 was modified outside of Terraform. If the plan is applied without investigation, Terraform may overwrite the undocumented change. We must identify who changed the VPC, why, and whether the change should be codified before applying."

**Prevention:** Always explain findings in terms of consequences, not just technical descriptions.

---

### Problem 4: Learner does not cross-reference the Terraform findings with the cloud review

**Symptom:** Automation review and cloud review treat SYN-CR-008 findings independently.

**Likely Cause:** Learner completed modules in isolation without connecting evidence across reviews.

**Inspection Step:** Check cloud-resources.csv for SYN-CR-008 (staging DB). Note: `no encryption at rest` and `no backup`. Now check the Terraform plan: destroy action targets SYN-CR-008-staging-old (same resource class). These are related findings.

**Fix:** Add a cross-reference note to the automation review: "The destroy target SYN-CR-008-staging-old is related to SYN-CR-008 in the cloud review, which has no encryption at rest. Data handling verification is required before destroy."

**Prevention:** When completing each review module, check if your findings appear in any other review. The final evidence packet should tell a coherent story where findings connect across modules.

---

### Problem 5: Learner cannot distinguish between a skipped Ansible task and a failed task

**Symptom:** Review treats the skipped task and the failed task as equivalent issues.

**Likely Cause:** Both appear as non-successful outcomes in the Ansible output, creating confusion.

**Inspection Step:** In `labs/sample-data/ansible-run-summary.json`, check the `skipped_tasks` and `failed_tasks` sections separately. A skipped task did not run because a condition was not met (e.g., `when: env == 'prod'` evaluated false on a staging host). A failed task ran and produced an error.

**Fix:** Distinguish clearly in the review: "One task was skipped because the host is not a production host (condition-based skip — verify the condition is correct). One task failed with an error — this must be fixed before the next run."

**Prevention:** Read the full Ansible run output carefully. Skipped and failed are different outcomes with different responses: verify-condition vs. investigate-and-fix.
