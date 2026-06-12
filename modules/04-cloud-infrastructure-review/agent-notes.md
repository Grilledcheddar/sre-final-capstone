# Module 04 Agent Notes — Cloud Infrastructure Review

These notes are for maintainers, instructors, and future contributors who need to update, extend, or quality-check this module. They are not part of the learner-facing content.

---

## How to Expand This Module

### Adding a new resource to cloud-resources.csv

If you add a new resource (SYN-CR-013 or later) to `labs/sample-data/cloud-resources.csv`:
1. Update the resource count references in `lesson.md` (currently states "12 resources") and `lab.md` Step 1.
2. Update the count references in `solution.md` Reasoning Path (prod count, staging count, backup enabled count).
3. Update quiz question 1 if the new resource changes the correct backup-enabled count.
4. Update troubleshooting Problem 1 if the new resource is a type that is commonly missed.
5. If the new resource has a HIGH-severity finding, update the solution.md top-three-findings list.

### Adding a new risk scenario

To add a new intentional misconfiguration or risk scenario to the inventory:
1. Add it to the appropriate resource's `risk_notes` field in `cloud-resources.csv`.
2. Document it in `lesson.md` Capstone Context under "Key findings."
3. Add it to `lab.md` Step 4 or Step 5 as appropriate.
4. Add it to `solution.md` Evidence References.
5. Consider whether it changes the top-three risk ranking in `solution.md`.

### Adding VPC or subnet detail

A future version of the lab could include a `network-exposure.csv` file (which already exists in `labs/sample-data/`) to give learners data about which resources are in public vs. private subnets. If added to Module 04, update `lab.md` to include a Step for reading that file and the four-boundary classification table in `lesson.md` to reference specific subnet data.

### Adjusting the TLS expiry date

SYN-CR-004's TLS certificate expires 2026-09-01. This was set to be approximately 90 days from the capstone's assumed review date (2026-06-12). If the capstone is revised for a different review date, update the expiry date to maintain approximately 80–90 days of lead time in the finding. Update `lesson.md`, `lab.md`, `solution.md`, and `quiz.md` question 6 accordingly.

---

## What Not to Change

### The three HIGH-severity findings

The three HIGH findings (SYN-CR-006 public read, SYN-CR-002 no HA, SYN-CR-008 no encryption) are referenced across `lesson.md`, `lab.md`, `solution.md`, `quiz.md`, and `troubleshooting.md`. They are also cross-referenced from Module 10 (Security Review) and Module 11 (Cost Review). Changing which resources carry HIGH findings requires updates across all six files in this module plus cross-references in modules 10 and 11.

### The backup_enabled=yes resources

The correct answer to "which resources have backup enabled" is SYN-CR-001, SYN-CR-002, and SYN-CR-009. Quiz question 1 tests this specifically. Do not add backup=yes to other resources without updating question 1 and its answer key.

### The "single replica no HA" note on SYN-CR-002

This finding is cross-referenced from Module 03's blast radius analysis (it is the infrastructure finding that underlies the opsbridge-db availability risk) and Module 09 (incident drill scenario). The HA gap is a load-bearing finding across multiple modules. Removing or softening it requires reviewing all cross-module references.

### The public read finding on SYN-CR-006

This is used as the primary example in `lesson.md` Beginner Example and in `solution.md`'s portfolio defense example. It is also referenced in the stretch challenge (monitoring design). Changing the resource or the finding type requires revisions to these sections.

---

## Quality Checklist

Before publishing any update to this module, verify:

- [ ] `lesson.md` covers all four boundary types with examples from cloud-resources.csv.
- [ ] `lesson.md` Capstone Context resource count (12 total, 10 prod, 2 staging) matches cloud-resources.csv.
- [ ] `lab.md` has at least 8 numbered steps and a Production Translation section.
- [ ] `lab.md` Step 3 backup gap count (9 resources) matches cloud-resources.csv.
- [ ] `solution.md` Reasoning Path backup enabled count (3 resources) matches cloud-resources.csv.
- [ ] `solution.md` owner counts (platform_lead: 7, sre_oncall: 4, security_reviewer: 1) match the CSV.
- [ ] `quiz.md` has exactly 10 numbered questions with a complete answer key.
- [ ] `quiz.md` question 1 correct answer (B: 3 resources) matches cloud-resources.csv.
- [ ] `troubleshooting.md` has exactly 5 problems with all five components each.
- [ ] All TLS expiry dates and day counts in lesson.md, lab.md, solution.md, and quiz.md are consistent.
- [ ] No real credentials, cloud account IDs, or real cloud resource names appear anywhere.
- [ ] No TODO, TBD, placeholder, or lorem ipsum text appears anywhere.
- [ ] All SYN-CR-* identifiers match those in cloud-resources.csv.

---

## Future Enhancement Ideas

### Idea 1 — Add a cost summary calculation to the lab

The `cost_usd_monthly` column in `cloud-resources.csv` allows learners to calculate total monthly cloud spend by environment and owner. A future lab step could ask learners to sum costs by category and identify cost optimization opportunities beyond the over-provisioned staging cluster. This connects to Module 11 (Cost and Operational Risk Review) and provides a data-driven cost review exercise.

### Idea 2 — Add a network topology diagram exercise

A future challenge could ask learners to draw a network topology diagram showing which resources are in the public subnet vs. private subnet, and which resources communicate with which. This would require expanding the network-exposure.csv data to include subnet information. The exercise bridges cloud infrastructure review with the network boundary concepts in the lesson.

### Idea 3 — Add a cloud provider security advisory lookup

A future version could include a fictional security advisory file listing known vulnerabilities in specific managed service versions (for example, the Kubernetes version on SYN-CR-001). Learners would cross-reference the advisory against their inventory to identify which resources are affected. This simulates the real-world task of triaging a cloud security advisory against a live inventory.

### Idea 4 — Expand the change-records.md with more detailed entries

The current change-records.md has minimal entries. Adding more detailed change records (including who made the change, what approval was obtained, and what testing was done) would allow a more rigorous cross-reference exercise. Learners would not just check whether a date matches but would evaluate whether the change record is complete and compliant with a defined change management policy.

### Idea 5 — Connect to a compliance framework checklist

Adding a fictional compliance checklist (based loosely on CIS Cloud Benchmarks) would let learners score the OpsBridge inventory against specific controls. This bridges cloud infrastructure review with the security review in Module 10 and gives the findings a compliance framing that many real SRE roles require.
