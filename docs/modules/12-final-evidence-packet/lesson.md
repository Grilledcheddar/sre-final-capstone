# Module 12: Final Evidence Packet

## Learning Objectives

By the end of this module, you will be able to:

1. Explain what a final evidence packet is and why it is the primary deliverable of the capstone.
2. Describe all 18 required artifacts and the purpose of each.
3. Distinguish between evidence that is merely present and evidence that is strong.
4. Apply a structured quality bar to review your own artifacts before submission.
5. Write an executive summary that accurately reflects the evidence you produced, not the outcome you wished for.

---

## Plain-English Explanation

A final evidence packet is a complete, organized, auditable collection of artifacts that proves you can operate a platform responsibly. It is not a single document. It is a folder of specific files, each covering a distinct operational domain, assembled in a way that a reader can navigate without asking you for help.

Think about what "auditable" means: if someone picked up your evidence packet without any prior context, they should be able to answer four questions on their own. What is the system? What happened? What did you do about it? What is the plan going forward? If any of those questions requires the reader to ask a follow-up, the packet is incomplete.

Every artifact in the packet has a job. The service inventory tells the reader what services exist and who owns them. The incident timeline tells the reader exactly what happened during SYN-INC-001 and when. The postmortem tells the reader why it happened and what changed as a result. The executive summary ties all of it together in a format a platform lead can read in five minutes.

Strong evidence is specific, dated, and attributed. It names the service (opsbridge-api, not "the API"), the person (sre_oncall, not "the on-call engineer"), and the time (2026-06-12T02:14:00Z, not "early in the morning"). Weak evidence uses vague language, has no timestamps, omits the reasoning behind decisions, and could have been written without looking at any data.

---

## Why This Matters for SRE Work

Evidence packets are used in real SRE organizations across four recurring situations.

**On-call handoff.** When one engineer hands off to another mid-incident, the incoming engineer needs a current state document: what is happening, what has been tried, what is known. The incident timeline and status updates in your evidence packet are the on-call handoff artifact.

**Audit readiness.** Regulated industries require proof of reliability controls. A security team auditing your platform does not want a verbal explanation. They want dated documents showing what controls exist, what risks are known, and who owns remediation. The risk register and security review in your evidence packet are the audit artifacts.

**Blameless postmortems.** The postmortem is the institutional memory of an incident. Done well, it becomes a searchable record that prevents the same failure from occurring twice. Done poorly, it becomes a paragraph that says "we fixed it" and teaches nothing.

**Leadership reporting.** Platform leads and engineering directors need a quarterly signal: is reliability improving, are costs under control, are risks being addressed? The executive summary is that signal.

---

## Capstone Context

In this capstone, the evidence packet is the primary deliverable. Completing the individual module labs produces the raw material. This module teaches you to assemble that material into a coherent, reviewable package.

The 18 required artifacts span every major SRE domain: service understanding, incident response, reliability measurement, security, cost, and communication. A complete packet demonstrates breadth. Strong content in each artifact demonstrates depth. The combination is what makes a portfolio compelling.

The evidence is based entirely on synthetic OpsBridge data. OpsBridge is a fictional platform with eight synthetic services (SYN-SVC-001 through SYN-SVC-008), one synthetic incident (SYN-INC-001), and a domain of opsbridge.example.test. The synthetic nature of the data does not diminish the analytical skills the work demonstrates.

---

## Mental Model

Think of it like a pilot's logbook: every flight, every check, every anomaly documented. Not just what happened, but what you decided and why.

A pilot's logbook does not say "flew from A to B, everything was fine." It records departure time, arrival time, weather conditions, fuel consumption, any deviations from the flight plan, and the pilot's decisions at each decision point. The logbook is useful because it is specific enough to reconstruct what happened and complete enough to answer questions that arise later.

Your evidence packet is the same. It is not a summary of what you studied. It is a record of what you analyzed, what you found, what you decided, and what you recommended.

---

## Beginner Example: A 3-Artifact Mini-Packet

Before assembling all 18 artifacts, consider a simplified version with three: service inventory, incident timeline, and executive summary. This shows what makes each artifact strong versus weak.

**Service Inventory**

Weak version:
> "There are several services. The main one handles API requests. Some are more important than others."

Strong version:
> "8 services are inventoried. SYN-SVC-001 (opsbridge-api) is Tier 1, owned by sre_oncall, with dependencies on SYN-SVC-004 (opsbridge-db) and SYN-SVC-005 (opsbridge-cache). SYN-SVC-008 (opsbridge-debug) is Tier 4 and scheduled for decommission. All services have defined owners and SLO targets."

The strong version is specific. A reader can act on it.

**Incident Timeline**

Weak version:
> "There was an incident. The team responded and fixed it. The service was restored."

Strong version:
> "SYN-INC-001 began at 2026-06-12T02:03:00Z when automated monitoring detected a 503 error rate of 41% on opsbridge-api. sre_oncall acknowledged at 02:14:00Z (11-minute detection-to-ack gap). Root cause identified at 02:31:00Z: missing readiness probe in the v2.4.1 deployment. Rollback executed at 02:38:00Z. Service restored at 02:39:00Z. Total duration: 36 minutes."

The strong version has timestamps, actors, and a root cause. A reader can verify each step.

**Executive Summary**

Weak version:
> "The platform is mostly healthy. There was one incident this period. Costs are reasonable. Security needs some work."

Strong version:
> "OpsBridge is operating at 99.61% availability this period against a 99.5% SLO target. One SEV-2 incident (SYN-INC-001) consumed 87 of 216 budgeted downtime minutes. Two critical security risks are open with target remediation dates of 2026-06-19. Monthly infrastructure cost is $943, with $187/month in identified waste candidates. Recommended actions: close open security risks by target date, implement readiness probe gate in CI/CD, review cost optimization candidates."

The strong version has numbers. The reader knows exactly where things stand.

---

## Operational Example

On a real SRE team, an evidence packet supports a quarterly reliability review. The format varies by organization, but the content is consistent: what happened this quarter, what broke, how the team responded, what improved, what the plan is for next quarter.

A senior SRE assembles the packet before the review meeting. The platform lead reads the executive summary before the meeting. During the meeting, the SRE team presents findings from each section. Action items are assigned owners and due dates. The packet becomes a record of the meeting's decisions.

The skills you practice in this capstone directly map to that process. Assembling the packet, writing the executive summary, and being able to defend each artifact's content are the skills that matter.

---

## Common Mistakes

**Listing artifacts without content.** Creating 18 files that contain only template headers does not constitute a completed evidence packet. Every artifact must have real content based on OpsBridge data.

**Copying template headers without filling them in.** A table with column names but no rows is not evidence. A risk register that says "risk_id | description | likelihood" without any entries tells the reader nothing.

**Omitting assumptions.** Every artifact makes assumptions. The error budget calculation assumes a 30-day window. The cost review assumes synthetic pricing approximations. State your assumptions explicitly. An unstated assumption that turns out to be wrong is a gap; a stated assumption is a known constraint.

**Not naming who reviewed the evidence.** Artifacts without reviewers cannot be audited. Every artifact should name an owner (the person responsible for its content) and, where applicable, a reviewer (the person who checked it). Use the synthetic personas: sre_oncall, platform_lead, security_reviewer, user_alpha, user_beta.

**Writing the executive summary first.** The executive summary must reflect the actual evidence. Writing it before the evidence exists means writing aspirations, not facts. Write it last.

---

## Evidence You Must Produce

- The complete final evidence packet in `labs/evidence/`, with all 18 artifact files present and containing real content.
- The completed `FINAL_EVIDENCE_PACKET_TEMPLATE.md`, with status and quality ratings for all 18 artifacts.
- The executive summary, completed using `EXECUTIVE_SUMMARY_TEMPLATE.md`, written after all other artifacts are finalized.

---

## Summary

The final evidence packet is the culmination of every module in this capstone. It is not a list of files. It is a coherent, navigable, auditable collection of artifacts that answers the four questions any reviewer will ask: what is the system, what happened, what did you do, and what is the plan. Strong evidence is specific, dated, attributed, and assumption-explicit. Weak evidence is vague, generic, and written without looking at the underlying data. Your job in this module is to assemble what you have already built into a package that stands on its own, and to write an executive summary that accurately reflects it.
