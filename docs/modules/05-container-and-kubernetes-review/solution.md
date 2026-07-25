## Complete Answer

The reporting deployment (opsbridge-reporting) is missing both a readiness probe and resource limits. This is the primary gap found in kubernetes-objects.yaml. Without a readiness probe, Kubernetes routes traffic to the pod as soon as it starts, before the application is ready to serve requests. Without resource limits, a memory leak or CPU spike in the reporting pipeline could consume all available node resources and starve other services (opsbridge-api, opsbridge-frontend) on the same node.

The old API image v2.0.9 (SYN-IMG-003) has a critical CVE (SYN-VULN-001, CVE-SYNTH-2024-0001, CVSS 9.1) and is no longer deployed but remains in the container registry (SYN-CR-010). Even though it is not running, it is available for accidental re-deployment. Image scanning is disabled on the registry (SYN-CR-010 risk_notes: "image scanning disabled"). This means new images pushed to the registry have unknown vulnerability status.

The correct fix for the reporting deployment: add readiness probe (httpGet /health port 8080), add resource requests (cpu: 100m, memory: 128Mi) and limits (cpu: 500m, memory: 512Mi). The correct fix for the old image: delete SYN-IMG-003 from the registry and enable image scanning on SYN-CR-010.

## Reasoning Path

1. Read kubernetes-objects.yaml — list each deployment and check: readiness probe present?, liveness probe present?, resource requests present?, resource limits present?
2. Run `python tools/capstoneops.py kubernetes` — confirms deployment count and flags gaps
3. Read container-images.csv — cross-reference against deployed images to identify old/vulnerable images still in registry
4. Classify findings by risk: missing probe = HIGH (replays SYN-INC-001 root cause), missing limits = MEDIUM (blast radius risk), old image in registry = HIGH (critical CVE available for accidental re-deployment), image scanning disabled = HIGH (unknown vulnerability status for future images)
5. Produce remediation recommendations with owners and timelines

## Evidence References

- labs/sample-data/kubernetes-objects.yaml — source for deployment, service, ingress, configmap review
- labs/sample-data/container-images.csv — source for image vulnerability status
- labs/sample-data/cloud-resources.csv — SYN-CR-010 (container registry, image scanning disabled)
- labs/sample-data/vulnerabilities.csv — SYN-VULN-001 (critical CVE in v2.0.9), SYN-VULN-003 (high CVE in frontend)

## Common Wrong Approaches

- Noting that readiness probes exist in the YAML without checking WHICH deployments have them (the reporting deployment is the gap)
- Concluding the registry is "secure" because the vulnerable image is not currently deployed (it remains available for accidental re-deployment)
- Recommending "add readiness probe" without specifying the path, port, or timing configuration
- Ignoring image scanning disabled because "it's a flag issue, not a code issue"

## What a Strong Portfolio Answer Looks Like

A strong answer connects the kubernetes review findings back to a past incident: "The missing readiness probe on opsbridge-reporting is the same class of gap that caused SYN-INC-001 — the deployment that triggered a 47-minute SEV-2 incident when opsbridge-api:v2.1.0 was deployed without a readiness probe. Fixing this now is a preventive action based on an incident we already experienced." A strong answer also explains blast radius: "opsbridge-reporting has no resource limits. If a runaway query causes memory exhaustion, it could OOM-kill other pods on the same node including opsbridge-api."
