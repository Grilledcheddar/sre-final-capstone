# Incident Chat Transcript — SYN-INC-001
**Channel:** #incidents-prod  
**Date:** 2026-05-22  
**Incident:** API 503 errors — opsbridge-api rolling deployment without readiness probe

> All names, handles, and data in this transcript are synthetic and for learning purposes only.

---

**[14:23 UTC] alertbot**
> CRITICAL ALERT FIRING — `APIHighErrorRate`
> Service: opsbridge-api (SYN-SVC-002)
> Error rate: 41% (threshold: 10%)
> Duration: 2m 0s
> Dashboard: https://dashboard.opsbridge.example.test/d/api-overview
> Runbook: https://wiki.opsbridge.example.test/runbooks/api-high-error-rate
> @sre_oncall paging

---

**[14:25 UTC] sre_oncall**
> Acknowledged. On it. Pulling up the dashboard now.

---

**[14:26 UTC] sre_oncall**
> Error rate is at 41% — seeing a wall of 503s in the logs. Errors started right around 14:23. Checking pod status.
> ```
> kubectl get pods -n ops-prod -l app=opsbridge-api
> ```

---

**[14:27 UTC] sre_oncall**
> Multiple pods showing `0/1 Running` — they're up but not passing readiness. One pod in `CrashLoopBackOff`. This looks like a bad deployment. Checking recent changes.

---

**[14:28 UTC] sre_oncall**
> Confirmed — `SYN-CHANGE-001` was pushed at 14:18 UTC by platform_lead. `api:v2.1.0` rolled out. Looking at the deployment spec now.

---

**[14:29 UTC] sre_oncall**
> Found it. The new deployment manifest has no `readinessProbe` defined. Pods are being added to the load balancer before they're actually ready to serve traffic. That's why we're seeing 503s — traffic is hitting unready pods.

---

**[14:30 UTC] sre_oncall**
> Checking if we can fast-patch or need to roll back. Comparing v2.1.0 diff against v2.0.9 now.

---

**[14:32 UTC] sre_oncall**
> The probe fix isn't trivial to patch inline — the config changes are entangled. Recommending rollback to v2.0.9, then redeploy with a fixed manifest. Going to page platform_lead.
> @platform_lead — need you here ASAP. Bad deployment, recommending rollback.

---

**[14:35 UTC] platform_lead**
> On. What do we have?

---

**[14:35 UTC] sre_oncall**
> SYN-CHANGE-001 deployed api:v2.1.0 at 14:18. New deployment manifest is missing the readinessProbe. Pods are Running but not Ready — they're receiving traffic before they can handle it. 41% error rate, 503s across the board. Frontend is also impacted because it depends on the API.

---

**[14:36 UTC] platform_lead**
> Confirmed — I can reproduce the missing probe in the manifest. My mistake, I pulled from the wrong template. Agree on rollback. What's the rollback target?

---

**[14:37 UTC] sre_oncall**
> v2.0.9 — that's the last stable image. I'll run `kubectl rollout undo`. Confirm?

---

**[14:37 UTC] platform_lead**
> Confirmed. Go ahead with rollback to v2.0.9.

---

**[14:38 UTC] sre_oncall**
> Opening incident SYN-INC-001, creating ticket SYN-TICKET-001. Posting status update to #status-page.

---

**[14:40 UTC] sre_oncall**
> Status update posted. Starting rollback now.
> ```
> kubectl rollout undo deployment/opsbridge-api -n ops-prod
> deployment.apps/opsbridge-api rolled back
> ```

---

**[14:41 UTC] sre_oncall**
> Rollback command accepted. Watching pod restart...

---

**[14:43 UTC] sre_oncall**
> 1/3 pods back to `1/1 Running`. Error rate dropping slightly — still elevated.

---

**[14:47 UTC] sre_oncall**
> 2/3 pods `1/1 Running`. Error rate at 18%. Trending down.

---

**[14:50 UTC] sre_oncall**
> 3/3 pods `1/1 Running`. Error rate at 6%. Still clearing the backlog.

---

**[14:52 UTC] platform_lead**
> I'm going to start preparing the v2.1.1 fix now — readiness probe will be added and tested in staging before we touch prod again. Will update in #platform-deploys.

---

**[14:53 UTC] sre_oncall**
> Good call. Let's get the probe config peer-reviewed too — I'll add that to the postmortem action items.

---

**[14:55 UTC] sre_oncall**
> Error rate at 1.2%. Frontend health check now passing. Users should be seeing requests succeed again.

---

**[14:57 UTC] alertbot**
> INFO: `APIHighErrorRate` alert error rate falling — currently 1.5% (below 10% threshold). Alert will auto-resolve if sustained.

---

**[14:58 UTC] sre_oncall**
> Incident mitigated. API error rate back below 2%. All pods healthy on v2.0.9. Calling this mitigated as of 14:58 UTC.
> Remaining work: root cause confirmed, fix in progress, postmortem to be scheduled.

---

**[15:00 UTC] sre_oncall**
> Posting customer status update:
> > *[15:00 UTC] We have mitigated an issue causing elevated API errors and dashboard unavailability that began at approximately 14:23 UTC. The service has been rolled back to a stable version. We are monitoring for full recovery. A postmortem will follow. Estimated impact: 40% of requests returned errors for approximately 35 minutes.*

---

**[15:05 UTC] alertbot**
> RESOLVED — `APIHighErrorRate`
> Duration: 42 minutes
> Error rate: 0.9% (below threshold for 5 consecutive minutes)

---

**[15:10 UTC] sre_oncall**
> Fully resolved. Error rate at 0.1% — baseline. Closing SYN-INC-001 with resolution at 15:10 UTC.
> Total duration: 47 minutes (14:23–15:10 UTC).
> Mitigation at 14:58 UTC (35 min to mitigate).
> Postmortem to be scheduled within 5 business days per incident policy.
> Action items:
> 1. Add readiness probe to api deployment — platform_lead (due: 2026-05-25)
> 2. Add readiness probe requirement to deployment checklist — platform_lead (due: 2026-05-27)
> 3. Add staging validation gate for probe config — sre_oncall (due: 2026-05-30)
> 4. Review deployment manifest template to prevent recurrence — platform_lead (due: 2026-05-27)

---

**[15:11 UTC] platform_lead**
> Thanks for the fast response. Postmortem invite going out now for 2026-05-24.

---

*End of incident transcript — SYN-INC-001*
