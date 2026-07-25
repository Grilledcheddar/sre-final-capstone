# Module 00 — Capstone Orientation

## Learning Objectives

By the end of this module you will be able to:

1. Explain what the SRE Final Capstone is, what it tests, and how it is graded.
2. Describe the difference between performing work and producing evidence of work.
3. Navigate the repository directory structure without becoming lost or modifying source files.
4. Use the helper tool and validator correctly to confirm your environment is healthy.
5. Create and maintain a personal evidence folder without polluting shared source directories.
6. Describe what a strong final portfolio looks like and what distinguishes it from a weak one.
7. Avoid the most common form of capstone failure: fake confidence backed by incomplete evidence.

---

## Plain-English Explanation

The capstone is the final assessment of this SRE training program. It is not a quiz with a right answer at the bottom of a page. It is a structured simulation of real SRE work. You will be placed inside a fictional operations platform called OpsBridge and asked to do the same kinds of things a real SRE does: read architecture diagrams, map dependencies, review infrastructure, design reliability targets, run an incident drill, audit security posture, and defend your decisions in front of a panel.

Every module gives you:

- A **lesson** that teaches the concept.
- A **lab** that walks you through applying the concept using synthetic data.
- A **challenge** that asks you to go further without hand-holding.
- A **solution** that shows what a strong answer looks like.
- A **quiz** that checks comprehension.
- A **troubleshooting guide** for when things go wrong.
- **Agent notes** that explain how the module was built (useful for future maintainers).

Your job is to complete each module, save your work in a designated evidence folder, and be prepared to explain every decision you made.

---

## Why This Matters for SRE Work

Real SRE work is evidence-based. When a production system fails at 2 a.m., the on-call engineer cannot rely on memory or instinct alone. They rely on:

- Architecture documentation that was written and reviewed in advance.
- Runbooks that were tested before the incident.
- SLOs that were defined collaboratively with product teams.
- Change records that were captured at the time the change was made.
- Dashboards that were configured before anyone needed them.

The capstone trains you to build and maintain that foundation. A learner who finishes all the labs but cannot produce a coherent evidence packet has not completed the capstone in any meaningful sense — they have only practiced clicking through instructions. The evidence you produce is the deliverable.

---

## Capstone Context

You are a junior SRE operating **OpsBridge**, a fictional operations platform used internally by a fictional technology company. OpsBridge runs at:

- Main platform: `opsbridge.example.test`
- API layer: `api.opsbridge.example.test`
- Dashboard: `dashboard.opsbridge.example.test`

OpsBridge is composed of eight synthetic services, identified as `SYN-SVC-001` through `SYN-SVC-008`. The system has one active incident in the scenario (`SYN-INC-001`), one pending change (`SYN-CHANGE-001`), and one identified risk item (`SYN-RISK-001`).

Synthetic users who appear in logs, tickets, and access records:

| Handle | Role |
|---|---|
| `user_alpha` | End user, standard permissions |
| `user_beta` | End user, standard permissions |
| `sre_oncall` | On-call SRE, elevated ops permissions |
| `platform_lead` | Engineering lead, full write permissions |
| `security_reviewer` | Security team, read-only plus audit rights |

None of these users, services, domains, or identifiers are real. All data is synthetic and safe to examine, copy, and reference in your evidence documents.

---

## Mental Model

Think of the capstone as building a dossier on a system you are being handed responsibility for. A new SRE joining a team does not get a verbal briefing and then go on call the next day. They spend weeks reading documentation, running through runbooks, shadowing incidents, and building their own understanding of how the system works and where it is fragile.

The capstone compresses that process into a structured set of modules. Each module is one chapter of the dossier. By the end, your evidence folder should tell the story of OpsBridge: what it is, how it runs, where its risks are, and how you would respond when it breaks.

The mental model for evidence:

```
Claim                    Evidence
─────────────────────────────────────────────────────────
"I reviewed the          → Completed architecture review
 architecture"             template with your name,
                           date, and specific findings

"I mapped dependencies"  → Filled dependency map with
                           actual service IDs and
                           direction arrows noted

"I designed the SLOs"    → SLO design document with
                           named SLIs, target values,
                           error budget math, and
                           rationale
```

A claim without evidence is not a finding. It is a feeling.

---

## Beginner Example

Imagine you are asked: "Did you review the architecture?"

**Weak answer (no evidence):** "Yes, I looked at it. The system has a frontend and a backend and some databases."

**Strong answer (with evidence):** "Yes. I completed the architecture review template on [date]. I identified eight services, four external dependencies, two trust boundaries, and one area of concern: the queue worker (SYN-SVC-006) has no fallback path if the message broker becomes unavailable. That finding is recorded in `labs/evidence/01-architecture-review/findings.md` with references to the architecture diagram sections I used."

The difference is specificity and traceability. A strong answer names things, dates things, cites documents, and points to a file you produced.

---

## Operational Example

In a real post-incident review, you will be asked to provide a timeline. That timeline is only credible if you have:

1. Log timestamps that were captured during the incident.
2. Alert firing times from your monitoring system.
3. Change records that show what was deployed and when.
4. Runbook steps that were executed (and by whom).

If you did not capture those during the incident, the best you can produce is a reconstruction from memory — and reconstructed timelines are notoriously inaccurate. The capstone incident drill in Module 09 will ask you to produce a timeline from synthetic evidence. You will not be able to fake it. Either the evidence is there or it is not.

---

## Common Mistakes

### Mistake 1: Skipping the evidence step

You run the lab, you see the expected output, you move on. You never save the output to your evidence folder. Three modules later, you cannot remember what you found. You have no record. This is the single most common capstone failure.

**Prevention:** After every lab step that produces output, paste that output into your evidence file before you continue. Do not rely on your terminal history.

### Mistake 2: Modifying source files

The sample data in `labs/sample-data/` is read-only reference material. If you edit it, you break the ground truth that the validator uses to check your work. You also make it impossible to restart a module cleanly.

**Prevention:** Never open sample data files in an editor with write intent. Copy relevant excerpts into your evidence documents. Leave the originals untouched.

### Mistake 3: Treating the solution file as a shortcut

The solution file in each module shows what a strong answer looks like. It is not a copy-paste target. If you copy the solution into your evidence folder without working through the lab, you will not be able to explain your findings during the portfolio defense, and you will have learned nothing about how to do this work.

**Prevention:** Complete the lab before reading the solution. Use the solution to calibrate whether your answer is in the right territory, not to replace doing the work.

### Mistake 4: Vague language in evidence documents

Evidence documents that use phrases like "the system looks good," "no major issues," or "everything seems fine" are not useful. They do not tell a reviewer what you looked at, what you found, or what you concluded.

**Prevention:** Every finding in an evidence document should name: what you examined, what you observed, what it means, and what (if anything) should be done about it.

### Mistake 5: Not dating your work

Evidence without timestamps is hard to trust. An architecture review dated six months ago may be outdated. A security finding with no date cannot be placed in a timeline.

**Prevention:** Every evidence document should include the date it was created and the date of the last update.

---

## Evidence You Must Produce

For Module 00, you must produce the following in your `labs/evidence/00-orientation/` folder:

1. `orientation-checklist.md` — A completed copy of the orientation checklist (found in `labs/templates/`) with each item marked complete or blocked, plus a note explaining any blocked items.
2. `environment-notes.md` — A brief (minimum five bullet points) record of your local environment: OS, tooling versions, repo commit hash, date of setup, and any issues encountered during setup.
3. `first-evidence-entry.md` — Your first evidence log entry, written in the format specified in the lab, confirming that you have read and understood this lesson.

---

## Summary

The capstone is not graded on effort. It is graded on evidence. Every module produces artifacts that accumulate into a final portfolio. That portfolio must be coherent, specific, traceable, and honest.

The orientation module exists to establish the habits you need before you touch any technical content:

- Save evidence at every step.
- Never modify source data.
- Use specific language.
- Date everything.
- Complete the work before consulting the solution.

The rest of the capstone builds on these habits. If you internalize them now, the later modules will feel like structured practice. If you skip them, the later modules will feel like a trap — because you will arrive at the portfolio defense with vague memories and no supporting documents.

Read the lab for this module before doing anything else.
