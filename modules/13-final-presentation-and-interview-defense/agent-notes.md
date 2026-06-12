# Module 13 Agent Notes: Final Presentation and Interview Defense

These notes are for curriculum maintainers, instructors, and automated tutoring agents. They describe how to extend this module, what to preserve, and what quality signals to monitor.

---

## How to Expand This Module

**Mock interview script with a human agent playing the interviewer.** Develop a structured 30-minute mock interview script that an instructor or peer can use to run a realistic technical interview against the capstone. The script should include: 5 primary questions (mapped to the 5 STAR questions in the template), 10 follow-up probes (two per primary question, designed to go one level deeper), and 3 "edge of knowledge" questions designed to find where the candidate's understanding ends. Include scoring guidance for the interviewer: what distinguishes a strong answer from an adequate one for each question.

**Video recording prompt.** Add a challenge asking learners to record a 5-minute presentation of their capstone — camera on, screen share showing one or two artifacts, speaking from memory rather than reading. Provide a structure: 30-second introduction (who you are, what the capstone covered), 2-minute walkthrough of one artifact (explain what it shows and why it matters), 1-minute reflection (what you would do differently), 30-second close (what role this experience prepares you for). Watching yourself present is one of the most effective ways to find habits that undermine credibility: filler phrases, apologetic framing, speaking too fast, or failing to make eye contact with the camera.

**Peer review of STAR answers.** Add a structured peer review exercise where learners exchange their completed `INTERVIEW_DEFENSE_TEMPLATE.md` files and score each other's answers on four criteria: specificity (are numbers and service names cited?), time-bounded action (does the Action section name specific steps?), honesty about synthetic nature (stated once, not repeated as disclaimer?), and result quality (does the Result section name a change or outcome, not just "everything was fine?"). Provide a 1–4 scoring rubric for each criterion.

---

## What Not to Change

**The 5 practice questions.** Each maps to a core SRE competency area: incident response (Q1), service prioritization (Q2), SLO operations (Q3), security assessment (Q4), and reflective improvement (Q5). These five areas are the ones most consistently probed in SRE and reliability engineering interviews at mid-level and above. Changing or reducing them would reduce the interview readiness the module provides.

**The "I don't know, but here is how I would investigate" framing.** This is one of the most practically valuable things this module teaches. The framing is explicitly not a cop-out — it is a professional response that demonstrates investigation instincts. Do not soften it to "it is okay to say you need to look something up." The specific language matters: "I don't know, but here is how I would find out" is more credible than "I would need to check on that."

**The honest-about-synthetic-data guidance.** The module's position is clear: state the simulation nature once, then focus on the analytical work. Do not expand this to "you can describe it as real experience" — that is dishonest and will collapse under follow-up questions. Do not restrict it to "always lead with the disclaimer" — that is unnecessarily limiting. The current balance is correct.

---

## Quality Checklist

When reviewing a learner's completed module 13 work, verify the following:

- [ ] All 5 STAR answers are present in `INTERVIEW_DEFENSE_TEMPLATE.md`
- [ ] Each STAR answer references at least one specific artifact name, timestamp, service ID, or data point
- [ ] Each STAR answer is 150–300 words (not shorter, which signals insufficient detail; not longer, which signals difficulty with concision)
- [ ] The verbal summary is present and covers the 4 required elements: what OpsBridge is, what was done, one major finding, one learning
- [ ] At least 2 resume bullets are present and follow the verb + skill + context format
- [ ] The gap acknowledgment section contains 2–3 genuine gaps, not "I have no gaps"
- [ ] No STAR answer contains more than two disclaimer sentences about the synthetic nature of the data
- [ ] The follow-up question answers are present for all 3 hard follow-ups

---

## Future Enhancement Ideas

**30-second elevator pitch drill.** Add a timed exercise: the learner has 30 seconds to explain the entire capstone to someone who just asked "so what did you work on?" The pitch must name the platform, the scope, one finding, and one skill demonstrated. This is harder than the 2-minute summary because it forces even greater prioritization. It also prepares learners for casual networking conversations where 30 seconds is the realistic window before the listener's attention moves on.

**Compensation negotiation prep note.** Add a brief section on how to use the capstone when asked "what is your salary expectation?" The capstone demonstrates specific SRE competencies that map to market-rate skills. A learner who can connect their capstone work to specific job responsibilities (incident response → on-call experience, SLO management → reliability ownership, security review → compliance readiness) has a stronger basis for a salary conversation than one who says "I've been studying."

**LinkedIn post vs. resume vs. cover letter guidance.** The capstone is described differently in each context. A LinkedIn post is conversational and can explain what you learned. A resume bullet is terse and outcome-focused. A cover letter can describe the experience in narrative form, connecting it explicitly to the target role's requirements. Adding a one-page guide with one example for each format would give learners a complete portfolio communication toolkit.
