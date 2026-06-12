# Capstone Brief: OpsBridge Lab Engagement

## Executive Overview

OpsBridge is a fictional internal operations platform operated by a synthetic company. The platform provides infrastructure visibility, incident management, alerting, and operational reporting for a distributed technical organization. It has been running in production for approximately eighteen months and has accumulated the kinds of operational debt, configuration drift, and deferred remediation that are normal for a platform of its age and scale.

You have been assigned to this platform as a junior SRE. Your engagement is a structured operational assessment: you will read the architecture, inspect the data, investigate the incidents, evaluate the reliability posture, audit the security stance, and produce a complete evidence packet documenting what you found and what you recommend.

This brief describes the engagement in full. Read it before opening any module directory.

---

## Learner Role: Junior SRE, OpsBridge Engagement

You are a junior site reliability engineer who has just joined the platform engineering team. Your manager has asked you to complete a structured assessment of OpsBridge before you begin making changes or taking on-call shifts. The rationale is that you cannot operate a system you do not understand, and the team wants documented evidence that you have done the work of understanding it.

This assessment is your first major deliverable. It will be reviewed by your manager and used to determine your readiness to take on independent responsibilities for the platform.

You have access to:
- The system architecture documentation in this repository
- Synthetic operational data (logs, metrics, alerts, tickets, audit records)
- Synthetic infrastructure artifacts (Terraform configuration, Ansible playbooks, Kubernetes manifests)
- Helper tools for querying the synthetic data
- The reference architecture in `REFERENCE_ARCHITECTURE.md`

You do not have live access to any real system. Everything you work with is synthetic and self-contained within this repository.

Your outputs are the evidence artifacts in the `evidence/` directory. Each artifact should be written as if a senior engineer will read it, question it, and use it to make operational decisions. Do not write for the sake of filling space. Write to inform.

---

## OpsBridge System Description

OpsBridge consists of eight primary services, supporting cloud infrastructure, a Kubernetes cluster, infrastructure automation, and an observability stack.

### Primary Services

**Frontend Web Application (SYN-SVC-001)**
The user-facing dashboard served at `opsbridge.example.test`. Operations engineers use this interface to view system health summaries, investigate active alerts, review recent incidents, and access platform controls. The frontend is a stateless application that calls the API for all data. It has no direct database access. It is served behind a synthetic load balancer in the public network tier.

**API Service (SYN-SVC-002)**
The REST API served at `api.opsbridge.example.test`. All frontend actions go through the API. The API handles authentication, authorization, data retrieval from the database, and routing of control actions to downstream services. It is the most critical single-point dependency in the platform: every other primary service either calls it or is called by it. It runs in the internal network tier behind the load balancer.

**Database (SYN-SVC-003)**
A PostgreSQL-style relational database storing operational state, user records, event history, alert configurations, ticket data, and reporting metadata. It is the persistence layer for the API, the ticketing service, and the reporting pipeline. It runs in the data tier with no direct public network access. It is a synthetic managed database service with automated backups.

**Log Ingestion Service (SYN-SVC-004)**
A structured log collection service that receives log events from all other services via a synthetic message queue. It parses, indexes, and stores logs in a synthetic log store. It also evaluates log-based alert rules. It runs in the internal tier. All services are configured to forward logs to it, but the synthetic data reveals several services with log forwarding misconfigured.

**Metrics Collector (SYN-SVC-005)**
A time-series metrics aggregation service that scrapes metrics endpoints from all services on a configurable interval. It stores metrics in a synthetic time-series database. It feeds the dashboard panels and the alert manager. It runs in the internal tier. The synthetic data shows some services have missing or incomplete metrics instrumentation.

**Alert Manager (SYN-SVC-006)**
The alert evaluation and routing service. It evaluates alert rules against metrics and log data, deduplicates alerts, applies routing rules to determine who gets notified, and records alert events. It integrates with the ticketing service to automatically create incident tickets when critical alerts fire. It runs in the internal tier.

**Ticket Service (SYN-SVC-007)**
The incident, change, and service request management service. Operations engineers use it to track active incidents, manage change records, and process service requests. It is integrated with the alert manager for automatic ticket creation and with the reporting pipeline for weekly summaries. It runs in the internal tier with API access to the database.

**Reporting Pipeline (SYN-SVC-008)**
A scheduled batch processing service that generates weekly operational summaries, monthly availability reports, and on-demand audit reports. It reads from the database and the log store. It writes output to synthetic object storage. It runs in the internal tier. The synthetic data shows this service has had several failed runs in the past month that were not immediately detected.

### Supporting Infrastructure

**Cloud Infrastructure**
OpsBridge runs in a synthetic cloud environment with three availability zones (SYN-ZONE-A, SYN-ZONE-B, SYN-ZONE-C), two virtual private clouds (SYN-VPC-001 for application workloads, SYN-VPC-002 for data workloads), synthetic object storage (SYN-STORE-001), and a synthetic managed database service (SYN-DB-001). Cloud resources are defined in Terraform configuration in the `infra/terraform/` directory.

**Kubernetes Cluster**
The primary services run as containerized workloads in a synthetic Kubernetes cluster with three nodes. Namespaces in use: `ops-prod` (primary services), `ops-monitoring` (observability stack), `ops-infra` (automation and reporting). Kubernetes manifests are in `infra/kubernetes/`. Resource limits are inconsistently set across deployments. Some deployments have no pod disruption budgets. Namespace isolation is incomplete.

**Terraform Automation**
Infrastructure is provisioned using Terraform-style configuration. The `infra/terraform/` directory contains module definitions, variable files, and state references. The synthetic state shows several resources that exist in the cloud but are not reflected in the Terraform state, indicating drift. Some variable files contain references to sensitive values that should be managed via a secrets manager rather than variable files.

**Ansible Automation**
Configuration management and operational tasks are handled via Ansible-style playbooks. The `infra/ansible/` directory contains playbooks, roles, and inventories. Some playbooks lack idempotency guards. Some tasks use hardcoded values that should be parameterized. The inventory includes references to decommissioned hosts that have not been cleaned up.

---

## What a Junior SRE Is Expected to Do

In this capstone, you are expected to:

**Read and understand the system.** Not just know the names of the components, but understand how they connect, what happens when one fails, who depends on whom, and what the user experiences when things go wrong.

**Extract information from operational data.** Logs, metrics, and alerts are not self-explanatory. You are expected to read them carefully, identify patterns, note anomalies, and draw specific, evidence-backed conclusions from them.

**Apply operational frameworks correctly.** SLI and SLO definition, error budget math, incident classification, postmortem structure, security risk classification — these are not conceptual exercises. You are expected to apply them to real data (synthetic, but realistic) and produce outputs that follow the correct format and reasoning.

**Write clearly.** Every artifact you produce will be read by someone who was not present when you did the work. Your writing must be precise, specific, and self-contained. A reader should be able to understand your findings without needing to ask you what you meant.

**Document your reasoning.** When you make a judgment call, explain it. When the data is ambiguous, say so. When you assume something because you could not verify it, mark it as an assumption. This is what distinguishes an engineer who can be trusted with a system from one who cannot.

**Prioritize.** Not every finding is equally important. Part of the job is distinguishing between critical risks that need immediate attention and minor issues that can wait. Your remediation roadmap must reflect this judgment.

**Communicate to different audiences.** The incident timeline is for engineers. The postmortem is for the team. The executive summary is for leadership. The same findings require different levels of detail and different vocabulary depending on who is reading.

---

## How the 14 Modules Build Progressively

The capstone modules are sequenced deliberately. Each module produces outputs that are referenced or built upon in subsequent modules.

**Modules 00-02 (Orientation, Architecture, Dependencies)** establish the foundation. You cannot assess reliability, security, or cost without first knowing what the system is and how it connects. Do not skip these modules even if they feel straightforward.

**Modules 03-06 (Cloud, Kubernetes, Automation, Observability)** are parallel infrastructure reviews. Each reviews a specific operational dimension of the platform. They can be read in any order, but all four must be complete before Module 07, because the observability gaps identified in Module 06 affect the SLO definitions in Module 07.

**Modules 07-08 (SLO Definition, Error Budget Review)** require the service inventory and dependency map from Modules 01-02, and the observability audit from Module 06. Module 08 builds directly on Module 07.

**Modules 09-10 (Incident Triage, Postmortem)** require the dependency map (Module 02) to trace impact, the SLO data (Module 07) to assess reliability impact, and the observability audit (Module 06) to understand what information was and was not available during the incident.

**Module 11 (Security Review)** draws on the cloud review (Module 03), Kubernetes review (Module 04), and automation review (Module 05) for its findings.

**Module 12 (Remediation Roadmap)** synthesizes findings from all prior modules. It cannot be written without all prior modules complete.

**Module 13 (Executive Report)** synthesizes everything. It is the last module and cannot be written without all others complete.

---

## What "Evidence" Means in This Context and Why It Matters

In professional SRE work, decisions and assessments are supported by evidence. An SRE who says "the service is unreliable" without citing specific metrics, incident counts, or error budget data is expressing an opinion. An SRE who says "SYN-SVC-002 consumed 73% of its error budget in the past 28 days, with three P1 incidents contributing 61% of that burn" is stating a finding supported by data.

Evidence in this capstone means:
- Specific data values from the synthetic data files (timestamps, metric values, log lines, ticket IDs, alert counts)
- Specific references to configuration artifacts (Terraform resource names, Kubernetes deployment names, Ansible playbook names)
- Specific service identifiers (SYN-SVC-001 through SYN-SVC-008, SYN-ZONE-A through SYN-ZONE-C)
- Specific reasoning that connects the data to the conclusion

Evidence is not:
- General statements about how systems work in theory
- Assertions without cited data
- Summaries of what you read in the module description
- Paraphrases of the reference architecture

Every finding in your evidence artifacts must be traceable to a specific data point in the synthetic data. If you cannot trace it, you are writing opinion, not evidence.

This matters because the habit of evidence-based communication is one of the most valued skills in the SRE field. It makes you trustworthy. It makes your recommendations actionable. It makes your postmortems useful rather than defensive.

---

## Success Criteria and Grading Rubric

The capstone is assessed on four dimensions. There are no numeric scores. Each dimension is evaluated as Meets Expectations, Developing, or Needs Work.

**Completeness**
Meets Expectations: All 18 evidence artifacts are present, structurally complete, and free of placeholder text. All required sections are present in each document. The validator passes with zero errors.
Developing: Minor gaps in coverage, one or two sections missing from individual artifacts.
Needs Work: Multiple artifacts missing or substantially incomplete. Validator fails on multiple checks.

**Evidence Quality**
Meets Expectations: Findings are consistently tied to specific data points. Service IDs, metric values, timestamps, and ticket IDs are cited throughout. Conclusions follow logically from cited evidence. Assumptions are clearly marked as assumptions.
Developing: Some findings are well-evidenced; others rely on general statements. Evidence citation is inconsistent.
Needs Work: Findings are predominantly general statements. Little or no specific data cited. Conclusions are assertions.

**Reasoning and Judgment**
Meets Expectations: Priority assignments are well-justified. Tradeoffs are identified and explained. Ambiguous findings are handled with documented assumptions. SLO targets reflect genuine reasoning about business impact. Postmortem demonstrates systems thinking.
Developing: Some reasoning is sound; other sections show underdeveloped judgment. Priority assignments are made without clear justification.
Needs Work: Priority assignments appear arbitrary. Little evidence of reasoning about tradeoffs. Postmortem assigns blame rather than identifying system factors.

**Communication**
Meets Expectations: Runbooks are imperative and numbered. Incident timeline uses ISO 8601 timestamps and factual language. Postmortem is blameless. Executive summary is readable by a non-technical audience. Status updates are audience-appropriate.
Developing: Most artifacts meet communication standards; some use informal or inconsistent language.
Needs Work: Multiple artifacts use language inappropriate for their audience. Runbooks are narrative rather than procedural. Executive summary uses technical jargon without explanation.

---

## Synthetic Data Notice

All data in this repository is fictional and created specifically for this learning exercise.

No real company, real system, real product, real person, or real incident is represented or implied. Service identifiers (SYN-SVC-001 through SYN-SVC-008), zone identifiers (SYN-ZONE-A through SYN-ZONE-C), user identifiers (user_alpha, user_beta, etc.), and all hostnames (opsbridge.example.test, api.opsbridge.example.test) are synthetic.

All metric values, log entries, alert histories, incident tickets, and audit records are constructed to be realistic and internally consistent, but they do not represent any real operational data.

All infrastructure configuration, Terraform modules, Ansible playbooks, and Kubernetes manifests are synthetic examples created for educational purposes. They may contain intentional flaws for learning purposes.

Do not use any artifact from this repository as evidence of real operational experience without appropriate context. When presenting this work in an interview or portfolio setting, always describe it as a guided simulation with synthetic data.

---

## Timeline Guidance

The following estimates assume a learner who is completing the capstone after finishing all 15 prerequisite courses and is comfortable with the tools and concepts involved. Learners who need to review prerequisite material will take longer.

| Module | Estimated Hours |
|--------|-----------------|
| 00 Orientation | 1-2 hours |
| 01 Architecture Review | 2-3 hours |
| 02 Dependency Mapping | 2-3 hours |
| 03 Cloud Review | 2-3 hours |
| 04 Kubernetes Review | 2-3 hours |
| 05 Automation Review | 2-3 hours |
| 06 Observability Review | 3-4 hours |
| 07 SLO Definition | 3-4 hours |
| 08 Error Budget Review | 2-3 hours |
| 09 Incident Triage | 2-3 hours |
| 10 Incident Postmortem | 3-4 hours |
| 11 Security Review | 3-4 hours |
| 12 Remediation Roadmap | 3-4 hours |
| 13 Executive Report | 2-3 hours |
| **Total** | **32-46 hours** |

This is work done at a deliberate pace with quality. Rushing through modules to produce evidence artifacts quickly will result in artifacts that fail the quality dimension of the rubric. Take time to read the data carefully, think about what you are seeing, and write clearly.

---

## How to Handle Uncertainty

You will encounter situations in this capstone where you are not certain what the right answer is. This is intentional.

When you are uncertain about a finding:
1. Document what the data shows — the specific values, timestamps, or configuration you observed
2. State what you conclude from it and why
3. Explicitly mark any assumption you are making with the phrase "Assumption:" followed by the assumption
4. State what additional information or access would allow you to verify the assumption
5. Proceed with your assessment based on the documented assumption

When you are uncertain about a priority or classification:
1. State the classification you selected
2. Explain the criteria you applied to reach it
3. Note the factors that made it difficult to classify
4. State whether you erred toward higher or lower severity and why

When you are uncertain whether a finding is a finding at all:
1. Document it as a potential concern
2. Explain what you would need to see to confirm it as a finding
3. Do not simply omit it because you are not certain

Guessing without documentation is the only wrong approach. A clearly-stated uncertainty with a documented assumption is professionally appropriate and often the most honest thing you can write.
