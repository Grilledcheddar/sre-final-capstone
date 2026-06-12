# Module 05 Lab — Container and Kubernetes Review

## Goal

Review the OpsBridge container image inventory and Kubernetes manifests. Identify the intentional configuration gap in the `opsbridge-reporting` deployment (missing readiness probe and resource limits), flag the old API image with a critical CVE still in the registry, and produce four evidence documents: a Kubernetes review, an image vulnerability findings list, a gap analysis, and an SYN-INC-001 connection document.

---

## Prerequisites

- Module 04 completed and all evidence saved.
- `labs/sample-data/container-images.csv` readable.
- `labs/sample-data/kubernetes-objects.yaml` readable.
- `labs/templates/KUBERNETES_REVIEW_TEMPLATE.md` present and unmodified.
- Python 3.8 or later installed and `tools/capstoneops.py` accessible.

---

## Synthetic Data Notice

All image names, tags, CVE identifiers (CVE-SYNTH-2024-0001), registry hostnames (`opsbridge-registry.example.test`), and Kubernetes object names in this lab are fabricated for learning purposes only. The CVE identifier `CVE-SYNTH-2024-0001` does not correspond to any real vulnerability. The hostnames `opsbridge.example.test` and `api.opsbridge.example.test` are synthetic and do not resolve on the internet.

---

## Step-by-Step Lab

### Step 1 — Read container-images.csv and inventory all images

Open `labs/sample-data/container-images.csv` in read-only mode. Read every row.

For each image, record in your scratch notes:
- Image ID (SYN-IMG-001 through SYN-IMG-006)
- Image name and tag
- Last scan date
- Critical CVE count
- High CVE count
- Medium CVE count
- Status (current prod image, old version, etc.)

Answer the following in your scratch notes before moving to Step 2:

1. How many images have zero critical CVEs?
2. Which image has a critical CVE?
3. Is the image with a critical CVE currently deployed? How do you know?
4. Which image's last scan date is the oldest? How many days ago was that scan?
5. Which image has an outdated base image according to the notes?

### Step 2 — Review kubernetes-objects.yaml and build a deployment configuration table

Open `labs/sample-data/kubernetes-objects.yaml` in read-only mode.

Locate every `kind: Deployment` object in the file. There are three: `opsbridge-frontend`, `opsbridge-api`, and `opsbridge-reporting`.

For each Deployment, build a configuration row in your scratch notes with the following columns:

| Deployment | Image | Readiness Probe | Liveness Probe | CPU Request | Memory Request | CPU Limit | Memory Limit |
|---|---|---|---|---|---|---|---|

Read each Deployment's `spec.template.spec.containers` section carefully. Look for:
- `readinessProbe` — if present, record the HTTP path and port. If absent, write "MISSING."
- `livenessProbe` — same.
- `resources.requests.cpu` and `resources.requests.memory` — if present, record the values. If absent, write "MISSING."
- `resources.limits.cpu` and `resources.limits.memory` — if present, record the values. If absent, write "MISSING."

The YAML comments in `kubernetes-objects.yaml` will confirm your findings for the opsbridge-reporting deployment. Do not rely on the comments alone — read the actual spec to verify what is present and what is absent.

### Step 3 — Identify the opsbridge-reporting configuration gap

From your Step 2 table, the opsbridge-reporting deployment should show:
- Readiness probe: MISSING
- Liveness probe: MISSING
- CPU and memory requests: present (100m CPU, 128Mi memory)
- CPU and memory limits: MISSING

Confirm your table matches these expected values. If any of your findings differ, reread the opsbridge-reporting Deployment spec in `kubernetes-objects.yaml`.

Now write a gap analysis entry for the opsbridge-reporting deployment covering three gaps:

**Gap 1: No readiness probe**

Describe what would happen if opsbridge-reporting starts a new pod and that pod fails to initialize correctly. With no readiness probe, Kubernetes marks the pod as ready immediately and routes traffic to it. The reporting service consumers (downstream services or scheduled jobs that call reporting endpoints) would receive errors during the initialization window.

**Gap 2: No liveness probe**

Describe what would happen if the opsbridge-reporting process enters a deadlocked or hung state after initialization. With no liveness probe, Kubernetes does not know the container is unresponsive. The pod stays running, is shown as `1/1 Ready`, and receives traffic — all of which receives no response or times out.

**Gap 3: No resource limits**

Describe what would happen if the reporting pipeline loads an unexpectedly large dataset and its memory consumption grows beyond 128Mi (its request amount). With no limits, the container runtime does not intervene. The pod consumes as much memory as the node has available. If it reaches the node's total available memory, other pods on the same node are evicted (OOMKilled or rescheduled).

### Step 4 — Flag SYN-IMG-003 for deletion

From your Step 1 image inventory, SYN-IMG-003 (api:v2.0.9) has:
- 1 critical CVE (CVE-SYNTH-2024-0001, unpatched)
- 3 high CVEs
- 8 medium CVEs
- Last scan date: 2026-04-10
- Status: "OLD VERSION — do not use"

Despite the status note, the image remains in the registry (`opsbridge-registry.example.test`).

Write a deletion finding for SYN-IMG-003. Include:
- Why the image must be deleted (not just deprecated or labeled)
- The risk if it is not deleted (automated rollback, misconfigured pipeline, human error could re-deploy it)
- The safe deletion process (confirm the image is not referenced by any running pod, not referenced by any Helm chart or deployment manifest, then delete from registry)
- Whether the current Kubernetes objects in `kubernetes-objects.yaml` reference this image tag (they do not — the api deployment uses `v2.1.0`)

### Step 5 — Flag SYN-IMG-004 for rescan

SYN-IMG-004 (reporting:v1.0.5) has:
- Last scan date: 2026-03-01 (over three months before the review date)
- Notes: "Base image outdated — ubuntu:22.04 has unpatched high vulns; rescan overdue"
- Currently deployed in the opsbridge-reporting Deployment

Write a finding for SYN-IMG-004 stating:
- The last scan date and how many days ago it was (calculate from the review date 2026-06-12)
- Why an outdated base image is a risk (base image vulnerabilities are inherited by every image built on top)
- The recommended action (rescan immediately; if new high or critical CVEs are found, rebuild on a current base image and redeploy)
- The connection to the opsbridge-reporting configuration gap: this image is running in a deployment with no readiness probe and no limits, which compounds the risk if a rebuild is needed urgently

### Step 6 — Fill out the KUBERNETES_REVIEW_TEMPLATE

Copy the template:

```
cp labs/templates/KUBERNETES_REVIEW_TEMPLATE.md labs/evidence/05-container-kubernetes-review/kubernetes-review.md
```

Open the file and fill in all sections:
- One row per Deployment in the configuration table
- Image vulnerability summary referencing your container-images.csv findings
- Gap analysis section with the three opsbridge-reporting gaps
- Risk classification for each gap (readiness probe: HIGH, liveness probe: HIGH, resource limits: HIGH)

### Step 7 — Write the SYN-INC-001 connection document

Create the file `labs/evidence/05-container-kubernetes-review/syn-inc-001-connection.md`.

In this document, explain the connection between:

1. What happened in SYN-INC-001: the api deployment received traffic before its pods finished initializing, causing 503 errors for users during the rollout of api:v2.1.0.
2. Why it happened: a readiness probe was missing or misconfigured, causing Kubernetes to route traffic to the new pods immediately upon startup rather than waiting for them to be healthy.
3. What changed after SYN-INC-001: the readiness probe was added to the opsbridge-api Deployment (as shown in the current `kubernetes-objects.yaml`).
4. What did not change: the opsbridge-reporting Deployment was not reviewed or remediated. It currently has the same class of vulnerability as the api had during SYN-INC-001.
5. What would have happened if the readiness probe had been configured correctly during the v2.1.0 rollout: Kubernetes would have held traffic away from the new pods until the `/api/health` endpoint returned a 200 response. The rollout would have been traffic-transparent from the user's perspective. No 503s would have occurred during initialization.

Minimum length: 400 words. This document is a key portfolio item — it demonstrates that you can connect a configuration review finding to a real incident and explain the remediation chain.

### Step 8 — Run the validation tool

From the repository root, run:

```
python tools/capstoneops.py kubernetes
```

The tool parses `kubernetes-objects.yaml` and reports:
- Deployments found
- Deployments with missing readiness probes
- Deployments with missing liveness probes
- Deployments with missing resource limits

Compare the tool output to your manual findings. The tool should report opsbridge-reporting as deficient in all three categories. Record the exact tool output in your evidence.

---

## Evidence to Save

Create the directory `labs/evidence/05-container-kubernetes-review/` before saving files.

| File | Location | Required |
|---|---|---|
| `kubernetes-review.md` | `labs/evidence/05-container-kubernetes-review/` | Yes |
| `image-vulnerability-findings.md` | `labs/evidence/05-container-kubernetes-review/` | Yes |
| `gap-analysis.md` | `labs/evidence/05-container-kubernetes-review/` | Yes |
| `syn-inc-001-connection.md` | `labs/evidence/05-container-kubernetes-review/` | Yes |

---

## Validation

After completing all steps, run:

```
python tools/capstoneops.py kubernetes
```

Confirm the tool identifies opsbridge-reporting as the deployment with missing probes and limits. If the tool identifies additional gaps you did not find manually, add them to your evidence.

---

## Cleanup

Do not modify `kubernetes-objects.yaml` or `container-images.csv`. If either file is modified, run `git checkout labs/sample-data/` to restore it.

Your evidence in `labs/evidence/05-container-kubernetes-review/` will be referenced in Module 09 (Incident Response Drill), where SYN-INC-001 is examined in detail.

---

## Production Translation

In a real SRE environment, the work you did in this lab maps to:

**Step 1 (image inventory):** Running `kubectl get pods --all-namespaces -o jsonpath='{.items[*].spec.containers[*].image}'` or querying a container registry API to list all images. Comparing the running images against a CVE scan report from a tool like Trivy, Grype, Snyk, or Prisma Cloud Compute.

**Step 2 (Deployment configuration review):** Running `kubectl get deployment -n ops-prod -o yaml` and checking each Deployment for probe and resource configurations. Many teams automate this with admission controllers (OPA/Gatekeeper, Kyverno) that reject Deployments missing required probes or limits at apply time.

**Steps 3–5 (gap analysis and image findings):** Writing findings for a platform health review or a pre-launch readiness assessment. SRE teams at mature organizations conduct these reviews quarterly or before major releases.

**Step 7 (SYN-INC-001 connection):** Writing the "recommendations" section of a post-mortem, where the team describes not just what broke but what other similar gaps exist that have not caused incidents yet. This proactive audit — "what else is running with the same misconfiguration that caused this incident?" — is a standard post-mortem follow-up action.
