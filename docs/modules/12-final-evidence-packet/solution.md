# Module 12 Solution: Final Evidence Packet

---

## Complete Answer

A fully organized evidence packet has the following characteristics:

1. **Cover page** — names the platform (OpsBridge), the review period (June 2026), the preparer (sre_oncall), the date of assembly, and the reviewer (platform_lead).

2. **Evidence table with status** — lists all 18 artifacts with file paths, status ratings (complete/incomplete/not-started), and quality ratings (strong/adequate/weak/missing). The table is filled in with honest self-assessment, not aspirational ratings.

3. **Predictable file locations** — every artifact is saved to its designated subdirectory in `labs/evidence/`. A reader can find the postmortem at `labs/evidence/12-postmortem/` without asking. If the structure is consistent, the packet is navigable.

4. **Version and date on each artifact** — every artifact includes the date it was produced. This matters because evidence produced on 2026-06-12 reflects the state of the platform on that date. If you revisit it in three months, you need to know when it was written.

5. **Named owner on each artifact** — every artifact has a person responsible for its content. Use the synthetic personas consistently: sre_oncall for operational artifacts, security_reviewer for security artifacts, platform_lead for cost and executive artifacts.

6. **Assumptions stated** — every artifact that makes an assumption (a 30-day error budget window, a synthetic pricing approximation, an assumed service criticality tier) states that assumption explicitly at the top of the document.

---

## Reasoning Path

Work through the evidence packet in this order:

**Phase 1: Gather what you have.** Collect all artifacts from modules 01–11. Do not quality-review yet. The goal of phase 1 is to identify gaps — artifacts that are missing or empty. Fill gaps before quality-reviewing.

**Phase 2: Fill gaps.** If an artifact is missing, go back to the relevant module and complete the lab. If an artifact exists but only has template headers, fill in the content using OpsBridge data. Do not proceed to phase 3 until all 18 artifacts have real content.

**Phase 3: Quality-review.** Open each artifact and assess it against the strong/adequate/weak rubric. Bring weak artifacts to at least "adequate." Record your ratings in `FINAL_EVIDENCE_PACKET_TEMPLATE.md`.

**Phase 4: Write the executive summary.** The executive summary is written last because it must reflect the actual evidence, not the outcome you hoped for. If your error budget review shows 87 minutes consumed, the executive summary says 87 minutes consumed — not "budget is healthy" or "budget is at risk" without the number.

**Phase 5: Run the validator.** Both `validate_capstone.py` and `capstoneops.py evidence-packet` must pass before the packet is considered complete.

---

## Evidence References

Each of the 18 artifacts has a corresponding template in `labs/templates/`:

| # | Artifact | Template |
|---|---|---|
| 01 | Service Inventory | `SERVICE_INVENTORY_TEMPLATE.md` |
| 02 | Dependency Map | `DEPENDENCY_MAP_TEMPLATE.md` |
| 03 | Architecture Review | `ARCHITECTURE_REVIEW_TEMPLATE.md` |
| 04 | Cloud Review | `CLOUD_REVIEW_TEMPLATE.md` |
| 05 | Kubernetes Review | `KUBERNETES_REVIEW_TEMPLATE.md` |
| 06 | Automation Review | `AUTOMATION_REVIEW_TEMPLATE.md` |
| 07 | Observability Review | `OBSERVABILITY_REVIEW_TEMPLATE.md` |
| 08 | SLI/SLO Spec | `SLI_SLO_SPEC_TEMPLATE.md` |
| 09 | Error Budget Review | `ERROR_BUDGET_REVIEW_TEMPLATE.md` |
| 10 | Incident Timeline | `INCIDENT_TIMELINE_TEMPLATE.md` |
| 11 | Status Updates | `STATUS_UPDATE_TEMPLATE.md` |
| 12 | Postmortem | `POSTMORTEM_TEMPLATE.md` |
| 13 | Security Review | `SECURITY_REVIEW_TEMPLATE.md` |
| 14 | Risk Register | `RISK_REGISTER_TEMPLATE.md` |
| 15 | Cost Review | `COST_REVIEW_TEMPLATE.md` |
| 16 | Remediation Roadmap | `REMEDIATION_ROADMAP_TEMPLATE.md` |
| 17 | Executive Summary | `EXECUTIVE_SUMMARY_TEMPLATE.md` |
| 18 | Interview Defense Notes | `INTERVIEW_DEFENSE_TEMPLATE.md` |

---

## Common Wrong Approaches

**Submitting templates with headers but no content.** This is the most common error. A file named `postmortem.md` that contains only the section headers from `POSTMORTEM_TEMPLATE.md` is not a completed postmortem. It is a copy of the template.

**Writing "see previous module" without copying the actual artifact.** References to earlier work are not evidence. The artifact must be present in `labs/evidence/`. The reviewer should not have to navigate to another directory to find the actual content.

**Writing the executive summary first then retrofitting evidence to match it.** This produces an executive summary that reads well but misrepresents the platform state. The evidence drives the summary, not the other way around. If your error budget shows 87 minutes consumed but you wrote the executive summary before checking, you may have written "no budget concerns this period." That is inaccurate, and a reviewer will notice the contradiction.

**Rating everything "strong" in the self-assessment.** Professional judgment includes knowing the limits of your own work. An accurate self-assessment that identifies weak areas is more credible than an inflated one that claims uniform excellence.

---

## What a Strong Portfolio Answer Looks Like

A strong evidence packet tells a coherent story without the author present to explain it.

The story has four acts:

1. **Here is the system.** The service inventory, dependency map, and architecture review establish what exists, how it connects, and what it depends on. A reader finishes this section knowing the platform well enough to reason about failure modes.

2. **Here is what went wrong.** The incident timeline, status updates, and postmortem describe SYN-INC-001 in sequence. The reader knows when it started, when it was detected, what was tried, what worked, and what the root cause was. The postmortem's 5 Whys shows the reasoning, not just the conclusion.

3. **Here is what we did about it.** The SLO spec, error budget review, security review, and risk register show the operational posture before and after the incident. The reader can see which risks were open, which SLOs were affected, and what the burn rate looks like.

4. **Here is the plan.** The remediation roadmap and executive summary close the loop. The reader knows what actions are in progress, who owns them, and what the expected trajectory is.

A packet that delivers this four-act story without requiring the reader to ask follow-up questions is a strong portfolio artifact.
