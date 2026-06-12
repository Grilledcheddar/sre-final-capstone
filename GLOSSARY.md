# Glossary of SRE Terms

This glossary defines the key terms used throughout the OpsBridge Lab capstone. Each definition is written in the context of how the term is used in professional SRE practice, not just its dictionary meaning. Understanding these terms operationally is essential for producing high-quality evidence artifacts.

---

## Service

A service is a discrete, independently deployable software component that provides a defined set of capabilities to other components or to end users. In SRE practice, a service is the primary unit of ownership, reliability measurement, and operational responsibility. Each service has a team or role that owns its uptime, its performance, and its observability.

In the OpsBridge system, each of the eight primary components (SYN-SVC-001 through SYN-SVC-008) is a service. A service is distinguished from a library or a utility in that it runs as an independent process with its own lifecycle — it can be deployed, restarted, and scaled independently of other services. Understanding where service boundaries lie is critical because failures, SLOs, and runbooks are almost always scoped to a service.

Operationally, when an alert fires or a ticket is created, the first question is always "which service?". This determines ownership, determines the runbook to follow, and determines the blast radius of a potential incident.

---

## Dependency

A dependency is a relationship between two services where the functioning of one service requires the availability or correct behavior of another. Service A depends on Service B if a failure in Service B degrades or breaks the functionality of Service A.

Dependencies can be synchronous (Service A makes a real-time call to Service B and waits for a response) or asynchronous (Service A writes to a queue that Service B reads from). Synchronous dependencies are typically higher risk because a latency spike or failure in Service B propagates immediately to Service A.

In an SRE context, mapping dependencies is essential for understanding blast radius: if Service B fails, which other services fail with it? The dependency map is also essential for incident triage, because the first step in diagnosing an alert is often to determine whether the failing service is the root cause or whether it is failing because one of its dependencies has failed first.

In OpsBridge, SYN-SVC-002 (the API service) is a central dependency for most other services. Understanding this makes SYN-SVC-002 the highest-priority service for reliability investment.

---

## Critical User Journey

A critical user journey (CUJ) is a specific, end-to-end user action that the platform must perform reliably in order to deliver its core value. It is described from the user's perspective, not the system's perspective.

A CUJ is the unit around which SLIs and SLOs are defined. You do not write an SLO for "the API is up" — you write an SLO for "a user can log in to OpsBridge within two seconds." The first is a technical metric; the second is a user experience. The distinction matters because technical metrics that do not correspond to user experience produce SLOs that do not capture what the user actually needs.

In OpsBridge, the three primary CUJs are: user login (authentication and session establishment), dashboard load (fetching and rendering health data), and alert-to-ticket flow (an alert firing and a corresponding incident ticket appearing in the ticketing system). Each CUJ crosses multiple services, which is what makes the dependency map critical for SLO design.

---

## SLI (Service Level Indicator)

An SLI is a quantitative measurement of a service's behavior that is meaningful to users. It is the thing you measure in order to know whether a CUJ is being served well.

A good SLI has three properties: it is measurable with available telemetry, it is meaningful to users (its value reflects something the user experiences), and it is actionable (changes in its value tell the on-call engineer something useful). Common SLI types include availability (what proportion of requests succeeded), latency (what proportion of requests completed within a time threshold), and error rate (what proportion of requests returned an error).

SLIs are often confused with metrics. All SLIs are metrics, but not all metrics are SLIs. CPU utilization is a metric; it is generally not a good SLI because users do not experience CPU utilization directly. Request success rate at the API gateway is a better SLI because it directly measures whether the user's request succeeded.

In the OpsBridge context, a correctly defined SLI for the API service might be: "the proportion of HTTP requests to SYN-SVC-002 that return a 2xx or 3xx status code within 800 milliseconds." This is specific, measurable, and user-meaningful.

---

## SLO (Service Level Objective)

An SLO is the target value or range for an SLI over a defined time window. It is the commitment the team makes to itself (and implicitly to its users) about how well the service will perform.

An SLO is expressed as: "X% of SLI events will be good events over a rolling Y-day window." For example: "99.5% of login requests will complete successfully within two seconds, measured over a rolling 28-day window."

SLOs are not chosen arbitrarily. They should reflect what users actually need (informed by the CUJ), what the system can realistically achieve (informed by historical performance), and what the cost of improvement would be (informed by engineering judgment). An SLO that is too tight drives unnecessary engineering work and frequent page storms. An SLO that is too loose allows degraded user experience to persist undetected.

SLOs matter operationally because they define the boundary between acceptable performance and a reliability problem that needs attention. When SLO attainment is good, the error budget is healthy, and feature development can proceed. When SLO attainment is failing, the error budget is burning, and reliability work takes priority.

---

## Error Budget

An error budget is the maximum allowable amount of unreliability implied by an SLO. It is derived directly from the SLO target: if the SLO is 99.5% availability over 28 days, the error budget is 0.5% of the events in that window — the allowed failure events.

Error budgets give teams a structured way to reason about reliability investment versus feature velocity. When the error budget is healthy (most of it remains), it is safe to ship changes and accept some risk. When the error budget is nearly exhausted, the team should prioritize reliability work and reduce change risk. When the error budget is exhausted, the team should freeze non-essential changes and focus entirely on reliability.

This framework prevents two failure modes: teams that never ship because they are too afraid of incidents, and teams that ship constantly and break users without accounting for the harm. The error budget is a conversation-ender in the best sense — it replaces opinion with a number.

In practical SRE work, error budget review is a recurring meeting where the team looks at SLO attainment and decides whether feature work should continue or be paused. The output of the error budget review is a recommendation, not just a calculation.

---

## Burn Rate

Burn rate is the rate at which an error budget is being consumed relative to the rate at which it is replenished over the SLO window. A burn rate of 1x means the error budget is being consumed at exactly the pace that it would be exhausted by the end of the window. A burn rate of 2x means it is being consumed twice as fast as sustainable, and the budget will be exhausted halfway through the window if the current rate continues.

Burn rate is more useful than simple percentage consumption for alerting because it is predictive. If the budget is 10% consumed with 20% of the window elapsed, the burn rate is approximately 0.5x — the team is doing better than their target. If the budget is 40% consumed with 20% of the window elapsed, the burn rate is approximately 2x — the team is on track to exhaust the budget halfway through the window, even if the current failure rate looks small in absolute terms.

Fast-burn alerts (typically a burn rate of 10x or more over a short window) are urgent and require immediate paging. Slow-burn alerts (typically a burn rate of 2-5x over a longer window) are important but not urgent, and typically warrant ticket creation and a team discussion.

---

## Incident

An incident is an event or condition that causes or threatens to cause a meaningful degradation in service quality for users. An incident is distinguished from a bug or a performance concern by its urgency and its user impact. Not every error is an incident. An incident requires a coordinated response.

Incidents have a lifecycle: detection (when the problem is first observed), declaration (when the incident response process is formally activated), triage (when the impact is assessed and the response organized), mitigation (when the user impact is reduced or eliminated, even if the root cause is not yet fixed), resolution (when the root cause is addressed and normal operation is restored), and postmortem (when the team learns from the incident to prevent recurrence).

In SRE practice, the declaration step is important because it triggers escalation paths, establishes an incident commander, and creates a structured communication channel. Declaring an incident too late is a common failure mode that allows user impact to grow without coordination. Declaring an incident for minor anomalies wastes engineering attention. Developing judgment about when to declare an incident is a core SRE skill.

---

## Severity

Severity is a classification of an incident based on the magnitude of its user impact. Severity is distinct from priority (which is about response urgency). Severity describes what is happening; priority describes how fast you need to act.

Typical severity levels in operational practice:

- **P1 / Sev1:** Complete or near-complete service outage affecting all or most users. Core CUJs unavailable. Maximum business impact.
- **P2 / Sev2:** Significant degradation affecting a substantial proportion of users, or a complete outage of a secondary function. Core CUJs impaired but not unavailable.
- **P3 / Sev3:** Partial degradation affecting a subset of users or a non-critical function. Core CUJs unaffected.
- **P4 / Sev4:** Minor issue, cosmetic problem, or a degradation with a known workaround. No material user impact.

Severity is determined by observed user impact, not by the opinion of the engineer reporting it. A helpful rubric: ask "how many users are affected?" and "what functions are unavailable?" then apply the classification criteria. Document the reasoning, especially for edge cases.

---

## Priority

Priority is a classification of an incident based on the urgency of response required. In most frameworks, severity and priority are correlated but not identical. A P1 severity incident has P1 priority by definition. A P3 severity incident might be elevated to P2 priority if it is growing, if it affects a high-value customer, or if it has a known workaround that needs to be applied immediately.

Priority determines who is paged, how quickly they must respond, and what escalation timelines apply. In a well-defined incident response process, the priority classification triggers specific response requirements — for example, a P1 incident might require an incident commander to be assigned within five minutes and a status update published within fifteen minutes.

When classifying an incident in the capstone, always state both the severity and the priority and explain the criteria you applied. If they differ, explain why.

---

## Mitigation

Mitigation is the action or set of actions taken during an incident to reduce or eliminate user impact, before the root cause is fully understood or resolved. Mitigation is often a workaround: restarting a service, rolling back a deployment, enabling a feature flag to bypass a broken code path, or redirecting traffic to a healthy region.

Mitigation ends the acute user-facing impact of an incident. It is tracked separately from resolution because the timestamp of mitigation determines the user-visible downtime, while the timestamp of resolution determines the full duration of the incident response. An incident can be mitigated (users are no longer affected) but unresolved (the root cause is still present, and the risk of recurrence is high).

In the context of error budget math, mitigation is when the error budget stops burning for the current incident. This is the timestamp used when calculating SLO attainment impact.

---

## Resolution

Resolution is the state in which the root cause of an incident has been addressed, normal service operation has been confirmed, and the incident response process has been formally closed. Resolution does not mean everything is perfect — it means the incident-causing condition no longer exists, the service is performing within its expected parameters, and the on-call engineer has stood down.

Resolution triggers several post-incident activities: the incident ticket is moved to a resolved state, monitoring is confirmed to show normal behavior, the postmortem is scheduled, and any temporary mitigations are tracked as follow-up items to be replaced with permanent fixes.

A common error is declaring resolution too quickly. Before resolving an incident, confirm: the alerts that fired have cleared, the SLI metrics are within normal ranges, and any manual mitigations applied (such as a forced restart or a traffic redirect) are not masking an underlying problem that will recur.

---

## Postmortem

A postmortem is a structured written analysis of an incident, produced after resolution, with the goal of understanding what happened and preventing recurrence. A good postmortem is blameless, specific, and actionable.

Blameless means the postmortem does not attribute the incident to individual error or negligence. Instead, it examines the system conditions that made the error possible: what process, tool, configuration, or safeguard was missing that would have prevented or mitigated the incident? Blameless postmortems are more useful because they produce action items that actually change system conditions, rather than action items that tell people to be more careful.

Specific means every finding in the postmortem is tied to a concrete observation: a log entry, a metric value, a configuration state, a process step that did not happen. Vague postmortems produce vague action items.

Actionable means the postmortem ends with a list of specific action items, each with an owner role and a due date. A postmortem with no action items, or with action items that are unassignable in practice, is not useful.

---

## Runbook

A runbook is a step-by-step operational procedure document that tells an engineer exactly what to do in a specific situation. It is designed to be executed, not read. A runbook that requires interpretation is a runbook that will be executed incorrectly.

Runbooks are associated with specific alerts or operational tasks. When an alert fires, the on-call engineer should be able to find the associated runbook and execute it without needing to call someone or look something up. A runbook that requires prior knowledge to use has a gap.

Good runbooks include: the trigger condition, the steps to execute in order (imperative, numbered), the expected outcome of each step, what to do if a step fails, the escalation path if the runbook does not resolve the situation, and the rollback procedure if the steps make things worse. See `STYLE_GUIDE.md` for the complete runbook format.

---

## Alert

An alert is an automated notification that a predefined condition has been detected in the system. Alerts are generated by the alert manager (SYN-SVC-006 in OpsBridge) when metric or log data crosses a configured threshold.

Alerts are not incidents. An alert is a signal; an incident is the human response to that signal (or to multiple signals). A single alert may or may not represent a real problem — alerts can be too sensitive (firing when everything is fine, causing alert fatigue) or too insensitive (not firing when something is wrong, causing silent failures).

In SRE practice, alerts are evaluated against three criteria: Is the alert actionable? (Is there something the on-call engineer should do in response?) Is the alert specific? (Does the alert tell the engineer which service, which condition, and what to do?) Is the alert appropriately sensitive? (Does it fire when it should and not fire when it should not?) A well-tuned alert system has most alerts linked to runbooks, with low false-positive rates and minimal alert fatigue.

---

## Dashboard

A dashboard is a visual display of operational metrics, organized to support a specific monitoring use case. In SRE practice, dashboards serve different audiences: an on-call dashboard helps engineers diagnose problems quickly; an SLO dashboard helps teams track reliability performance over time; an executive dashboard helps leadership understand operational health in business terms.

A good dashboard shows the right information for its audience at the right level of detail. A dashboard that shows every metric for every service to every audience is a dashboard no one can use. Designing effective dashboards requires understanding what questions the audience is trying to answer and what decisions they need to make.

In the observability review module, you will audit the OpsBridge dashboards to determine whether the right information is available, whether gaps in dashboard coverage correspond to gaps in alerting or runbook coverage, and whether dashboards reflect the CUJs that SLOs are built around.

---

## Telemetry

Telemetry is the collection of operational data emitted by a running system: logs, metrics, traces, and events. Telemetry is what makes a system observable — without telemetry, engineers cannot know what the system is doing, whether it is healthy, or what happened during an incident.

In SRE practice, telemetry is evaluated on three dimensions: coverage (is every service and every critical code path emitting useful telemetry?), quality (is the telemetry accurate, timely, and structured in a useful format?), and accessibility (can engineers find and query the telemetry they need quickly, including during an incident?).

Gaps in telemetry coverage are findings in the observability review. Missing metrics for a service mean that SLOs for that service cannot be measured. Missing logs for a code path mean that incidents involving that path will be harder to diagnose. The observability review module asks you to identify and prioritize these gaps.

---

## Audit Log

An audit log is a tamper-evident, chronological record of who did what to which resource and when. In SRE and security contexts, audit logs are used to investigate suspicious activity, verify that changes followed authorized procedures, and reconstruct the sequence of actions that led to an incident.

Audit logs must be: complete (every significant action recorded), accurate (timestamps and actor identities are reliable), tamper-resistant (entries cannot be modified or deleted without detection), and retained long enough to support investigation (typically 90 days to one year, depending on regulatory requirements).

In the OpsBridge security review, you will examine the synthetic audit log to identify whether significant actions (access to sensitive data, changes to alert configurations, administrative API calls) are being recorded, and whether the retention and access controls are appropriate.

---

## Vulnerability

A vulnerability is a weakness in a system, process, or control that could be exploited to cause harm. In the context of SRE security review, vulnerabilities are typically: software vulnerabilities (known security flaws in software packages or libraries), configuration vulnerabilities (settings that expose more access or data than intended), authentication vulnerabilities (weak or absent authentication on sensitive endpoints), or operational vulnerabilities (processes that create exposure, such as storing secrets in environment variables or logging sensitive data).

Vulnerabilities are distinguished from risks: a vulnerability is a weakness; a risk is the likelihood and impact of that weakness being exploited. A vulnerability with no realistic exploitation path has low risk. A vulnerability that is easily exploited and has high impact has high risk. The security review produces both a list of vulnerabilities and a risk classification for each.

---

## Risk

Risk is the combination of the likelihood that a vulnerability or failure condition will be exploited or realized, and the impact if it is. Risk classification is a judgment: it requires estimating both dimensions in the context of the specific system, its users, and its operational environment.

In operational risk management, risks are typically classified on a matrix of likelihood (low, medium, high) and impact (low, medium, high), yielding an overall risk rating. A risk that is high-likelihood and high-impact is critical. A risk that is low-likelihood and low-impact is informational.

The risk register in the capstone asks you to apply this classification to all significant findings across all modules. Good risk classification requires explaining both the likelihood assessment and the impact assessment, not just stating the overall rating.

---

## Control

A control is a safeguard, process, or technical measure that reduces the likelihood or impact of a risk. In security, controls are classified as preventive (stopping the threat from occurring), detective (identifying when the threat has occurred), or corrective (reducing impact after the threat has occurred).

In the remediation roadmap, controls are what you recommend to address identified risks. A good control recommendation includes what the control does, why it reduces the specific risk it addresses, how it would be implemented, and what residual risk remains after the control is in place.

Not all risks require new controls. Sometimes an existing control is misconfigured or underutilized. Identifying that an existing control is not working is as valuable as recommending a new one.

---

## Cloud Resource

A cloud resource is any managed infrastructure element provisioned in a cloud environment: compute instances, load balancers, databases, storage buckets, virtual networks, IAM roles, and so on. In SRE practice, cloud resources are typically provisioned through infrastructure-as-code tooling (Terraform) and tracked in a central state.

Cloud resources have operational implications beyond their technical function: they incur cost, they have quota limits, they exist within zone and region boundaries that affect availability, and they must be managed through access controls that can represent security risks if misconfigured.

In the cloud review module, you will examine the synthetic cloud resources of OpsBridge for zone distribution (are resources spread across availability zones for resilience?), cost efficiency (are any resources significantly oversized or wasteful?), and change control hygiene (are changes to cloud resources going through a review process?).

---

## Container

A container is a lightweight, isolated execution environment that packages an application and its dependencies into a portable, reproducible unit. Containers share the host operating system kernel but are isolated from each other through namespace and cgroup mechanisms.

In SRE practice, containers are the most common unit of application deployment in modern platforms. The operational implications of containers include: image hygiene (are base images current and free of known vulnerabilities?), resource configuration (are CPU and memory limits set to prevent one container from starving others?), runtime security (are containers running with unnecessary privileges?), and logging (are containers configured to emit structured logs that the log ingestion service can process?).

In the Kubernetes review module, you will inspect the OpsBridge container configurations for these operational risks.

---

## Kubernetes Deployment

A Kubernetes Deployment is a resource type that manages a set of identical pod replicas and ensures that the desired number of replicas are running. In SRE practice, deployments are the most common way to run services in a Kubernetes cluster.

Operational properties of deployments that matter for reliability include: replica count (how many copies of the service are running, and can the service absorb a node failure?), resource limits and requests (what CPU and memory has the pod been allocated, and what is it limited to?), pod disruption budgets (what is the minimum number of pods that must remain available during cluster maintenance?), rollout strategy (rolling update or recreate, and what is the maximum surge and unavailability during a rollout?), and readiness and liveness probes (how does Kubernetes know whether a pod is healthy and ready to receive traffic?).

In the Kubernetes review module, you will examine OpsBridge deployments for gaps in these configurations.

---

## Terraform Plan

A Terraform plan is the output of `terraform plan`, which compares the desired infrastructure state described in Terraform configuration files to the actual state recorded in the Terraform state file and the actual cloud resources. The plan shows what Terraform would do if `terraform apply` were run: what resources would be created, modified, or destroyed.

In SRE and platform engineering practice, reviewing the Terraform plan before applying is a critical change control step. A plan that shows unexpected resource destruction is a change that needs to be understood before applying. A plan that shows a large number of modifications may indicate configuration drift that accumulated over time.

In the automation review module, you will examine the synthetic Terraform artifacts for signs of drift (resources that exist in the cloud but are not in the state), unsafe variable handling (secrets in variable files), and module composition risks.

---

## Ansible Run

An Ansible run is the execution of one or more Ansible playbooks against a set of hosts defined in an inventory. Ansible applies configuration changes, runs commands, and manages software state on target hosts in a procedural, sequential manner.

Key operational properties of Ansible playbooks include: idempotency (can the playbook be run multiple times without causing errors or unintended side effects?), error handling (does the playbook fail safely when something goes wrong, or does it continue and leave hosts in a partially-configured state?), variable handling (are sensitive values handled securely, or are they hardcoded in playbook files?), and inventory hygiene (does the inventory reflect the current state of the host environment, or does it reference decommissioned hosts?).

---

## Change Record

A change record is a formal record of a planned or completed modification to a system's configuration, infrastructure, or application code. Change records typically include: what was changed, why, who authorized it, who made it, when it was made, what the expected impact is, what the rollback plan is, and whether post-change validation was performed.

In operations practice, change records serve two purposes: they enable safe change management (by requiring review before high-risk changes are applied) and they support incident investigation (by providing a record of what changed and when, which is often the first thing examined when an incident begins).

In the OpsBridge synthetic data, change records are found in the ticketing system as change tickets. You will review these during the cloud review and automation review modules to assess change control hygiene.

---

## Rollback

A rollback is the process of reverting a system to a known-good prior state after a change causes problems. Rollback may involve deploying a previous container image, applying a previous Terraform state, running an Ansible playbook that restores prior configuration, or restoring a database backup.

In SRE practice, rollback capability is a critical reliability safeguard. Services and deployments should be designed with rollback in mind: changes should be small, incremental, and reversible. A change that cannot be rolled back is a change that carries significantly higher risk.

Runbooks for critical services should include a rollback procedure. The absence of a rollback procedure is a finding in both the automation review and the Kubernetes review modules.

---

## Validation

Validation is the process of confirming that a system, configuration, or artifact meets its defined requirements. In the capstone, validation has two meanings: the automated validation performed by `validate_capstone.py` (which checks that evidence artifacts are structurally complete), and the operational validation performed after a change (which confirms that the change had the intended effect and did not introduce new problems).

Operational validation after a change includes: checking that the service is healthy (via health endpoints or dashboards), checking that error rates and latency have not increased, and checking that alerts are not firing. Validation is not optional — it is what separates a completed change from an unknown change.

---

## Toil

Toil is operational work that is manual, repetitive, automatable, tactical (not producing lasting value), and scales linearly with service growth. The concept was developed at Google to identify work that should be automated to free engineers for higher-value activities.

Examples of toil in an operations context: manually restarting a service that crashes on a predictable schedule, manually reviewing log files that could be analyzed automatically, manually resizing infrastructure when load increases, responding to alerts that consistently resolve without action (often called flapping alerts).

Toil is not all bad work — some operational tasks are necessary and cannot be automated. Toil is specifically the subset of necessary work that is a candidate for elimination through automation. Identifying toil is part of the observability review and the automation review modules, because toil is often a symptom of missing automation or misconfigured alert thresholds.

---

## Cost Driver

A cost driver is a resource, service, or behavior that contributes significantly to the overall cloud infrastructure cost. In the cost review module, you will examine the synthetic cloud cost data to identify which services, resource types, or usage patterns are responsible for the largest portions of OpsBridge's cloud spend.

Common cost drivers in cloud environments include: oversized compute instances (instances configured with more CPU and memory than the workload requires), unused or idle resources (instances running with low utilization), expensive storage tiers (storing infrequently-accessed data in high-performance storage), data transfer costs (high volumes of data moving between zones, regions, or to the internet), and unoptimized database queries (causing unnecessarily high database CPU and I/O costs).

Identifying cost drivers is useful, but the operational recommendation is not always to reduce cost. Sometimes a high cost is justified by the criticality of the service. The recommendation should weigh cost against risk and reliability value.

---

## Evidence Packet

An evidence packet is the complete set of artifacts produced during a structured operational assessment, organized to demonstrate the quality and completeness of the assessment work. In this capstone, the evidence packet is the 18 artifacts in the `evidence/` directory.

In professional practice, evidence packets are produced during audits, compliance reviews, reliability assessments, and security reviews. The quality of an evidence packet is measured not just by its completeness, but by the quality of the evidence in it: are findings specific? Are conclusions well-reasoned? Are recommendations actionable?

The OpsBridge evidence packet is your primary portfolio artifact from this capstone. It demonstrates that you can operate at the level of a junior SRE: read a system, extract meaningful information from operational data, apply reliability and security frameworks, and communicate clearly to multiple audiences.

---

## Executive Summary

An executive summary is a brief, high-level document that conveys the most important findings and recommendations from a longer analysis to an audience that does not have time to read the full analysis. It is designed for leadership readers: engineering leaders, business stakeholders, or non-technical decision-makers.

An effective executive summary: leads with the most important finding (not the process used to reach it), uses plain language (no jargon without explanation), quantifies impact in business terms (not just technical metrics), and ends with a clear, prioritized set of recommendations.

Writing a good executive summary is a distinct skill from writing a good technical report. The same information requires different framing, different vocabulary, and different levels of detail. The executive summary in this capstone is one of the most important artifacts because it simulates one of the most common real-world deliverables a junior SRE will be asked to produce.
