# Module 00 Challenges — Capstone Orientation

Complete these challenges after finishing the lab. Each challenge builds on the previous one. Do not skip to a later challenge before completing the earlier ones.

---

## Beginner Challenge

**Title:** Write an evidence inventory

**What to do:**

Review each of the 13 modules in the `modules/` directory (00 through 13). For each module, write one sentence that predicts what kind of evidence you expect to produce when you complete it. Base your predictions on the module directory name and the lesson you have already read.

Write your predictions in a new file: `labs/evidence/00-orientation/module-evidence-predictions.md`

Format it as a simple numbered list:

```
1. 00-capstone-orientation — Evidence of environment setup and first log entry.
2. 01-system-architecture-review — Evidence of ...
...
```

**Why this matters:**

Before you start a complex body of work, writing down your expectations forces you to think about the scope. When you finish the capstone, you will compare your predictions to the actual evidence you produced. The gaps between prediction and reality are some of the most useful learning data points you will generate.

**Minimum acceptable answer:**

All 14 entries present. At least 10 entries go beyond a single vague word like "findings" and name a specific artifact type (template, timeline, diagram, calculation, etc.).

---

## Intermediate Challenge

**Title:** Write a gap analysis of your current SRE knowledge

**What to do:**

Review the module directory list and the lesson topics listed in each module's lesson file. Write an honest self-assessment of where you currently stand on each topic.

Create `labs/evidence/00-orientation/knowledge-gap-analysis.md` with the following structure:

```markdown
# Knowledge Gap Analysis
Date: YYYY-MM-DD

| Module | Topic | My Current Level | Biggest Knowledge Gap |
|--------|-------|-----------------|----------------------|
| 01 | System architecture review | [Beginner/Intermediate/Advanced] | ... |
| 02 | Environment and repo readiness | ... | ... |
...
```

For "My Current Level," be honest. There is no penalty for saying "Beginner." The penalty is for saying "Advanced" when you are not, because that will become obvious during the portfolio defense.

For "Biggest Knowledge Gap," write one specific thing you do not yet know how to do for that topic. "I don't know what a trust boundary is" is a good answer. "I don't know everything" is not.

**Why this matters:**

Self-assessment is a core SRE skill. Engineers who cannot accurately assess their own knowledge gaps create problems for their teams. They take on tasks they are not ready for, underestimate incident response complexity, and give overconfident estimates. Practicing honest self-assessment is part of the capstone.

**Minimum acceptable answer:**

All module rows present. Level assessments are plausible (not all "Advanced"). Gap descriptions are specific, not generic.

---

## Advanced Challenge

**Title:** Write a capstone execution plan

**What to do:**

Based on your gap analysis and the module list, write a realistic execution plan for completing the capstone. The plan should:

1. List the modules in the order you will complete them (you may reorder them if you have a reason, but you must justify any reordering).
2. Estimate how long each module will take you, in hours, based on your current skill level.
3. Identify which modules you expect to find most difficult and explain why.
4. Identify at least two risks to your execution plan (things that could cause you to fall behind or produce low-quality evidence) and describe how you will mitigate them.

Write this in `labs/evidence/00-orientation/capstone-execution-plan.md`.

**Why this matters:**

SREs manage complex, multi-week projects under operational constraints. The ability to estimate, plan, identify risks, and adjust a plan is a core competency. This challenge asks you to apply that competency to your own learning.

**Minimum acceptable answer:**

All 14 modules listed. Time estimates are specific (hours, not "a while"). At least two modules are identified as high difficulty with reasoning. At least two risks are named with mitigations.

---

## Stretch Challenge

**Title:** Design a personal evidence review protocol

**What to do:**

A real SRE team maintains a review protocol for documentation and runbooks: a checklist that reviewers use to assess whether a document meets minimum quality standards before it is merged or published.

Design your own evidence review protocol for the capstone. This is the checklist you will apply to every evidence document you produce before you consider it complete.

Your protocol must include at least eight criteria. For each criterion, write:

1. The criterion name.
2. What passing looks like.
3. What failing looks like.
4. Why this criterion matters.

Write this in `labs/evidence/00-orientation/evidence-review-protocol.md`.

Apply your protocol to the three evidence documents you already created in the lab (`environment-notes.md`, `orientation-checklist.md`, `first-evidence-entry.md`). Record the results of that review in the same document, under a heading `## Initial Review Results`.

**Why this matters:**

The portfolio defense will include a review of your evidence quality, not just your evidence quantity. Engineers who can define and apply quality standards to their own work are significantly more effective than engineers who rely on others to catch quality issues. Defining your review protocol now, at the start of the capstone, sets the standard you will hold yourself to for the next 13 modules.

**Minimum acceptable answer:**

Eight or more criteria. Each criterion has all four components. Protocol is applied to all three initial evidence documents. Review results are honest (it is acceptable and expected to find at least one thing to improve in the initial documents).
