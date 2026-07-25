# Module 09 Solutions: Incident Response Drill

Do not read this until you have attempted the lab and all challenges independently.

---

## Reference Incident Timeline

The authoritative timeline for SYN-INC-001. All evidence artifacts and challenge answers must be internally consistent with these timestamps.

| Timestamp (UTC) | Actor | Action | Source |
|-----------------|-------|--------|--------|
| 14:15 | platform_lead | Deploys `opsbridge-api:v2.1.0` to production via CI/CD pipeline | tickets.csv (SYN-CHANGE-001) |
| 14:22 | Alert System | `SYN-SVC-002_HighErrorRate` alert fires; pages `sre_oncall` | incidents.csv |
| 14:23 | SYN-SVC-002 | First 503 errors appear; pods receiving traffic before ready state confirmed | incidents.csv |
| 14:25 | sre_oncall | Acknowledges alert; begins triage | chat-transcript.md |
| 14:26 | user_alpha | Files support ticket: "API returning errors on login and data fetch" | tickets.csv |
| 14:27 | sre_oncall | Confirms 503 error rate at 40%; assigns SEV-2; opens incident SYN-INC-001 | chat-transcript.md |
| 14:30 | sre_oncall | Sends first status update; begins reviewing recent deployments | chat-transcript.md |
| 14:33 | sre_oncall | Identifies `opsbridge-api:v2.1.0` deployment at 14:15 as candidate cause | chat-transcript.md |
| 14:35 | sre_oncall | Escalates to `platform_lead`; shares deployment identifier and error rate | chat-transcript.md |
| 14:37 | platform_lead | Joins incident channel; reviews deployment manifest | chat-transcript.md |
| 14:38 | platform_lead | Identifies missing readiness probe in `opsbridge-api:v2.1.0` manifest | chat-transcript.md |
| 14:40 | sre_oncall, platform_lead | Rollback decision confirmed; `kubectl rollout undo` authorized | chat-transcript.md |
| 14:41 | sre_oncall | Initiates rollback: `kubectl rollout undo deployment/opsbridge-api` | chat-transcript.md |
| 14:45 | sre_oncall | Sends status update: rollback in progress, error rate declining from 40% to 18% | chat-transcript.md |
| 14:46 | SYN-SVC-002 | Rollback completes; `opsbridge-api:v2.0.9` running on all pods | incidents.csv |
| 14:58 | sre_oncall | Error rate returns to baseline (<0.5%); mitigation confirmed | incidents.csv |
| 15:00 | sre_oncall, platform_lead | Root cause analysis begins; confirm readiness probe absence as root cause | chat-transcript.md |
| 15:10 | sre_oncall | Confirms user impact resolved; formally closes SYN-INC-001; schedules postmortem | incidents.csv |
| 15:12 | sre_oncall | Sends incident-closed status update | chat-transcript.md |
| 16:30 | platform_lead | Deploys `opsbridge-api:v2.1.1` with readiness probe fix; no errors observed | tickets.csv (SYN-CHANGE-002) |

---

## Key Metrics for Evidence Artifacts

| Metric | Value | Calculation |
|--------|-------|-------------|
| Incident start | 14:23 UTC | First 503 errors in logs |
| Alert fire time | 14:22 UTC | Alert fired 1 minute before log-confirmed start (alert threshold precedes log confirmation) |
| MTTD (time to detect) | 3 minutes | 14:22 (alert) to 14:25 (acknowledged) |
| Time to mitigation start | 18 minutes | 14:23 to 14:41 (rollback initiated) |
| Time to mitigation complete | 35 minutes | 14:23 to 14:58 (error rate at baseline) |
| MTTR (time to resolution) | 47 minutes | 14:23 to 15:10 (incident closed) |
| Duration of user impact | 47 minutes | 14:23 UTC to 15:10 UTC |
| Error rate at peak | 40% | incidents.csv |
| SLO budget consumed | 18.8 minutes | 47 min × 0.40 error rate |

---

## Beginner Challenge: Reference Status Update

### Technical Version — 14:30 UTC

```
[14:30 UTC] SYN-INC-001 STATUS UPDATE
Severity: SEV-2
Current state: Investigating
Observed: SYN-SVC-002 (api.opsbridge.example.test) returning HTTP 503 to approximately
40% of inbound requests. Error rate confirmed stable at 40% for the past 7 minutes.
Impact: All users of api.opsbridge.example.test affected; roughly 2 in 5 API requests
are failing. One support ticket filed by user_alpha (login and data fetch failures).
Hypothesis: Unknown. Reviewing recent deployments and configuration changes.
Actions in progress: sre_oncall reviewing deployment history for SYN-SVC-002;
checking metrics for dependency health.
Next update: 14:45 UTC or sooner on any significant finding.
```

### Plain-Language Version — 14:30 UTC

```
[14:30 UTC] OpsBridge Service Update
Some users are currently experiencing errors when making requests to the OpsBridge
API. Approximately 40% of requests are failing with a service error. Our on-call
engineer (sre_oncall) is actively investigating the cause and working to restore
full service as quickly as possible. We are aware that this is affecting login and
data access for some users. We will provide another update by 14:45 UTC.
```

**What a weak answer looks like:** A weak answer omits the next-update time, does not specify the error percentage, or writes "we are experiencing issues" without naming the affected service or responder. A weak answer also mixes the two audience versions together into a single update.

---

## Intermediate Challenge: Reference Timeline Analysis

### Detection Gap Analysis

Alert fire time: 14:22 UTC. First confirmed 503 errors: 14:23 UTC. Alert acknowledged: 14:25 UTC.

The alert fired at 14:22 — technically 1 minute before the incident start timestamp of 14:23. This is not a contradiction: alert thresholds are evaluated over rolling windows, and the error rate crossed the threshold during the window that ended at 14:22 even though individual 503 errors are first log-confirmed at 14:23. This is normal and expected.

The meaningful MTTD is the gap between alert fire (14:22) and acknowledgment (14:25): **3 minutes**. This is fast. Most SEV-2 incidents have MTTD of 5–15 minutes. The 3-minute gap reflects that `sre_oncall` was active and responsive when the page arrived.

### Decision Point Analysis

The triage-to-mitigation transition occurred at **14:40 UTC**, when `sre_oncall` and `platform_lead` jointly confirmed the rollback decision. The information that triggered the decision: `platform_lead` had reviewed the `opsbridge-api:v2.1.0` deployment manifest at 14:37–14:38 and confirmed the readiness probe was absent. This gave the team causal confidence to roll back rather than waiting for further investigation.

A weak answer marks the decision point as 14:41 (the rollback initiation) rather than 14:40 (the decision). The decision and the execution are distinct events.

### Resolution Gap Analysis

Mitigation was achieved at **14:58 UTC** (error rate returned to baseline). The incident was formally closed at **15:10 UTC** — a 12-minute gap. This gap exists for two legitimate reasons: first, `sre_oncall` needed to verify that the error rate was stable at baseline, not merely dipping momentarily; second, `user_alpha`'s support ticket needed to be resolved and the user confirmed to be unblocked. Closing an incident immediately when metrics return to baseline, without confirming user impact is resolved, risks a false closure.

---

## Advanced Challenge: Reference Postmortem

### Reference 5 Whys Analysis

**Why 1:** Why did SYN-SVC-002 return 503 errors to 40% of requests starting at 14:23 UTC?
Answer: Newly deployed pods from `opsbridge-api:v2.1.0` were added to the service's load balancer before they were in a ready state. Requests routed to unready pods received 503 responses.

**Why 2:** Why were pods added to the load balancer before they were ready?
Answer: The `opsbridge-api:v2.1.0` deployment manifest did not include a readiness probe. Without a readiness probe, Kubernetes cannot determine when a pod is ready to serve traffic and defaults to marking it ready after the container starts — regardless of application state.

**Why 3:** Why did the `opsbridge-api:v2.1.0` deployment manifest not include a readiness probe?
Answer: The readiness probe was not part of the standard deployment template for this service, and the deployment was not blocked or flagged by the CI/CD pipeline for missing this configuration.

**Why 4:** Why did the CI/CD pipeline not block or flag the deployment for missing readiness probe configuration?
Answer: The deployment pipeline for `opsbridge-api` did not include a validation step that checks for the presence of required Kubernetes deployment fields (including readiness probes) before approving a deployment to production.

**Why 5:** Why did the deployment pipeline not include readiness probe validation?
Answer: No policy or tooling requirement existed that mandated readiness probe presence as a deployment gate. The organization's deployment standards documented the probe as a recommendation, not an enforcement point.

**Root cause (systemic):** The deployment pipeline did not enforce required Kubernetes deployment fields as a precondition to production deployment. The absence of readiness probes was a detectable configuration error that existing tooling could have caught before deployment.

### Reference Action Items

| # | Action Item | Owner | Due | Expected Outcome |
|---|-------------|-------|-----|-----------------|
| 1 | Add `kube-score` or equivalent manifest validation to the `opsbridge-api` CI/CD pipeline. Fail the pipeline if a readiness probe is absent from any deployment targeting production. | platform_lead | 7 days | Prevents deployment of pods without a readiness probe to production; catches this class of configuration error before it reaches users. |
| 2 | Configure automated rollback for SYN-SVC-002: if the 5-minute error rate exceeds 10% within 15 minutes of a new deployment, trigger `kubectl rollout undo` automatically and page `sre_oncall`. | sre_oncall | 14 days | Reduces time-to-mitigation for deployment-caused error spikes; removes the need for a human to make the rollback decision under pressure. |
| 3 | Update the OpsBridge deployment checklist (SYN-CHANGE template) to include an explicit sign-off field: "Readiness probe present and tested: yes/no." The field must be marked yes before change approval is granted. | platform_lead | 5 days | Adds a human checkpoint to catch readiness probe absence even if tooling is not yet in place; provides an audit trail for change approvals. |

### What Distinguishes a Strong Postmortem from a Weak One

**Strong answer:** Root cause is specific and systemic (deployment pipeline lacked readiness probe validation gate). Action items are concrete, assigned, and time-bound. The 5 Whys traces back to a process gap, not an individual's mistake. The timeline is internally consistent with the source data timestamps.

**Weak answer:** Root cause states "the wrong version was deployed" or "someone forgot to add the probe." These are blame statements and not systemic causes. Action items say "be more careful" or "review deployments before pushing" without specifying tooling, ownership, or enforcement. The 5 Whys stops at Why 2 or Why 3 without reaching a systemic cause.

---

## Stretch Challenge: Reference Severity Classification Analysis

### SEV-2 Is the Defensible Classification

The OpsBridge severity framework defines SEV-2 as: significant service degradation affecting many users, with no complete workaround available. SYN-INC-001 meets this definition precisely. 40% of requests failed — a significant degradation — but 60% of requests continued to succeed. The API gateway at `api.opsbridge.example.test` maintained partial availability throughout the incident. Users whose requests happened to route to ready pods experienced no impact. Users whose requests routed to unready pods received 503 errors and could retry.

SEV-1 requires complete service unavailability or a condition equivalent to it. In a 40%-failure scenario, three in five users are unaffected. This is not complete unavailability. Declaring SEV-1 would require paging leadership, issuing a broader incident declaration, and potentially triggering customer-facing SLA notifications — actions that would be disproportionate to the actual impact.

The 47-minute duration does not change the severity classification. Duration affects MTTR metrics and postmortem depth, but severity is assigned based on impact scope at the time of classification (14:27 UTC), not in retrospect. At 14:27, the facts available to `sre_oncall` were: 40% error rate, partial availability confirmed, no evidence of data loss, one support ticket from one user.

### The Case for SEV-1

`api.opsbridge.example.test` is the primary API entry point for all OpsBridge users. The 40% failure rate was not uniformly distributed — if certain API endpoints or certain user segments were exclusively affected, those users experienced complete unavailability even if the aggregate rate was 40%. If the login endpoint or a critical data-fetch path was among the failing requests, users whose first request failed could not access the platform at all (a retry on a failed login still hits the same unready pod under certain load balancer configurations).

Additionally, 40% failure for 47 minutes represents a substantial user experience failure. From a customer trust perspective, a service that fails 2 in 5 requests for nearly an hour may exceed the threshold at which customers lose confidence even if the technical classification is "partial degradation."

### Final Classification Justification

**SEV-2 is correct** based on information available at 14:27 UTC. At that moment, `sre_oncall` knew the error rate was 40%, the service had partial availability, and no evidence of data loss or security impact existed. The SEV-1 threshold requires either complete unavailability or evidence of data loss, security breach, or total service outage — none of which were confirmed at 14:27. Reclassifying to SEV-1 post-hoc, after learning the full impact, would be applying information not available at the time of classification.

The practical consequence: SEV-2 required updates every 15 minutes and escalation to `platform_lead` — both of which occurred. SEV-1 would have additionally required executive notification and a broader customer communication. The SEV-2 classification produced the correct response actions for the actual scope of the incident.

The information that would have changed the classification: if `sre_oncall` had confirmed at 14:27 that the load balancer was routing all requests from certain geographic regions exclusively to unready pods (producing 100% failure for those users), that would support SEV-1. That information was not available at classification time.
