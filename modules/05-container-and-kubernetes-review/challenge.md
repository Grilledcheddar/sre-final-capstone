# Module 05 Challenges — Container and Kubernetes Review

Complete these challenges after finishing the lab. Each challenge builds on the previous one.

---

## Beginner Challenge

**Title:** Write the missing readiness probe and resource limits for opsbridge-reporting

**What to do:**

Based on your reading of `kubernetes-objects.yaml`, the `opsbridge-reporting` deployment is missing a readiness probe, a liveness probe, and resource limits. Your task is to write the YAML that would fix these gaps.

Create the file `labs/evidence/05-container-kubernetes-review/reporting-deployment-fix.yaml`.

Write only the missing YAML sections — not the full Deployment manifest. Structure your fix as three YAML snippets, one per gap:

**Snippet 1:** The `readinessProbe` configuration for the reporting container. The reporting container listens on port 8090. Use an HTTP GET probe against a path of your choice (justify your choice). Set `initialDelaySeconds`, `periodSeconds`, and `failureThreshold` to values appropriate for a batch reporting service (hint: a batch service may take longer to initialize than a web server).

**Snippet 2:** The `livenessProbe` configuration. Use an HTTP GET probe against the same port. The liveness probe should have a longer `initialDelaySeconds` than the readiness probe (why?).

**Snippet 3:** The `resources.limits` section. The existing resource requests are `cpu: "100m"` and `memory: "128Mi"`. Set limits that allow reasonable headroom for the reporting workload. Justify your choices: a limit that is too tight will cause frequent OOMKill events; a limit that is too generous provides insufficient protection against runaway consumption.

Below each snippet, write a one-sentence justification for each value you chose.

**Why this matters:**

Writing the fix is harder than finding the gap. Anyone can identify a missing probe by reading a manifest. The skill of writing a correct, tuned probe configuration — choosing appropriate timeouts, thresholds, and paths — is what distinguishes a senior SRE from a junior one. In production, you would test this configuration in staging before deploying to production.

**Minimum acceptable answer:**

All three snippets present and syntactically correct YAML (indentation consistent with Kubernetes manifest style). Each value has a justification. The readiness probe initialDelaySeconds is at least 20 seconds (appropriate for a batch service). The memory limit is at least 4× the memory request (128Mi) but less than 2Gi (any higher and a memory leak would consume most of a typical node's memory before being caught).

---

## Intermediate Challenge

**Title:** Build a container image lifecycle policy

**What to do:**

The presence of `SYN-IMG-003` (api:v2.0.9) in the registry with a critical CVE is a policy failure, not just a technical one. Someone should have removed it when v2.1.0 was released and validated. Write a container image lifecycle policy that would prevent this situation from recurring.

Create the file `labs/evidence/05-container-kubernetes-review/image-lifecycle-policy.md`.

Your policy must define rules for:

1. **Image retention:** How many versions of each image should be kept in the registry? What is the retention period? (Example: keep the current deployed version plus the previous two versions; delete anything older after 30 days.)
2. **Vulnerability threshold:** What is the maximum acceptable CVE severity for an image before it must be remediated? (Example: no critical CVEs allowed in production images; high CVEs must be remediated within 14 days.)
3. **Scan frequency:** How often must images be re-scanned? What triggers an emergency rescan?
4. **Deletion process:** What steps must be followed before deleting an image from the registry? Who approves the deletion?
5. **Rollback image management:** How should rollback images be handled? (Example: rollback images must meet the same vulnerability threshold as production images.)

For each rule, write:
- The rule statement
- The rationale for the rule
- The exception process (when can the rule be waived and by whom?)

Apply your policy to the current registry state: which images would your policy flag for immediate action?

**Why this matters:**

Image hygiene without a policy is a one-time fix. A policy codifies the standard so that new images are managed consistently, the registry does not accumulate vulnerable old images, and the remediation window for critical CVEs is defined and enforced rather than left to individual judgment.

**Minimum acceptable answer:**

All five policy areas covered. Each rule has a rule statement, rationale, and exception process. The policy is applied to the current registry state: SYN-IMG-003 would be flagged immediately (critical CVE, old version), SYN-IMG-004 would be flagged for rescan, and a retention count would be calculated for each image name.

---

## Advanced Challenge

**Title:** Design a Kubernetes admission control policy for probe and limits enforcement

**What to do:**

The opsbridge-reporting gap (missing probes and limits) should have been caught before the Deployment was applied to the cluster. In Kubernetes, admission controllers can enforce policies at apply time — blocking Deployments that do not meet defined standards.

Create the file `labs/evidence/05-container-kubernetes-review/admission-control-design.md`.

Design (in plain English, not necessarily in OPA or Rego code) an admission control policy that would have blocked the opsbridge-reporting Deployment from being applied to the cluster in its current state.

Your design must specify:

1. **Policy name and scope:** Which Kubernetes namespaces does this policy apply to? Is it cluster-wide or scoped to production namespaces?
2. **Required fields:** What fields must be present in every Deployment spec for the policy to pass? List each required field.
3. **Enforcement mode:** Is this a block (deny at apply time) or an audit (allow but log the violation)? Justify your choice.
4. **Exceptions:** How does a Deployment get an exception to the policy? What is the approval process?
5. **Phased rollout plan:** How would you introduce this policy in an existing cluster without breaking existing Deployments that currently violate the policy? Describe at least three phases.

Then assess: if this policy had been in place when the opsbridge-reporting Deployment was first applied, would it have caught the gap? What would the output have looked like?

**Why this matters:**

Admission control policies are how mature Kubernetes platforms enforce standards at scale. Instead of relying on humans to review every Deployment manifest, the platform enforces the policy automatically. This is the production-grade equivalent of the manual review you did in the lab. Understanding how to design these policies — what they should enforce, at what enforcement level, with what exception process — is a core Kubernetes SRE competency.

**Minimum acceptable answer:**

All five policy design components present. Enforcement mode is justified (audit-then-block phasing is typical and acceptable). The phased rollout plan covers at least three phases: discovery (find existing violations), grace period (audit mode with notifications), enforcement (block mode). The opsbridge-reporting assessment confirms the policy would have caught the gap and describes the specific error message the admission controller would have generated.

---

## Stretch Challenge

**Title:** Write a post-incident remediation breadth check for SYN-INC-001

**What to do:**

After SYN-INC-001, the incident team fixed the readiness probe on the opsbridge-api Deployment. But a critical follow-up step was missed: checking whether the same gap existed in other Deployments in the cluster. This is called a "breadth check" — after fixing a specific instance of a problem, you audit the entire system for other instances of the same class of problem.

Create the file `labs/evidence/05-container-kubernetes-review/syn-inc-001-breadth-check.md`.

Simulate the breadth check that should have been done after SYN-INC-001. Your document must:

1. **Define the check:** What exactly are you looking for? Write a precise technical description of the configuration gap that caused SYN-INC-001 (missing readiness probe on a Deployment that receives live traffic).
2. **Apply the check to all Deployments:** For each Deployment in `kubernetes-objects.yaml`, state whether it passes or fails the breadth check and why.
3. **Prioritize remediation:** Among the Deployments that fail the check, which should be remediated first? Why? Consider: traffic volume, blast radius, service tier.
4. **Write the follow-up action items:** Create three specific, assignable action items that the post-mortem owner (`platform_lead`) should have created after SYN-INC-001. Each action item must have a title, owner, deadline, and success criterion.
5. **Evaluate the process failure:** Why was the breadth check not done after SYN-INC-001? Name at least two systemic reasons (not "the engineer forgot") and describe what process changes would prevent this class of oversight in future incidents.

**Why this matters:**

Post-mortem action items that address only the specific instance of a problem — rather than the class of problem — are among the most common failure modes in SRE post-mortem culture. "Fix the api probe" addresses the specific instance. "Audit all Deployments for missing probes and add a policy to prevent future violations" addresses the class. The ability to think in terms of classes of problems, not just specific instances, is what separates an SRE who stops recurrences from one who just fixes incidents as they happen.

**Minimum acceptable answer:**

All five sections present. The check definition is precise (not vague). All three Deployments are assessed. Prioritization includes a reference to service tier and blast radius from Module 03. Action items are specific: named owner, named deadline, named success criterion. The process failure analysis names at least two systemic causes (for example: post-mortem action item scope was too narrow; no breadth-check step exists in the post-mortem template; resource limits check was also missed, suggesting the post-mortem did not audit all Kubernetes best practices, only the specific cause of the incident).
