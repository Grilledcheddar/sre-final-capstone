## Module 05 Troubleshooting — Container and Kubernetes Review

---

### Problem 1: Learner concludes "probes are present" without checking all deployments

**Symptom:** KUBERNETES_REVIEW_TEMPLATE.md shows "readiness probe: yes" for all deployments, but the validator or peer review finds a gap.

**Likely Cause:** The learner saw readiness probes in the frontend and api deployments and assumed all deployments have them.

**Inspection Step:** Open kubernetes-objects.yaml and check each Deployment spec separately. Count the number of `readinessProbe:` blocks and compare to the number of deployments.

**Fix:** Check each deployment individually. opsbridge-reporting does not have a readinessProbe block. Update the review to flag this gap with the specific deployment name.

**Prevention:** Use a table in your review: one row per deployment, one column per check (readiness probe, liveness probe, requests, limits). Fill every cell.

---

### Problem 2: Learner ignores the old image in the registry because "it's not deployed"

**Symptom:** container-images.csv shows SYN-IMG-003 with a critical CVE, but the review marks it as "no action needed."

**Likely Cause:** Learner focused only on currently-deployed images and did not consider the registry as an attack or risk surface.

**Inspection Step:** Check container-images.csv for the `notes` column. SYN-IMG-003 says "old version do not use." Cross-reference with vulnerabilities.csv to confirm SYN-VULN-001 (CVSS 9.1 critical).

**Fix:** Flag SYN-IMG-003 as a HIGH risk even though it is not deployed. Recommend deletion from the registry and enabling image scanning on SYN-CR-010.

**Prevention:** Always review ALL images in the registry, not just deployed images. Stale images with known CVEs are a re-deployment risk.

---

### Problem 3: Learner cannot connect the kubernetes review to SYN-INC-001

**Symptom:** The review lists the missing readiness probe on opsbridge-reporting but does not connect it to the known incident.

**Likely Cause:** Learner has not yet completed Module 09 (Incident Response Drill) or has not cross-referenced modules.

**Inspection Step:** Review incidents.csv and read the SYN-INC-001 root cause: "misconfigured deployment without readiness probe." This is the same gap.

**Fix:** Add a cross-reference note to the kubernetes review: "Missing readiness probe on opsbridge-reporting is the same class of vulnerability that caused SYN-INC-001."

**Prevention:** When completing any review module, check if the findings relate to any recorded incidents. The evidence packet tells a coherent story when reviews cross-reference incidents.

---

### Problem 4: Learner does not know how to write a Kubernetes readiness probe

**Symptom:** The review recommends "add readiness probe" but does not specify path, port, timing, or initial delay.

**Likely Cause:** Unfamiliarity with Kubernetes spec format.

**Inspection Step:** Look at the working readiness probe configuration in the opsbridge-frontend or opsbridge-api deployment in kubernetes-objects.yaml as a reference.

**Fix:** For opsbridge-reporting, a minimal readiness probe would be: `httpGet: path: /health, port: 8080, initialDelaySeconds: 10, periodSeconds: 5`. Reference the frontend or api probe format from the YAML.

**Prevention:** Review the working examples in kubernetes-objects.yaml before writing recommendations. Your recommendations should be specific enough for an engineer to implement without asking follow-up questions.

---

### Problem 5: Learner confuses ConfigMap with Secrets

**Symptom:** The review marks the api-config ConfigMap as a security risk because it contains "configuration data."

**Likely Cause:** Confusing ConfigMaps (non-sensitive config) with Secrets (sensitive values).

**Inspection Step:** Read the api-config ConfigMap in kubernetes-objects.yaml. The values are non-sensitive (log level, timeout values, feature flags). Sensitive values (database passwords, API keys) would be stored in Kubernetes Secrets, not ConfigMaps.

**Fix:** Correct the review to note that the ConfigMap contains non-sensitive configuration. Flag the conceptual distinction between ConfigMaps and Secrets. Recommend verifying that Secrets are used for all sensitive values and that they source from SYN-CR-009 (the secret store).

**Prevention:** When reviewing Kubernetes objects, check: does this ConfigMap contain any values that look like passwords, API keys, or tokens? If yes, it should be a Secret. If no, the ConfigMap is appropriate.
