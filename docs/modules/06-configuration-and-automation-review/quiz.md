## Module 06 Quiz — Configuration and Automation Review

1. What is "drift" in the context of Terraform?

   a) When the Terraform code has syntax errors
   b) When infrastructure was changed outside of Terraform without updating the code
   c) When a Terraform plan takes too long to apply
   d) When two team members apply the plan at the same time

2. Why is a Terraform destroy action higher risk than a change action? (short answer)

3. The Terraform plan shows drift on SYN-CR-007 (the production VPC). What is the correct next step before applying the plan?

   a) Apply the plan immediately to fix the drift
   b) Ignore the drift because VPC changes are always safe
   c) Investigate who changed the VPC and why before applying
   d) Delete the Terraform state file and re-import

4. What does "idempotent" mean in the context of Ansible tasks? (short answer)

5. The Ansible run summary shows a sensitive variable stored in plain text. What is the correct remediation?

   a) Add a comment to the variable explaining it is sensitive
   b) Move the variable value to the cloud secret store and inject it at runtime
   c) Rename the variable to indicate it is sensitive
   d) Encrypt the Ansible playbook file

6. The Ansible run has `tasks_failed: 1`. What is the correct next step? (short answer)

7. A Terraform plan has `approved: false` but someone wants to apply it immediately because "it is urgent." What is the correct SRE response? (short answer)

8. What does it mean if an Ansible run reports `idempotent: false`?

   a) The playbook has syntax errors
   b) Running the playbook a second time would modify the system state again
   c) The playbook skipped one or more tasks
   d) The playbook requires root privileges

9. Cross-referencing the Terraform plan destroy action (SYN-CR-008-staging-old) with the cloud resource inventory (SYN-CR-008 in cloud-resources.csv), what additional risk does the cloud review reveal about this resource class? (short answer)

10. What information must appear in a change record for a Terraform destroy action to be considered properly approved? (short answer)

---

## Answer Key

**1. Answer: b**
Drift means someone changed infrastructure without going through Terraform. The code and the real world are out of sync.

**2.** Destroy deletes infrastructure. Recovery requires a backup or full recreation. Changes can usually be reversed by re-applying a previous plan. A destroy that removes a database or network resource can cause data loss that no Terraform command can undo.

**3. Answer: c**
Investigate first. Applying the plan over drift without understanding the cause could overwrite an authorized emergency change, removing a fix that was keeping production stable.

**4.** Idempotent means the end state is the same no matter how many times the task runs. Running the task once or ten times produces identical results. It is safe to re-run without accumulating side effects.

**5. Answer: b**
Sensitive values must be stored in a secrets manager and injected at runtime, never in plaintext in version control. Anyone with access to the playbook repository can read the value.

**6.** Investigate the root cause before re-running. Read the error message to determine whether it is a host-level issue or a task-level issue. Repeated failures without investigation create noise and may mask deeper systemic problems.

**7.** Obtain documented approval before applying. If truly urgent, document the emergency in the change record and get verbal approval from the appropriate authority, then follow up with written documentation immediately after. Urgency is documented in the change record as the rationale — it does not bypass the approval requirement.

**8. Answer: b**
Running the playbook again would modify the system state further. This indicates the playbook has non-idempotent tasks that produce different results on repeated runs, which makes it unsafe to re-run freely.

**9.** cloud-resources.csv shows SYN-CR-008 has no encryption at rest. This means any data in the staging DB resource class was stored unencrypted. Destroying without data verification is a higher data handling risk when the data was never encrypted — there is no encryption to ensure data cannot be reconstructed from storage media.

**10.** The change record must include: the resource identifier being destroyed, a description of the destroy action, confirmation that no active connections or unreplicated data exist, explicit written approval from the resource owner and a platform lead, the date of approval, the rationale for destruction, and the post-apply outcome after the destroy runs.
