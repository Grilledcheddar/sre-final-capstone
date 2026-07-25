# Module 12 Troubleshooting: Final Evidence Packet

---

## Problem 1: Missing Observability Review

**Symptom:** `FINAL_EVIDENCE_PACKET_TEMPLATE.md` shows the observability review as missing or incomplete. The validator reports that `labs/evidence/07-observability-review/` is empty or absent.

**Cause:** The observability review artifact was not saved to `labs/evidence/` after completing module 07. The work may have been done in a scratch file or left in the module's working directory without being copied to the evidence folder.

**Fix:**
1. Open `labs/templates/OBSERVABILITY_REVIEW_TEMPLATE.md`.
2. Fill it in using your notes and findings from the module 07 lab. Relevant data includes: log coverage per service, metric coverage per service, alert coverage per service, identified observability gaps, and gap prioritization.
3. Save the completed file to `labs/evidence/07-observability-review/observability_review.md`.
4. Update the entry in `FINAL_EVIDENCE_PACKET_TEMPLATE.md` to reflect the new status.
5. Re-run `python tools/validate_capstone.py` to confirm the gap is closed.

**Prevention:** Save each artifact to its `labs/evidence/` subdirectory immediately after completing the module lab, not after completing all modules. Treat each module completion as a save checkpoint.

---

## Problem 2: Executive Summary Contradicts Incident Data

**Symptom:** The executive summary states "no major incidents this period" or "reliability targets met without exception," but the incident timeline and error budget review reference SYN-INC-001, a SEV-2 incident that consumed 87 minutes of error budget.

**Cause:** The executive summary was written before the author reviewed the incident data. The summary reflects intentions or an earlier state of the evidence, not the actual content of the completed artifacts.

**Fix:**
1. Open `labs/evidence/10-incident-timeline/` and `labs/evidence/09-error-budget-review/` and note the specific incident data: SYN-INC-001, SEV-2, duration 36 minutes, 87 minutes of error budget consumed.
2. Rewrite the affected sections of the executive summary using the actual data. The incidents row in the platform health table should be yellow or red (one SEV-2 this period), not green.
3. Update the key metrics section to reflect the correct incident count and budget consumption figure.
4. Re-read the entire executive summary to verify it is consistent with all 17 other artifacts.

**Prevention:** Write the executive summary last. After completing artifact 17, open each of the 16 preceding artifacts and note one key number or finding from each. Use those findings to draft the summary. If any statement in the summary cannot be traced to a specific artifact, either find the artifact that supports it or remove the statement.

---

## Problem 3: Evidence Table Shows All Artifacts as Complete but Several Are Empty Templates

**Symptom:** `FINAL_EVIDENCE_PACKET_TEMPLATE.md` shows all 18 artifacts as "complete" and "strong," but when you open several of the files, they contain only template headers with no data filled in. The validator may pass because files exist, but content verification fails on spot-check.

**Cause:** The learner interpreted "file exists" as "artifact is complete." Creating a file and saving an empty template to it satisfies a file-existence check but does not satisfy a content check. The self-assessment was done by confirming file presence rather than reading file content.

**Fix:**
1. Open each artifact file and read past the first section header.
2. For any file that contains only headers, column names, or unfilled template fields, mark it as "weak" or "incomplete" in the evidence table.
3. Fill in the missing content using OpsBridge data and your module lab notes.
4. Re-assess quality ratings honestly after filling in content.

**Prevention:** When reviewing artifacts for the evidence table, apply a 30-second content check: open the file, scroll to the first table or data section, confirm that at least one row of real data is present. A service inventory without service rows is empty. A risk register without risk entries is empty. Headers and column names are structure, not content.

---

## Problem 4: Learner Cannot Explain Their Evidence in an Interview

**Symptom:** During interview preparation (module 13), the learner struggles to answer "walk me through one artifact you produced." Answers are vague: "I did a postmortem on an incident" rather than describing specific findings, decisions, or outcomes.

**Cause:** The artifact was written without the author fully understanding what they were doing. The template was filled in mechanically rather than analytically. The learner can produce the document but cannot explain what it means.

**Fix:**
1. For each artifact, open the file and answer three questions in writing:
   - What data did I use to produce this artifact?
   - What decision or finding does this artifact document?
   - What would I do differently if I were producing this for a real production system?
2. Write a brief reflection note (3–5 sentences) alongside each artifact. Save these notes as `reflection.md` in each artifact's subdirectory.
3. Practice answering "walk me through this artifact" using the reflection note as a prompt, then without it.

**Prevention:** As you complete each module lab, write one sentence at the bottom of your lab notes explaining what you learned from the analysis, not just what you produced. The discipline of articulating the learning at the time of production makes later explanation much easier.

---

## Problem 5: Runbook References Commands That Cannot Be Run Without a Live Cluster

**Symptom:** The remediation roadmap or runbook sections of the evidence reference `kubectl` commands, Helm operations, or cloud CLI commands. The learner's production translation section is vague or says "I would run the command" without explaining the expected behavior or output.

**Cause:** The learner is unfamiliar with translating synthetic operational steps to a real environment context. The commands are structurally correct but have not been run, so the learner cannot explain what they would see or how to interpret the output.

**Fix:**
1. Note explicitly in each affected artifact: "These commands are based on the synthetic OpsBridge cluster definition. In a real environment, they would be run against a live cluster with actual namespace and deployment names."
2. For each command, annotate what the expected output indicates. For example: "`kubectl rollout status deployment/opsbridge-api` — exits zero when the rollout completes successfully; a non-zero exit or a stalled progress message indicates a deployment failure and should trigger a rollback."
3. Add a "Production Translation" section to the affected artifacts, as done in module labs, explaining the real-world equivalent of each step.

**Prevention:** In every lab deliverable, include a production translation note. Treat this as a required section, not optional commentary. The note does not need to be long — two to four sentences explaining what would be different in a real environment is sufficient. It demonstrates that you understand the difference between the simulation and production, which is exactly what an interviewer will probe.
