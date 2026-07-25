# Module 05 — Container and Kubernetes Review

## Learning Objectives

By the end of this module you will be able to:

1. Read a container image inventory and identify images with critical, high, or medium CVEs.
2. Explain the purpose of readiness probes, liveness probes, resource requests, and resource limits in a Kubernetes Deployment.
3. Identify missing probes and missing resource controls in a Kubernetes manifest and explain the operational risk of each gap.
4. Connect a Kubernetes configuration gap to a real incident: explain how the missing readiness probe on `opsbridge-api:v2.1.0` contributed to SYN-INC-001.
5. Explain why an old container image with a critical CVE remaining in a registry is a risk even if that image is not currently deployed.
6. Describe a safe rollout strategy for a Kubernetes Deployment and explain what `RollingUpdate` strategy parameters control.
7. Distinguish between resource requests (scheduling decisions) and resource limits (runtime throttling) and explain the consequences of misconfiguring each.

---

## Plain-English Explanation

A **container image** is a packaged snapshot of an application and everything it needs to run: its code, its runtime, its dependencies, and its configuration. Think of it as a sealed shipping container for software. Every time you deploy a version of your application to Kubernetes, you are telling Kubernetes to run a specific image with a specific tag.

**Why image hygiene matters:** If an image contains a known vulnerability — a bug in a library that attackers can exploit — and that image is running in production, the vulnerability is active in your environment. If an old, vulnerable image is sitting in the container registry without being deployed, the vulnerability is not currently active, but someone could accidentally re-deploy the old image. Old images with critical CVEs should be removed from the registry.

**Kubernetes** is a container orchestration platform. It runs your containers, restarts them when they crash, balances traffic across multiple replicas, and manages rolling updates. Understanding Kubernetes means understanding how it makes decisions about where to run your containers, which containers to send traffic to, and when to restart a container.

The four Kubernetes concepts central to this module are:

**Readiness probe:** A test that Kubernetes runs against your container to determine whether it is ready to receive traffic. If the readiness probe fails, Kubernetes removes the pod from the Service load balancer — no traffic is sent to it. This prevents a starting-up or unhealthy pod from receiving requests it cannot handle. A pod without a readiness probe is treated as always ready, meaning traffic flows to it immediately upon startup, even if it has not finished initializing.

**Liveness probe:** A test that Kubernetes runs against your container to determine whether it is still alive. If the liveness probe fails, Kubernetes restarts the container. This is a self-healing mechanism — if your application gets into a deadlocked or unresponsive state, Kubernetes can detect it and restart the container automatically. A pod without a liveness probe will never be restarted by Kubernetes due to application-level failures.

**Resource requests:** The amount of CPU and memory that Kubernetes reserves for a container when scheduling it onto a node. Requests tell the scheduler "this container needs at least this much." Without requests, the scheduler cannot make informed placement decisions, and containers may be placed on nodes that are already heavily loaded.

**Resource limits:** The maximum amount of CPU and memory a container is allowed to consume. If a container exceeds its memory limit, Kubernetes kills it (OOMKilled). If a container exceeds its CPU limit, Kubernetes throttles it. Without limits, a container with a memory leak or a runaway process can consume all available resources on its node, starving every other container running there.

---

## Why This Matters for SRE Work

**Incident prevention:** SYN-INC-001 was caused in part by the absence of a readiness probe on `opsbridge-api:v2.1.0`. When the new version was deployed, Kubernetes began routing traffic to the new pods immediately — before they had finished initializing. Users received 503 errors during the initialization window. A properly configured readiness probe would have held traffic away from the new pods until they were ready.

**Blast radius control:** Without resource limits, a single misbehaving container can take down an entire Kubernetes node. In the OpsBridge platform, the `opsbridge-reporting` deployment has no resource limits. If the reporting pipeline has a memory leak — for example, loading an unexpectedly large dataset into memory — the reporting pod could consume all available memory on its node, starving the other pods running on that node. If the node hosts the `opsbridge-api` or `opsbridge-frontend` pods, those user-facing services would also be affected.

**Security hygiene:** Image `SYN-IMG-003` (api:v2.0.9) has a critical CVE (CVE-SYNTH-2024-0001) and is no longer deployed but is still present in the registry. If a new team member, an automated rollback, or a misconfigured deployment accidentally uses this image tag, the critical vulnerability becomes active in production. Removing old images with critical CVEs from the registry eliminates this risk entirely.

**Image scanning:** The container registry (`SYN-CR-010`) has image scanning disabled according to `cloud-resources.csv`. This means new images pushed to the registry are not automatically scanned for vulnerabilities. The only vulnerability data available is from manual scans recorded in `container-images.csv`. In a production environment, image scanning should be automatic and should block deployment of images with critical CVEs.

---

## Capstone Context

The OpsBridge container infrastructure consists of:

- `labs/sample-data/container-images.csv` — the container image inventory, listing every image in the registry with its vulnerability scan results
- `labs/sample-data/kubernetes-objects.yaml` — the Kubernetes manifests for the ops-prod namespace, including Deployments, Services, Ingress, and a ConfigMap

**Images in the registry:**

| Image ID | Name | Tag | Critical CVEs | High CVEs | Status |
|---|---|---|---|---|---|
| SYN-IMG-001 | frontend | v1.4.2 | 0 | 1 | Current prod image |
| SYN-IMG-002 | api | v2.1.0 | 0 | 0 | Current prod image |
| SYN-IMG-003 | api | v2.0.9 | 1 | 3 | OLD — do not use; CVE-SYNTH-2024-0001 unpatched |
| SYN-IMG-004 | reporting | v1.0.5 | 0 | 2 | Base image outdated; rescan overdue |
| SYN-IMG-005 | log-ingestion | v1.2.1 | 0 | 0 | Current prod image |
| SYN-IMG-006 | metrics-collector | v1.1.0 | 0 | 1 | Current prod image |

**Deployments in the ops-prod namespace:**

| Deployment | Image | Readiness Probe | Liveness Probe | Resource Requests | Resource Limits |
|---|---|---|---|---|---|
| opsbridge-frontend | frontend:v1.4.2 | Yes (HTTP /health) | Yes (HTTP /healthz) | Yes | Yes |
| opsbridge-api | api:v2.1.0 | Yes (HTTP /api/health) | Yes (HTTP /api/healthz) | Yes | Yes |
| opsbridge-reporting | reporting:v1.0.5 | **MISSING** | **MISSING** | Yes (requests only) | **MISSING** |

The intentional gap in this module is the `opsbridge-reporting` deployment: it has no readiness probe, no liveness probe, and no resource limits. This is the configuration finding you are asked to identify, analyze, and connect to operational risk.

**The SYN-INC-001 connection:**

SYN-INC-001 was a production incident where users experienced 503 errors during the rollout of `api:v2.1.0`. The incident timeline shows that the new API pods began receiving traffic before they finished initializing, because the readiness probe was missing or misconfigured at the time of the rollout. Post-incident, the readiness probe was added to the api Deployment (which is why the current `kubernetes-objects.yaml` shows the probe correctly configured). The reporting deployment was not fixed at the same time, leaving it with the same class of vulnerability.

---

## Mental Model

Think of Kubernetes as a very conscientious building manager for an office building full of tenants (your containers).

**Readiness probe:** Before routing visitors to a new office (sending traffic to a new pod), the building manager knocks on the door and asks "Are you ready for visitors?" If the tenant says no, the building manager does not redirect visitors there. Without a readiness probe, the building manager assumes every new tenant is immediately ready, even if they are still unpacking.

**Liveness probe:** The building manager periodically checks whether each tenant is still functional — still at their desk, able to answer the phone. If a tenant becomes unresponsive (the liveness probe fails), the manager evicts them and brings in a replacement. Without a liveness probe, a catatonic tenant stays in their office forever, occupying the space but doing no work.

**Resource requests:** When a new tenant moves in, they declare how much office space and how many power outlets they need. The building manager uses this to decide whether there is room for them on a given floor (node). Without resource requests, the manager assigns tenants randomly, creating overcrowded floors.

**Resource limits:** The building manager enforces a cap on how much electricity each tenant can draw. If a tenant goes over the limit, their power is cut (CPU throttling) or they are evicted (OOMKill). Without limits, one tenant running a massive server could trip the breaker for the whole floor, taking down every other tenant on that floor.

---

## Beginner Example

**Reading a Kubernetes readiness probe configuration:**

```yaml
readinessProbe:
  httpGet:
    path: /api/health
    port: 8080
  initialDelaySeconds: 15
  periodSeconds: 5
  failureThreshold: 3
```

This tells Kubernetes:
- After a pod starts, wait 15 seconds before the first readiness check (`initialDelaySeconds: 15`).
- Check every 5 seconds thereafter (`periodSeconds: 5`).
- If the check fails 3 times in a row, mark the pod as not-ready (`failureThreshold: 3`).
- The check is an HTTP GET to the container's port 8080 at path `/api/health`.
- A 200-series response code means ready. Anything else means not-ready.

A deployment with no readiness probe would look like this:

```yaml
spec:
  containers:
    - name: reporting
      image: opsbridge-registry.example.test/reporting:v1.0.5
      ports:
        - containerPort: 8090
      # No readinessProbe defined
```

When this pod starts, Kubernetes immediately marks it as ready and routes traffic to it.

---

## Operational Example

At 02:15, `sre_oncall` runs `kubectl get pods -n ops-prod` and sees:

```
NAME                              READY   STATUS    RESTARTS
opsbridge-reporting-7d9f4-kp2x8   0/1     Running   0
```

The `0/1` in the READY column means the pod is running (the container process started) but is not ready (the readiness check has not passed). If there is no readiness probe, Kubernetes would show `1/1` immediately, even if the application is still initializing.

But `opsbridge-reporting` has no readiness probe. So `kubectl get pods` would show `1/1` even if the application is unresponsive. The only way to detect that reporting is misbehaving is through application-level metrics, logs, or user reports — not through Kubernetes's built-in health management.

`sre_oncall` checks the pod's resource usage with `kubectl top pod -n ops-prod` and finds the reporting pod is consuming 1.8 GiB of memory — 14 times its memory request of 128 MiB. Because there is no memory limit, Kubernetes has not intervened. The node is running low on memory. Within minutes, the node evicts lower-priority pods to free memory. Those pods happen to be running on the same node as opsbridge-api replicas.

---

## Common Mistakes

### Mistake 1: Confusing readiness probe failure with liveness probe failure

A readiness probe failure removes the pod from the service load balancer — traffic stops flowing to that pod, but the pod stays running. A liveness probe failure causes Kubernetes to kill and restart the container. Both are health checks, but they have different consequences.

**Prevention:** When analyzing a probe gap, always specify which probe is missing and what the specific consequence is. "No readiness probe" means bad traffic routing. "No liveness probe" means no automatic restart on application hang.

### Mistake 2: Treating the old API image (SYN-IMG-003) as irrelevant because it is not deployed

SYN-IMG-003 (api:v2.0.9) has a critical CVE and is still in the registry. Because it is no longer deployed, it is not an active vulnerability — but the risk is not zero. Registry tags are often used in rollback scripts, CI/CD pipelines, and runbooks. If an automated rollback to `v2.0.9` is triggered, the critical CVE becomes active in production immediately. The finding should be: "Remove SYN-IMG-003 from the registry. Tag-based rollback policies must specify a minimum acceptable version to prevent rollbacks to vulnerable images."

**Prevention:** Distinguish between "deployed" and "in registry." Both states matter. An image in the registry is a potential future deployment.

### Mistake 3: Not connecting the reporting deployment gap to a specific failure scenario

Identifying "opsbridge-reporting has no readiness probe" as a finding is necessary but not sufficient. A strong finding explains what failure scenario the gap enables. The failure scenario is: if the reporting container fails to start correctly (returns a non-2xx response on its health endpoint) and there is no readiness probe, Kubernetes routes traffic to the unhealthy pod. Users or downstream systems that call the reporting service receive errors. Additionally, without a liveness probe, the unhealthy pod is never restarted automatically.

**Prevention:** For every configuration gap, write the failure scenario as a "what happens when" statement. "What happens when opsbridge-reporting fails to start? Without a readiness probe, it will be treated as ready and traffic will be routed to it. Without a liveness probe, it will never be automatically restarted."

### Mistake 4: Treating resource requests as the same as resource limits

Resource requests are used by the Kubernetes scheduler to find a node with sufficient available capacity. Resource limits are enforced by the container runtime at runtime. A pod can have requests without limits (the pod is scheduled appropriately, but has no cap on consumption), limits without requests (unusual and generally not recommended), both (the full safety configuration), or neither (the pod is scheduled arbitrarily and has no runtime cap — the most dangerous configuration).

The reporting deployment has resource requests but no limits. This is a partial configuration — better than neither, but the missing limits mean the pod can consume unbounded resources at runtime.

**Prevention:** Always check for both requests and limits separately. Confirm that both are set in every Deployment. Flag any Deployment where either is absent.

---

## Evidence You Must Produce

For Module 05, produce the following in `labs/evidence/05-container-kubernetes-review/`:

1. `kubernetes-review.md` — Completed Kubernetes review using KUBERNETES_REVIEW_TEMPLATE.md. Must include a row for each Deployment (frontend, api, reporting) with probe and resource configuration assessed for each.
2. `image-vulnerability-findings.md` — A table of all six images from `container-images.csv`, with vulnerability counts and risk assessment. SYN-IMG-003 must be flagged for deletion. SYN-IMG-004 must be flagged for rescan.
3. `gap-analysis.md` — A gap analysis document identifying the opsbridge-reporting configuration gaps (no readiness probe, no liveness probe, no resource limits) and explaining the operational risk of each gap.
4. `syn-inc-001-connection.md` — A brief document (minimum one page) connecting the api readiness probe gap (which existed during SYN-INC-001) to the current reporting deployment gap, and explaining what would have happened in SYN-INC-001 if the readiness probe had been correctly configured.

---

## Summary

Container and Kubernetes review combines two related disciplines: image hygiene (are the right images in the registry, and are they free of critical vulnerabilities?) and configuration hygiene (are the workloads running with the probes and resource controls they need?).

The OpsBridge platform has three deployed workloads. Two are correctly configured: the frontend and the API deployments both have readiness probes, liveness probes, resource requests, and resource limits. The reporting deployment is missing all three safety mechanisms beyond resource requests.

This gap is not theoretical. SYN-INC-001 is the proof that missing readiness probes cause real incidents. The reporting deployment carries the same class of risk today that the API deployment carried before SYN-INC-001 was fixed. The old API image with a critical CVE is in the registry, waiting for a careless rollback to activate it.

Both findings are preventable. The probe and limits can be added to the reporting Deployment in a single pull request. The old image can be deleted from the registry in minutes. The fact that they have not been fixed is a process finding: the post-incident remediation of SYN-INC-001 addressed the API but did not audit other workloads for the same gap.
