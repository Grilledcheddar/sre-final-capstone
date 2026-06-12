# Kubernetes Review Template

**Synthetic Data Notice:** All cluster names, namespace names, deployment configurations, resource limits, and example data in this template are fabricated for training purposes only. They do not represent real Kubernetes clusters, real workloads, or real organizations.

---

## Purpose

Provide a structured format for reviewing Kubernetes cluster configuration, deployment health, and rollout risk. This template supports both periodic cluster reviews and incident-specific deployment analysis.

## When to Use This Template

- When reviewing a deployment before or after a rollout (Scenario 03)
- During a quarterly Kubernetes configuration audit
- When diagnosing a production issue related to pod scheduling, probes, or resource limits
- When onboarding a new service to Kubernetes (pre-production readiness check)

## Required Inputs

- Kubernetes Deployment, Service, Ingress, ConfigMap, and Secret object definitions
- Pod status and event log (`kubectl describe pod`, `kubectl get events`)
- Resource utilization metrics (CPU and memory by pod)
- Rollout history (`kubectl rollout history`)
- Current HorizontalPodAutoscaler configuration (if applicable)

## Required Outputs

- Completed deployment review table
- Service and ingress review
- Config and secrets review
- Rollout risk assessment with explicit recommendation
- Prioritized recommendations

## Evidence Required

- `kubectl get all -n <namespace>` output or equivalent YAML
- `kubectl describe deployment <name>` output
- Pod CPU/memory metrics from monitoring
- Application log samples (for health check verification)

## Assumptions

- A "ready" pod is not necessarily healthy — readiness probe configuration determines what "ready" means.
- Resource limits protect the cluster from runaway containers; missing limits are a risk even if current utilization is low.
- Rolling update strategies with `maxUnavailable: 0` prevent downtime during rollout but do not prevent bad versions from reaching users if the readiness probe is absent or misconfigured.

## Risks

- Missing readiness probes allow traffic to reach unready pods.
- Missing liveness probes allow stuck pods to remain running without restart.
- Missing resource limits allow containers to consume unbounded CPU/memory.
- Secrets stored as plaintext in ConfigMaps are a security risk.

## Decision Required

For rollout reviews: **Approve rollout, proceed with caution, or rollback immediately?**  
State your recommendation in the Rollout Risk Assessment section.

## Owner

Assigned SRE (learner). In production, the platform SRE team owns Kubernetes review for production deployments.

## Review Cadence

Per-deployment for rollout reviews; quarterly for full cluster audits.

---

## Review Metadata

| Field | Value |
|---|---|
| Review date | |
| Cluster name | |
| Namespace(s) in scope | |
| Reviewer | |
| Trigger for review | (scheduled audit / incident / pre-release / post-release) |

---

## Section 1: Cluster Summary

| field | value |
|---|---|
| Kubernetes version | |
| Node count | |
| Node pools | |
| Total pod count | |
| Namespaces | |
| CNI plugin | |
| Ingress controller | |
| HPA enabled (yes/no) | |
| RBAC enabled (yes/no) | |

---

## Section 2: Deployment Review Table

For each Deployment in scope, fill one row.

| deployment | namespace | image | replicas_desired | replicas_ready | strategy | max_unavailable | max_surge | readiness_probe | liveness_probe | cpu_request | cpu_limit | mem_request | mem_limit | pdb_configured | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | |

**Probe values:** `yes (httpGet /path port NNN, delay Xs)` or `missing`  
**PDB:** Pod Disruption Budget — yes / no

**Deployment Risk Summary:**  
List any deployments with missing probes, missing limits, or ready/desired mismatch:

---

## Section 3: Service and Ingress Review

| service_name | namespace | type | port | target_port | selector_matches | endpoints_ready | notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Selector Match:** Does the Service selector match the current pod labels? (yes/no — check after every rolling update)

| ingress_name | namespace | host | path | backend_service | tls_enabled | notes |
|---|---|---|---|---|---|---|
| | | | | | | |

---

## Section 4: Config and Secrets Review

| resource_name | type | namespace | key_count | sensitive_keys_in_configmap | mounted_as | notes |
|---|---|---|---|---|---|---|
| | | | | | | |

**Sensitive keys in ConfigMap flag:** Any key in a ConfigMap that appears to hold a password, token, or key should be flagged and moved to a Secret.

**Config/Secrets Risk Summary:**

---

## Section 5: Rollout Risk Assessment

Complete this section when reviewing a specific deployment rollout.

**Deployment under review:**  
**Image version being deployed:**  
**Previous image version:**  
**Rollout strategy:**  
**Rollout start time:**  
**Rollout completion time:**  

**Risk checklist:**

| Check | Result | Notes |
|---|---|---|
| Readiness probe present and configured correctly | yes / no / partial | |
| Liveness probe present | yes / no | |
| Resource limits set | yes / no | |
| Replicas >= 2 for tier-1 services | yes / no | |
| PDB configured | yes / no | |
| Rollout history available for rollback | yes / no | |
| Error rate stable after rollout | yes / no | |
| Latency stable after rollout | yes / no | |

**Rollout recommendation:**  
[ ] Proceed — no issues identified  
[ ] Proceed with caution — monitor for X minutes before declaring stable  
[ ] Rollback immediately — specific issue:  

**Rollback command (if applicable):**  
```
kubectl rollout undo deployment/<name> -n <namespace>
```

**Expected recovery time after rollback:**

---

## Section 6: Recommendations

| priority | recommendation | risk_addressed | effort | owner |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

---

## Final Review Checklist

- [ ] Every Deployment has a row in Section 2
- [ ] Every Deployment has both a readiness probe and a liveness probe documented (or "missing" recorded)
- [ ] Every Deployment has resource requests and limits documented (or "missing" recorded)
- [ ] Service selectors are verified against current pod labels (especially important after a rolling update)
- [ ] No sensitive values are stored in ConfigMaps
- [ ] The rollout risk assessment is completed with an explicit recommendation
- [ ] Rollback command is documented for any in-progress or recent rollout

---

## Example Row (Synthetic Data)

**Deployment Review Table:**

| deployment | namespace | image | replicas_desired | replicas_ready | strategy | max_unavailable | max_surge | readiness_probe | liveness_probe | cpu_request | cpu_limit | mem_request | mem_limit | pdb_configured | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| opsbridge-api | opsbridge-prod | opsbridge-api:v2.1.0 | 4 | 4 | RollingUpdate | 0 | 1 | missing | missing | 250m | 500m | 256Mi | 512Mi | no | Readiness probe removed in v2.1.0 manifest — root cause of SYN-INC-001 |
