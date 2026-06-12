## Module 05 Quiz — Container and Kubernetes Review

1. What is the purpose of a Kubernetes readiness probe?

   a) To restart an unhealthy pod
   b) To prevent traffic from being routed to a pod that is not yet ready to serve requests
   c) To set resource limits on a container
   d) To scan container images for vulnerabilities

2. What is the difference between resource requests and resource limits in Kubernetes? (short answer)

3. The opsbridge-reporting deployment has no resource limits. What is the worst-case operational consequence of this? (short answer)

4. Which deployment in the OpsBridge kubernetes-objects.yaml is missing a readiness probe AND resource limits? (short answer)

5. A container image (SYN-IMG-003, opsbridge-api:v2.0.9) has a critical CVE and is no longer deployed to production. Why is it still a risk?

   a) It will automatically be deployed on next restart
   b) It remains available in the registry and could be accidentally re-deployed
   c) Critical CVEs self-propagate to other images
   d) It is consuming resources even when not deployed

6. What happened in SYN-INC-001 that makes missing readiness probes a high-priority finding in this review? (short answer)

7. Image scanning is disabled on SYN-CR-010 (the container registry). What is the operational risk of this? (short answer)

8. What is the difference between a readiness probe and a liveness probe in Kubernetes? (short answer)

9. You are reviewing a deployment that has a liveness probe but no readiness probe. What happens when this deployment is first rolled out?

   a) Traffic is sent to the pod immediately on start, even before the application is ready
   b) Kubernetes waits 30 seconds then checks liveness
   c) The deployment fails to start
   d) Image scanning runs before the pod receives traffic

10. What is the correct remediation for SYN-IMG-003 (the old API image with a critical CVE that is no longer deployed)? (short answer)

---

## Answer Key

**1. Answer: b**
A readiness probe controls traffic routing. If the probe fails, Kubernetes removes the pod from the load balancer endpoints until it passes.

**2.** Requests are the minimum guaranteed resources; the scheduler uses this to place pods on nodes with sufficient capacity. Limits are the maximum the container is allowed to consume; a container is throttled (CPU) or killed (memory) if it exceeds its limit.

**3.** Memory exhaustion can OOM-kill other pods on the same node. Without limits, one service's failure mode can cascade to all co-located services. opsbridge-api and opsbridge-frontend share the same node and could be killed by a runaway reporting workload.

**4.** opsbridge-reporting — confirmed in kubernetes-objects.yaml; no readinessProbe or limits blocks are present in that deployment spec.

**5. Answer: b**
The image remains in the registry and can be accidentally referenced in a new deployment or rollback, making the critical CVE available for use in production at any time.

**6.** SYN-INC-001 was caused by a missing readiness probe on opsbridge-api:v2.1.0. Kubernetes routed traffic to pods before they were ready, causing 40% of requests to return 503 for 47 minutes. This is a proven failure mode, not a theoretical one.

**7.** New images pushed to the registry have unknown vulnerability status. The team cannot confirm an image is free of critical vulnerabilities before deploying it, meaning a new critical CVE could be introduced and deployed without detection.

**8.** Readiness probe controls traffic routing — a failing readiness probe removes the pod from load balancer endpoints. Liveness probe controls restart decisions — a failing liveness probe causes Kubernetes to restart the container. Both are health checks but with different consequences on failure.

**9. Answer: a**
Without a readiness probe, Kubernetes assumes the pod is ready as soon as the container starts. Traffic is routed to it immediately, before the application has finished initializing.

**10.** Delete SYN-IMG-003 from the container registry to prevent accidental re-deployment. Enable image scanning on SYN-CR-010 so that future images are assessed for vulnerabilities before they can be pushed to the registry. Consider a policy requiring a clean scan report before any image is eligible for deployment.
