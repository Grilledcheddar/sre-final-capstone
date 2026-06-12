# Module 12 Quiz: Final Evidence Packet

Answer all questions. Short-answer questions should be 2–5 sentences. Check your answers against the answer key at the end.

---

**Question 1.** What are the 18 required artifacts in the final evidence packet? (short answer)

---

**Question 2.** What is the difference between evidence that is "present" and evidence that is "strong"? (short answer)

---

**Question 3.** Why should the executive summary be written AFTER all other artifacts are complete?

- a) Because leadership reads it last
- b) Because it should reflect actual evidence, not aspirations
- c) Because it is the easiest artifact to complete
- d) Because templates require it in that order

---

**Question 4.** What does it mean for evidence to be "reproducible"? (short answer)

---

**Question 5.** You are reviewing a postmortem that says: "The team responded quickly and the incident was resolved." What is weak about this statement? (short answer)

---

**Question 6.** Which artifact would be most useful to an on-call engineer joining an incident in progress?

- a) Executive summary
- b) Incident timeline
- c) Cost review
- d) Dependency map

---

**Question 7.** The risk register has 6 entries but none have target dates or owners. What is wrong with this? (short answer)

---

**Question 8.** What is the purpose of stating assumptions in an evidence artifact? (short answer)

---

**Question 9.** True or False: A complete evidence packet with weak content is better than an incomplete packet with strong content.

---

**Question 10.** What should you do if you discover a gap in your evidence during the final review? (short answer)

---

---

# Answer Key

---

**Question 1 — Answer:**

The 18 required artifacts are: (1) service inventory, (2) dependency map, (3) architecture review, (4) cloud review, (5) Kubernetes review, (6) automation review, (7) observability review, (8) SLI/SLO spec, (9) error budget review, (10) incident timeline, (11) status updates, (12) postmortem, (13) security review, (14) risk register, (15) cost review, (16) remediation roadmap, (17) executive summary, (18) interview defense notes.

---

**Question 2 — Answer:**

"Present" means the artifact file exists and contains content — it is not an empty template. "Strong" means the content is specific, dated, attributed to a named owner, and evidence-backed. A strong artifact contains enough detail that a reader could act on it without asking the author for clarification. For example, a present risk register might list risks by name. A strong risk register includes likelihood, impact, score, current controls, owner, and target remediation date for each risk.

---

**Question 3 — Answer: b**

The executive summary must reflect actual evidence, not aspirations. If you write the executive summary before completing the other 17 artifacts, you are writing what you hope or intend the evidence to show, not what it actually shows. A reader who compares the executive summary to the underlying artifacts will find contradictions. Write the executive summary last, pulling numbers and findings directly from the completed artifacts.

---

**Question 4 — Answer:**

Reproducible evidence is evidence that another person could verify independently using the same inputs and methods. For example, an error budget calculation is reproducible if you state the SLO target (99.5%), the window (30 days), the total budget in minutes (216), and the consumed minutes (87). Any reviewer can check the arithmetic. Evidence that says "the error budget is mostly okay" is not reproducible because the reader cannot verify the claim or understand the inputs.

---

**Question 5 — Answer:**

The statement has no timestamps, no specific actions, no identified root cause, and no action items. "Responded quickly" is not a measurable claim — how quickly? Who responded? What did they do? "Was resolved" does not say how, by whom, or at what time. A postmortem that uses this language provides no institutional memory and no learning. The next on-call engineer cannot use it to avoid or respond to a recurrence.

---

**Question 6 — Answer: b (incident timeline)**

The incident timeline is the most operationally useful artifact during an active incident. It records what has already been tried, in what order, with timestamps and actors. An engineer joining mid-incident can read the timeline, understand the current state, and pick up without duplicating work. The executive summary provides a high-level platform view, not current incident state. The cost review and dependency map are useful for preparation and planning, but not for active incident response.

---

**Question 7 — Answer:**

A risk register without target dates or owners is unactionable. Risk entries document known problems, but without an owner, no one is responsible for addressing them. Without a target date, there is no accountability for when remediation should occur. The risks accumulate with no forward progress. The purpose of a risk register is not to record problems — it is to drive remediation. An entry without an owner and a date is not a risk management record; it is a list.

---

**Question 8 — Answer:**

Stating assumptions makes evidence trustworthy and verifiable. Every artifact makes choices about what inputs to use and what to take as given. For example, the error budget calculation assumes a 30-day window and synthetic pricing. If you state that assumption, the reviewer knows the basis of your calculation and can evaluate whether the assumption is appropriate. An unstated assumption that turns out to be incorrect invalidates the evidence without warning. A stated assumption is a known constraint that the reader can accept, question, or substitute.

---

**Question 9 — Answer: False**

A complete evidence packet with weak content is not useful. It creates a false impression of readiness while providing no actionable information. A reviewer reading 18 files full of template headers learns nothing about the platform. Fewer, stronger artifacts are more valuable — they demonstrate that you can actually analyze and document, not just create files. The goal is not to check 18 boxes; it is to produce evidence that would help a real team operate the platform safely.

---

**Question 10 — Answer:**

Document the gap explicitly in the `FINAL_EVIDENCE_PACKET_TEMPLATE.md` tracking table. Mark the artifact as "incomplete" or "missing" and add a note explaining what evidence is absent and why. Do not leave the gap silently blank. A reviewer who finds an empty artifact file with no explanation will not know whether you forgot it, could not complete it, or chose to omit it. Explicit documentation of gaps shows professional judgment: you know what you have, you know what is missing, and you are being transparent about both.
