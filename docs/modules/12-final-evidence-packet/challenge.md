# Module 12 Challenges: Final Evidence Packet

---

## Beginner Challenge

Complete the `FINAL_EVIDENCE_PACKET_TEMPLATE.md` evidence table for all 18 artifacts.

For each artifact, record its current status using exactly one of these labels:

- **complete** — the artifact file exists, contains real content based on OpsBridge data, has a date, and has a named owner
- **incomplete** — the artifact file exists but is missing content, missing a date, or missing an owner
- **not-started** — the artifact file does not exist or contains only an unfilled template

Do not self-report "complete" for an artifact you have not verified. Open each file, read the first three lines, confirm it has real content. Then mark it.

After filling in the table, count your totals:

- How many artifacts are complete?
- How many are incomplete?
- How many are not-started?

If any artifact is not-started, return to the relevant module and complete it before proceeding to the intermediate challenge.

---

## Intermediate Challenge

Review your own evidence for quality. For each of the 18 artifacts, rate it using exactly one of these labels:

- **strong** — the artifact is detailed, specific, and evidence-backed. A reader could act on it without asking you for clarification.
- **adequate** — the artifact is present and covers the required topic, but could be more specific. Some fields are vague or missing numerical detail.
- **weak** — the artifact is present but lacks meaningful evidence. It reads like a template with minimal content added.

After rating all 18, write a self-assessment paragraph (150–250 words) that:

1. Identifies which artifacts you rated as strong and explains specifically why (cite one piece of evidence from each strong artifact).
2. Identifies which artifacts you rated as weak and explains what is missing.
3. States what you would do to bring the weakest artifact up to "adequate" quality.

The goal of this exercise is not to have all strong ratings. The goal is to accurately describe what you have. A learner who honestly identifies weak artifacts and explains what is missing demonstrates more professional judgment than one who marks everything "strong" without justification.

---

## Advanced Challenge

Write the executive summary that a real platform_lead would actually read.

Requirements:

- Maximum one page (approximately 400–500 words or a compact table plus three short paragraphs)
- No jargon the reader would not know (avoid terms like "burn rate alert" without defining them briefly)
- Lead with the three most important findings — not the three most recent events, not the three things you are most comfortable explaining, but the three findings that most affect platform risk and reliability right now
- Include specific numbers from your evidence (SLO compliance percentage, incident count, open critical risk count, monthly cost)
- End with three recommended actions, each with a named owner and a target date

After writing the first draft, apply the "so what?" test: read each sentence and ask "so what does this mean for the platform?" If a sentence does not have a clear answer to that question, rewrite it or cut it.

Have a peer read the draft, or put it down and re-read it the next day. Check: does it answer "what should I do and why?" without requiring the reader to open any other artifact?

---

## Stretch Challenge

The platform_lead asks: "If this platform had a SEV-1 tomorrow, would your evidence packet be useful to the next on-call engineer?"

Answer this question specifically, in writing, referencing your actual artifacts. Your answer must address all four of the following:

1. **Runbooks**: Does your evidence packet include runbooks or remediation procedures for the known failure modes? If not, which failure mode from your risk register is most likely to cause a SEV-1, and what would a new on-call engineer need to know to respond?

2. **Incident timeline**: If SYN-INC-001 happened again, could an incoming on-call engineer use your incident timeline artifact to understand what was tried last time and what worked? What specific entries in your timeline would be most useful? What is missing?

3. **Postmortem action items**: Are the action items from the SYN-INC-001 postmortem complete, assigned, and dated? Would a new engineer know which ones are done and which are still open?

4. **What is missing**: Name at least one thing your evidence packet does not contain that would be critical in a real SEV-1. Do not say "nothing is missing." Every evidence packet has gaps. Identifying yours honestly is the exercise.

Your answer should be 300–500 words. Reference specific artifact file names and specific content from those artifacts.
