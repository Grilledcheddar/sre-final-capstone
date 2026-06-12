# Module 09 Troubleshooting Guide: Incident Response Drill

---

## Problem 1: Timeline Has Gaps Longer Than 10 Minutes Without Explanation

**Symptom:**
The learner's `incident-timeline.md` shows a jump from 14:27 UTC directly to 14:41 UTC with no entries in between. The 14-minute gap covers the period when `sre_oncall` was reviewing deployments and escalating to `platform_lead`, but none of those events are captured.

**Likely Cause:**
The learner read only `incidents.csv` and did not cross-reference `chat-transcript.md` or `tickets.csv`. `incidents.csv` contains high-level milestones but not the investigative steps in between. The full timeline requires synthesizing all three source files.

**Inspection Step:**
Open `labs/sample-data/chat-transcript.md` and scan specifically for messages between 14:27 and 14:41 UTC. Look for lines indicating: deployment review, escalation message to `platform_lead`, `platform_lead` joining, manifest review, and rollback decision. Each of these is a timestamped event that belongs in the timeline.

**Fix:**
Add the following event categories to the gap: `sre_oncall` reviews recent deployments (14:33), `sre_oncall` escalates to `platform_lead` (14:35), `platform_lead` joins channel (14:37), `platform_lead` reviews manifest (14:38), rollback decision confirmed (14:40). Each must have a timestamp, actor, action, and source column filled in.

**Prevention:**
When building an incident timeline, treat each source file as a separate lens. Start with `incidents.csv` for milestones. Then add `chat-transcript.md` entries line by line. Then add `tickets.csv` for change ticket and support ticket events. Gaps in the timeline are almost always gaps in source coverage, not gaps in the actual incident.

---

## Problem 2: Root Cause Identifies the Wrong Level of Cause

**Symptom:**
The learner's postmortem root cause section states: "The root cause is that `opsbridge-api:v2.1.0` was deployed without a readiness probe." This is the immediate cause (the direct technical fact), not the root cause. A reviewer marks the postmortem as incomplete.

**Likely Cause:**
The learner stopped the causal analysis at the first observable fact. The 5 Whys technique requires tracing back from the symptom through multiple layers until a systemic or process-level cause is identified. Most learners stop at Why 2 or Why 3.

**Inspection Step:**
Read the root cause statement and ask: "If we fix only this, could the exact same class of error happen again to a different service?" If the answer is yes, the root cause is not systemic enough. "Readiness probe absent in v2.1.0" is fixable for this one deployment, but if the CI/CD pipeline has no validation gate, the next engineer deploying a different service will make the same error.

**Fix:**
Continue the 5 Whys analysis past the immediate cause. The chain must end at a systemic statement, such as: "The deployment pipeline did not enforce required Kubernetes deployment fields as a precondition to production deployment." This is a process gap that affects all services, not just `opsbridge-api`. The action items should address this systemic cause, not just fix the specific deployment.

**Prevention:**
Test your root cause by asking: "What action item would prevent this from happening to any service, not just this one?" If your root cause leads only to service-specific action items, it is not systemic enough. A systemic root cause leads to pipeline-level, policy-level, or tooling-level action items that protect all services.

---

## Problem 3: Status Updates Are Written With the Wrong Audience in Mind

**Symptom:**
The learner submits a single status update for 14:30 UTC that reads: "Investigating high error rate on opsbridge-api deployment v2.1.0. Reviewing kubelet logs and deployment manifest." This is a partial technical note — it is useful for `sre_oncall` but not for `user_alpha` or stakeholders who need plain-language communication.

**Likely Cause:**
The learner defaulted to writing what they would send in an internal Slack channel, without recognizing that SYN-INC-001 has two distinct audiences that require separate updates at each time point.

**Inspection Step:**
Check whether the learner produced two distinct versions for each of the three status update times (14:30, 14:45, and 15:10). Look for: a technical version with metric values and technical identifiers, and a plain-language version that does not use Kubernetes terminology or service identifiers.

**Fix:**
Produce both versions for each time point. The technical version should include: current error rate, affected service identifier, hypothesis (or "unknown" if no hypothesis yet), actions underway, and next update time. The plain-language version should state: that some users are experiencing errors, that the team is actively working on it, and when the next update will come — using no technical identifiers.

**Prevention:**
Before writing a status update, identify your primary audience for each version. Technical version audience: people with access to dashboards and deployment logs. Plain-language version audience: someone who does not know what Kubernetes is. Write each version from scratch for its audience — do not start with one and edit it into the other, as that usually produces a hybrid that serves neither audience well.

---

## Problem 4: Action Items Are Vague or Unassigned

**Symptom:**
The learner's postmortem action items table reads:

| # | Action Item | Owner | Due | Expected Outcome |
|---|-------------|-------|-----|-----------------|
| 1 | Fix the deployment process | TBD | Soon | Prevent recurrence |
| 2 | Add better monitoring | sre_oncall | When possible | Faster detection |
| 3 | Review the incident with the team | platform_lead | Next week | Learning |

This table will be marked as incomplete. None of the action items are specific enough to act on.

**Likely Cause:**
The learner understands conceptually that action items should prevent recurrence but has not translated that understanding into concrete, testable tasks. "Fix the deployment process" could mean hundreds of different things to different engineers. Without specificity, the action item cannot be completed or verified.

**Inspection Step:**
For each action item, apply the test: could an engineer assigned this task on day one, with no other context, know exactly what to build or change? If not, it is not specific enough. "Fix the deployment process" fails this test. "Add `kube-score` manifest validation to the `opsbridge-api` CI/CD pipeline, blocking deployments where readiness probe is absent" passes this test.

**Fix:**
Rewrite each action item with: a specific technical action (naming tools, pipelines, or configuration targets), a named owner from the scenario (`sre_oncall` or `platform_lead`), a concrete due date (number of days from the incident date), and an expected outcome that is verifiable (e.g., "deployments without readiness probes are rejected by the pipeline before reaching production").

**Prevention:**
Use the following mental test before finalizing any action item: "If I hand this to someone tomorrow, will they know what to build?" If the answer is no, add more specificity. If due date is "soon" or "when possible," replace it with a number. If owner is "TBD," escalate to identify a real owner — an unowned action item is an action item that will not be completed.

---

## Problem 5: Severity Classification Is Justified Without Referencing Available Evidence

**Symptom:**
The learner assigns SEV-2 to SYN-INC-001 in the postmortem but justifies it only with: "It was SEV-2 because it wasn't a complete outage." The Stretch Challenge answer states the same conclusion without addressing the specific criteria, the information available at 14:27 UTC, or why SEV-1 was ruled out.

**Likely Cause:**
The learner knows the correct answer (SEV-2) but has not thought through how `sre_oncall` arrived at that classification in real time, with incomplete information. The severity classification process during an incident is a decision under uncertainty — the justification must reference what was known at the time, not what was learned in retrospect.

**Inspection Step:**
Read the learner's severity justification and check: does it reference the error rate (40%)? Does it reference the partial availability of the service (60% of requests succeeding)? Does it explain what would have been required to classify as SEV-1? Does it reference the timestamp of classification (14:27 UTC) rather than using post-incident knowledge?

**Fix:**
Rewrite the severity justification to answer three questions: (1) What facts were known at the time of classification (14:27 UTC)? (2) How do those facts map to the SEV-2 definition? (3) What is the threshold for SEV-1, and was it met? A strong justification cites specific facts: "At 14:27 UTC, the confirmed facts were: 40% error rate, 60% of requests succeeding, one support ticket, no evidence of data loss or security impact. SEV-2 requires significant degradation affecting many users without complete workaround — the 40% error rate meets this. SEV-1 requires complete unavailability or equivalent impact — the 60% success rate contradicts complete unavailability."

**Prevention:**
When classifying severity, document the evidence contemporaneously in the incident ticket or chat channel. Write: "Assigning SEV-2 based on: 40% error rate, partial availability confirmed, one user report." This documentation turns the real-time classification into a defensible decision that can be reviewed in the postmortem without relying on memory.
