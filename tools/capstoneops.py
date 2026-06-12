#!/usr/bin/env python3
"""
capstoneops.py -- OpsBridge Capstone Helper Tool

Reads synthetic sample data from labs/sample-data/ and provides
operational summaries for each domain covered in the capstone.

All data is synthetic and for learning purposes only.
No network calls. No cloud credentials required.
Standard library only.
"""

import csv
import json
import sys
import os
from pathlib import Path
from collections import defaultdict

BASE = Path(__file__).resolve().parent.parent / "labs" / "sample-data"

COMMANDS = [
    "summary", "services", "dependencies", "cloud", "kubernetes",
    "automation", "observability", "slos", "incidents", "security",
    "costs", "evidence-packet", "readiness-score",
]

REQUIRED_EVIDENCE = [
    "Service Inventory",
    "Dependency Map",
    "Architecture Review",
    "Cloud Infrastructure Review",
    "Kubernetes Review",
    "Automation Review",
    "Observability Review",
    "SLI/SLO Specification",
    "Error Budget Review",
    "Incident Timeline",
    "Status Updates (Initial, Progress, Resolution)",
    "Blameless Postmortem",
    "Security Review",
    "Risk Register",
    "Cost Review",
    "Remediation Roadmap",
    "Executive Summary",
    "Interview Defense Notes",
]


def load_csv(filename):
    path = BASE / filename
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_json(filename):
    path = BASE / filename
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_jsonl(filename):
    path = BASE / filename
    if not path.exists():
        return []
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return rows


def hr(char="-", width=72):
    print(char * width)


def header(title):
    hr("=")
    print(f"  {title}")
    hr("=")


def section(title):
    print()
    hr("-")
    print(f"  {title}")
    hr("-")


def cmd_summary():
    header("OpsBridge Capstone -- Summary")
    services = load_csv("services.csv")
    deps = load_csv("dependencies.csv")
    alerts_data = load_json("alerts.json")
    alerts = alerts_data if isinstance(alerts_data, list) else alerts_data.get("alerts", [])
    incidents = load_csv("incidents.csv")
    vulns = load_csv("vulnerabilities.csv")
    costs = load_csv("costs.csv")
    cloud = load_csv("cloud-resources.csv")

    risks_high = sum(1 for v in vulns if v.get("severity", "").lower() in ("critical", "high"))
    cost_rows = [r for r in costs if r.get("resource_id", "").startswith("SYN-CR")]
    total_cost = sum(float(r.get("cost_usd_monthly", 0)) for r in cost_rows)

    print(f"\n  Services          : {len(services)}")
    print(f"  Dependencies      : {len(deps)}")
    print(f"  Alerts            : {len(alerts)}")
    print(f"  Incidents         : {len(incidents)}")
    print(f"  Vulnerabilities   : {len(vulns)}  (critical/high: {risks_high})")
    print(f"  Cloud Resources   : {len(cloud)}")
    print(f"  Cost Records      : {len(cost_rows)}")
    print(f"  Est. Monthly Cost : ${total_cost:,.2f} (synthetic)")
    print()


def cmd_services():
    header("OpsBridge -- Service Inventory")
    services = load_csv("services.csv")
    if not services:
        print("  No services data found.")
        return
    print(f"\n  {'ID':<14} {'Name':<26} {'Owner':<18} {'Tier':<8} {'Criticality':<12} {'SLO':>6}  {'Status'}")
    hr()
    for s in services:
        print(
            f"  {s.get('service_id',''):<14} "
            f"{s.get('service_name',''):<26} "
            f"{s.get('owner',''):<18} "
            f"{s.get('tier',''):<8} "
            f"{s.get('criticality',''):<12} "
            f"{s.get('slo_target',''):>6}  "
            f"{s.get('status','')}"
        )
    print()
    section("User Journeys")
    for s in services:
        print(f"  {s.get('service_id',''):<14} -> {s.get('user_journey','')}")
    print()


def cmd_dependencies():
    header("OpsBridge -- Dependency Map")
    deps = load_csv("dependencies.csv")
    if not deps:
        print("  No dependency data found.")
        return
    print(f"\n  {'Source':<26} {'->':<3} {'Target':<26} {'Type':<14} {'Criticality'}")
    hr()
    for d in deps:
        print(
            f"  {d.get('source_service',''):<26} "
            f"{'->':<3} "
            f"{d.get('target_service',''):<26} "
            f"{d.get('dependency_type',''):<14} "
            f"{d.get('criticality','')}"
        )

    section("Shared Failure Domain Analysis")
    targets = defaultdict(list)
    for d in deps:
        target = d.get("target_service", "")
        source = d.get("source_service", "")
        if target:
            targets[target].append(source)
    shared = {t: srcs for t, srcs in targets.items() if len(srcs) >= 2}
    if shared:
        print("  Services with multiple dependents (shared failure domains):")
        for target, sources in sorted(shared.items(), key=lambda x: -len(x[1])):
            print(f"  WARN  {target:<26} depended on by: {', '.join(sources)}")
    else:
        print("  No shared failure domains detected.")
    print()


def cmd_cloud():
    header("OpsBridge -- Cloud Infrastructure Review")
    cloud = load_csv("cloud-resources.csv")
    if not cloud:
        print("  No cloud resource data found.")
        return
    print(f"\n  {'Resource ID':<14} {'Type':<28} {'Name':<30} {'Env':<8} {'Backup':<8} {'$/mo':>7}  {'Risk Notes'}")
    hr()
    for r in cloud:
        cost = r.get("cost_usd_monthly", "0")
        try:
            cost_fmt = f"${float(cost):>6.2f}"
        except ValueError:
            cost_fmt = f"{'?':>7}"
        print(
            f"  {r.get('resource_id',''):<14} "
            f"{r.get('resource_type',''):<28} "
            f"{r.get('resource_name',''):<30} "
            f"{r.get('environment',''):<8} "
            f"{r.get('backup_enabled',''):<8} "
            f"{cost_fmt}  "
            f"{r.get('risk_notes','')}"
        )
    section("Backup Coverage")
    no_backup = [r for r in cloud if r.get("backup_enabled", "").lower() in ("no", "false", "")]
    print(f"  Resources without backup: {len(no_backup)}")
    for r in no_backup:
        print(f"  WARN  {r.get('resource_id',''):<14} {r.get('resource_name','')}")
    print()


def cmd_kubernetes():
    header("OpsBridge -- Kubernetes Review")
    path = BASE / "kubernetes-objects.yaml"
    if not path.exists():
        print("  kubernetes-objects.yaml not found.")
        return

    content = path.read_text(encoding="utf-8")
    deployments = [line for line in content.splitlines() if "kind: Deployment" in line]
    services_k = [line for line in content.splitlines() if "kind: Service" in line]
    ingresses = [line for line in content.splitlines() if "kind: Ingress" in line]
    has_readiness = "readinessProbe" in content
    has_liveness = "livenessProbe" in content
    has_limits = "limits:" in content
    has_requests = "requests:" in content

    print(f"\n  Deployments found      : {len(deployments)}")
    print(f"  Services found         : {len(services_k)}")
    print(f"  Ingresses found        : {len(ingresses)}")
    print(f"  readinessProbe present : {'Yes' if has_readiness else 'No WARN'}")
    print(f"  livenessProbe present  : {'Yes' if has_liveness else 'No WARN'}")
    print(f"  resource limits present: {'Yes' if has_limits else 'No WARN'}")
    print(f"  resource requests      : {'Yes' if has_requests else 'No WARN'}")

    section("Rollout Risk Assessment")
    print("  Checking for missing probes or limits...")
    lines = content.splitlines()
    current_deployment = None
    deployment_details = {}
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("name:") and current_deployment is None:
            current_deployment = stripped.split(":", 1)[1].strip()
            deployment_details[current_deployment] = {"readiness": False, "liveness": False, "limits": False}
        if "readinessProbe" in stripped and current_deployment:
            deployment_details[current_deployment]["readiness"] = True
        if "livenessProbe" in stripped and current_deployment:
            deployment_details[current_deployment]["liveness"] = True
        if "limits:" in stripped and current_deployment:
            deployment_details[current_deployment]["limits"] = True

    risks_found = False
    for name, d in deployment_details.items():
        issues = []
        if not d["readiness"]:
            issues.append("missing readinessProbe")
        if not d["liveness"]:
            issues.append("missing livenessProbe")
        if not d["limits"]:
            issues.append("missing resource limits")
        if issues:
            print(f"  WARN  {name}: {', '.join(issues)}")
            risks_found = True
    if not risks_found:
        print("  All deployments have probes and limits (verify manually).")

    print()
    print("  Note: Full Kubernetes review requires kubectl access.")
    print("  Use kubernetes-objects.yaml as the synthetic evidence source.")
    print()


def cmd_automation():
    header("OpsBridge -- Configuration and Automation Review")
    tf = load_json("terraform-plan-summary.json")
    ansible = load_json("ansible-run-summary.json")

    section("Terraform Plan Summary")
    if tf:
        print(f"  Plan ID          : {tf.get('plan_id', 'N/A')}")
        print(f"  Environment      : {tf.get('environment', 'N/A')}")
        print(f"  Generated by     : {tf.get('generated_by', 'N/A')}")
        print(f"  Generated at     : {tf.get('generated_at', 'N/A')}")
        print(f"  Resources to add : {tf.get('resources_to_add', 0)}")
        print(f"  Resources to change: {tf.get('resources_to_change', 0)}")
        print(f"  Resources to destroy: {tf.get('resources_to_destroy', 0)}")
        print(f"  Drift detected   : {tf.get('drift_detected', False)}")
        drift = tf.get("drift_resources", [])
        if drift:
            print(f"  Drift resources  : {', '.join(drift)}")
        print(f"  Approval required: {tf.get('approval_required', False)}")
        print(f"  Approved         : {tf.get('approved', False)}")
        changes = tf.get("changes", [])
        unsafe = [c for c in changes if not c.get("safe", True)]
        if unsafe:
            print(f"\n  WARN  UNSAFE CHANGES ({len(unsafe)}):")
            for c in unsafe:
                print(f"     {c.get('resource','')} -- {c.get('action','')} -- {c.get('notes','')}")
        variables = tf.get("variables_review", [])
        unsafe_vars = [v for v in variables if v.get("sensitive") and v.get("source") != "secret-store"]
        if unsafe_vars:
            print(f"\n  WARN  SENSITIVE VARIABLES NOT FROM SECRET STORE:")
            for v in unsafe_vars:
                print(f"     {v.get('variable','')} -- source: {v.get('source','')}")
        else:
            print("\n  All sensitive variables sourced from secret store.")
    else:
        print("  terraform-plan-summary.json not found.")

    section("Ansible Run Summary")
    if ansible:
        print(f"  Playbook         : {ansible.get('playbook', 'N/A')}")
        print(f"  Run ID           : {ansible.get('run_id', 'N/A')}")
        print(f"  Environment      : {ansible.get('environment', 'N/A')}")
        print(f"  Hosts targeted   : {ansible.get('hosts_total', 0)}")
        print(f"  Hosts OK         : {ansible.get('hosts_ok', 0)}")
        print(f"  Hosts failed     : {ansible.get('hosts_failed', 0)}")
        print(f"  Tasks total      : {ansible.get('tasks_total', 0)}")
        print(f"  Tasks changed    : {ansible.get('tasks_changed', 0)}")
        print(f"  Tasks failed     : {ansible.get('tasks_failed', 0)}")
        print(f"  Tasks skipped    : {ansible.get('tasks_skipped', 0)}")
        print(f"  Idempotent run   : {ansible.get('idempotent', False)}")
        warnings = ansible.get("warnings", [])
        if warnings:
            print(f"\n  WARN  WARNINGS ({len(warnings)}):")
            for w in warnings:
                print(f"     {w}")
        failed_tasks = ansible.get("failed_tasks", [])
        if failed_tasks:
            print(f"\n  FAIL  FAILED TASKS ({len(failed_tasks)}):")
            for t in failed_tasks:
                print(f"     Host: {t.get('host','')}  Task: {t.get('task','')}  Error: {t.get('error','')}")
    else:
        print("  ansible-run-summary.json not found.")
    print()


def cmd_observability():
    header("OpsBridge -- Observability Review")
    logs = load_jsonl("logs.jsonl")
    metrics = load_csv("metrics.csv")
    alerts_data = load_json("alerts.json")
    alerts = alerts_data if isinstance(alerts_data, list) else alerts_data.get("alerts", [])

    section("Log Coverage")
    print(f"  Total log entries in sample: {len(logs)}")
    levels = defaultdict(int)
    services_in_logs = set()
    for entry in logs:
        levels[entry.get("level", "unknown")] += 1
        svc = entry.get("service", entry.get("service_id", ""))
        if svc:
            services_in_logs.add(svc)
    for level, count in sorted(levels.items()):
        print(f"  Level {level:<10}: {count}")
    print(f"  Services emitting logs: {len(services_in_logs)}")
    for s in sorted(services_in_logs):
        print(f"    - {s}")

    section("Metric Coverage")
    print(f"  Total metric data points in sample: {len(metrics)}")
    metric_names = set(r.get("metric_name", "") for r in metrics)
    services_in_metrics = set(r.get("service_name", "") for r in metrics)
    print(f"  Unique metric names: {len(metric_names)}")
    for m in sorted(metric_names):
        print(f"    - {m}")
    print(f"  Services emitting metrics: {len(services_in_metrics)}")

    section("Alert Inventory")
    print(f"  Total alerts: {len(alerts)}")
    by_severity = defaultdict(int)
    by_status = defaultdict(int)
    for a in alerts:
        by_severity[a.get("severity", "unknown")] += 1
        by_status[a.get("status", "unknown")] += 1
    for sev, count in sorted(by_severity.items()):
        print(f"  Severity {sev:<10}: {count}")
    for status, count in sorted(by_status.items()):
        print(f"  Status   {status:<10}: {count}")

    section("Observability Gaps (Synthetic Analysis)")
    services_sample = load_csv("services.csv")
    all_service_names = set(s.get("service_name", "") for s in services_sample)
    services_without_metrics = all_service_names - services_in_metrics
    services_without_logs = all_service_names - services_in_logs
    if services_without_metrics:
        print(f"  WARN  Services not in metrics sample: {', '.join(services_without_metrics)}")
    if services_without_logs:
        print(f"  WARN  Services not in logs sample: {', '.join(services_without_logs)}")
    flapping = [a for a in alerts if int(a.get("fire_count_24h", 0)) >= 3]
    if flapping:
        print(f"  WARN  Potentially noisy/flapping alerts ({len(flapping)}):")
        for a in flapping:
            print(f"     {a.get('alert_name','')}: fired {a.get('fire_count_24h',0)}x in 24h")
    print()


def cmd_slos():
    header("OpsBridge -- SLO and Error Budget Review")
    slos = load_csv("slo-windows.csv")
    if not slos:
        print("  slo-windows.csv not found.")
        return
    print(f"\n  {'Service':<26} {'SLO%':>6}  {'Budget':>7}  {'Used':>7}  {'Remain':>7}  {'Remain%':>8}  {'Status'}")
    hr()
    for s in slos:
        budget = s.get("budget_minutes", "?")
        consumed = s.get("consumed_minutes", "?")
        remaining = s.get("budget_remaining_minutes", "?")
        remaining_pct = s.get("budget_remaining_pct", "?")
        status = s.get("status", "")
        flag = "WARN " if status.lower() in ("watch", "alert", "critical") else "  "
        print(
            f"  {flag}{s.get('service_name',''):<24} "
            f"{s.get('slo_target_pct',''):>6}%  "
            f"{budget:>6}m  "
            f"{consumed:>6}m  "
            f"{remaining:>6}m  "
            f"{remaining_pct:>7}%  "
            f"{status}"
        )

    section("Error Budget Calculations")
    print("  Formula: error_budget_minutes = (1 - SLO_target) * window_minutes")
    print("  Example: SLO 99.5% over 30 days = (1 - 0.995) * 43200 = 216 minutes")
    print()
    for s in slos:
        try:
            target = float(s.get("slo_target_pct", 99)) / 100
            window = float(s.get("window_minutes", 43200))
            budget = (1 - target) * window
            consumed = float(s.get("consumed_minutes", 0))
            remaining = budget - consumed
            pct = (remaining / budget * 100) if budget > 0 else 0
            rec = s.get("recommendation", "")
            print(f"  {s.get('service_name',''):<26} budget={budget:.0f}m consumed={consumed:.0f}m remaining={remaining:.0f}m ({pct:.1f}%)")
            if rec:
                print(f"    -> Recommendation: {rec}")
        except (ValueError, ZeroDivisionError):
            pass

    section("Burn Rate Indicators")
    print("  Burn rate > 1x means you are consuming budget faster than the window allows.")
    print("  At 14.4x burn rate, you exhaust a 30-day budget in 2 days (fast burn alert threshold).")
    print()
    for s in slos:
        br1h = s.get("burn_rate_1h", "?")
        br6h = s.get("burn_rate_6h", "?")
        br24h = s.get("burn_rate_24h", "?")
        print(f"  {s.get('service_name',''):<26} 1h:{br1h}x  6h:{br6h}x  24h:{br24h}x")
    print()


def cmd_incidents():
    header("OpsBridge -- Incident Review")
    incidents = load_csv("incidents.csv")
    if not incidents:
        print("  incidents.csv not found.")
        return
    print(f"\n  Total incidents: {len(incidents)}")
    print()

    by_severity = defaultdict(int)
    resolved = sum(1 for i in incidents if i.get("status", "").lower() == "resolved")
    postmortems_done = sum(1 for i in incidents if i.get("postmortem_complete", "").lower() == "true")

    for inc in incidents:
        by_severity[inc.get("severity", "unknown")] += 1

    for sev in sorted(by_severity):
        print(f"  Severity {sev:<8}: {by_severity[sev]}")
    print(f"  Resolved          : {resolved}/{len(incidents)}")
    print(f"  Postmortems done  : {postmortems_done}/{len(incidents)}")

    section("Incident Details")
    for inc in incidents:
        print(f"\n  [{inc.get('incident_id','')}] {inc.get('title','')}")
        print(f"  Severity   : {inc.get('severity','')}")
        print(f"  Status     : {inc.get('status','')}")
        print(f"  Started    : {inc.get('started_at','')}")
        print(f"  Mitigated  : {inc.get('mitigated_at','')}")
        print(f"  Resolved   : {inc.get('resolved_at','')}")
        print(f"  Duration   : {inc.get('duration_minutes','')} minutes")
        print(f"  Root Cause : {inc.get('root_cause','')}")
        print(f"  Mitigation : {inc.get('mitigation_action','')}")
        print(f"  Owner      : {inc.get('owner','')}")
        print(f"  Postmortem : {inc.get('postmortem_complete','')}")
        print(f"  Impact     : {inc.get('customer_impact','')}")

    section("Timeline Completeness Check")
    incomplete = []
    for inc in incidents:
        missing = []
        if not inc.get("started_at"):
            missing.append("started_at")
        if not inc.get("mitigated_at"):
            missing.append("mitigated_at")
        if not inc.get("resolved_at"):
            missing.append("resolved_at")
        if inc.get("postmortem_complete", "").lower() != "true":
            missing.append("postmortem")
        if missing:
            incomplete.append((inc.get("incident_id", "?"), missing))
    if incomplete:
        for inc_id, fields in incomplete:
            print(f"  WARN  {inc_id}: missing {', '.join(fields)}")
    else:
        print("  All incidents have complete timeline data.")
    print()


def cmd_security():
    header("OpsBridge -- Security Review")
    audit = load_jsonl("audit-log.jsonl")
    vulns = load_csv("vulnerabilities.csv")
    network = load_csv("network-exposure.csv")

    section("Audit Log Summary")
    print(f"  Total audit events: {len(audit)}")
    actions = defaultdict(int)
    actors = defaultdict(int)
    anomalies = []
    for event in audit:
        actions[event.get("action", "unknown")] += 1
        actors[event.get("actor", "unknown")] += 1
        notes = event.get("notes", "")
        if "outside business hours" in notes.lower() or "suspicious" in notes.lower() or "failed" in notes.lower():
            anomalies.append(event)
    print(f"  Unique actions    : {len(actions)}")
    print(f"  Unique actors     : {len(actors)}")
    if anomalies:
        print(f"\n  WARN  ANOMALOUS EVENTS ({len(anomalies)}):")
        for e in anomalies:
            print(f"     {e.get('timestamp','')}  actor:{e.get('actor','')}  action:{e.get('action','')}  -- {e.get('notes','')}")

    section("Vulnerability Summary")
    print(f"  Total vulnerabilities: {len(vulns)}")
    by_sev = defaultdict(list)
    for v in vulns:
        by_sev[v.get("severity", "unknown").lower()].append(v)
    for sev in ["critical", "high", "medium", "low"]:
        vlist = by_sev.get(sev, [])
        flag = "WARN  " if sev in ("critical", "high") else "   "
        if vlist:
            print(f"  {flag}{sev.upper():<10}: {len(vlist)}")
            for v in vlist:
                status = v.get("status", "")
                print(f"       {v.get('vuln_id',''):<16} {v.get('cve_id',''):<24} {v.get('description','')[:60]}  [{status}]")

    section("Network Exposure Review")
    print(f"  Total exposure records: {len(network)}")
    unintended = [r for r in network if r.get("intended", "").lower() in ("no", "false", "not intended")]
    if unintended:
        print(f"\n  WARN  UNINTENDED EXPOSURES ({len(unintended)}):")
        for r in unintended:
            print(f"     {r.get('resource_name',''):<34} port:{r.get('exposed_port',''):<8} risk:{r.get('risk_level','')}")
    else:
        print("  No unintended exposures found.")
    print()


def cmd_costs():
    header("OpsBridge -- Cost and Operational Risk Review")
    costs = load_csv("costs.csv")
    if not costs:
        print("  costs.csv not found.")
        return
    data_rows = [r for r in costs if r.get("resource_id", "").startswith("SYN-CR")]
    total_row = next((r for r in costs if "total" in r.get("resource_id", "").lower()), None)

    section("Cost by Resource")
    print(f"\n  {'Resource ID':<14} {'Name':<30} {'Category':<18} {'$/mo':>8}  {'Waste?':<6}  Notes")
    hr()
    total = 0.0
    by_category = defaultdict(float)
    waste_total = 0.0
    for r in sorted(data_rows, key=lambda x: -float(x.get("cost_usd_monthly", 0) or 0)):
        cost = float(r.get("cost_usd_monthly", 0) or 0)
        total += cost
        by_category[r.get("category", "other")] += cost
        waste = r.get("waste_candidate", "").lower() in ("yes", "true")
        if waste:
            waste_total += cost
        flag = "YES WARN" if waste else "no"
        notes = r.get("waste_notes", "")[:50]
        print(
            f"  {r.get('resource_id',''):<14} "
            f"{r.get('resource_name',''):<30} "
            f"{r.get('category',''):<18} "
            f"${cost:>7.2f}  "
            f"{flag:<6}  "
            f"{notes}"
        )
    print(f"\n  Total monthly (synthetic): ${total:,.2f}")
    if total_row:
        print(f"  Total from data file     : ${total_row.get('cost_usd_monthly','?')}")

    section("Cost by Category")
    for cat, amount in sorted(by_category.items(), key=lambda x: -x[1]):
        print(f"  {cat:<24}: ${amount:>8.2f}")

    section("Waste Candidates")
    waste_rows = [r for r in data_rows if r.get("waste_candidate", "").lower() in ("yes", "true")]
    if waste_rows:
        print(f"  Potential monthly savings: ${waste_total:,.2f}")
        for r in waste_rows:
            savings = r.get("optimization_potential_usd", "?")
            print(f"  WARN  {r.get('resource_name',''):<30} ${float(r.get('cost_usd_monthly',0)):>7.2f}/mo  savings: ${savings}  -- {r.get('waste_notes','')}")
    else:
        print("  No waste candidates flagged.")
    print()


def cmd_evidence_packet():
    header("OpsBridge -- Final Evidence Packet Checklist")
    print("\n  Required artifacts for the final evidence packet:\n")
    for i, artifact in enumerate(REQUIRED_EVIDENCE, 1):
        print(f"  [ ] {i:>2}. {artifact}")
    print()
    print("  Save all completed artifacts to: labs/evidence/")
    print("  Use templates from: labs/templates/")
    print("  Reference worked examples in: docs/")
    print()
    print("  Run 'python tools/validate_capstone.py' to check structural completeness.")
    print("  The validator does not grade quality -- that requires human review.")
    print()


def cmd_readiness_score():
    header("OpsBridge -- Synthetic Readiness Score")

    checks = []

    def check(label, condition, weight=1):
        checks.append((label, bool(condition), weight))

    services = load_csv("services.csv")
    deps = load_csv("dependencies.csv")
    cloud = load_csv("cloud-resources.csv")
    vulns = load_csv("vulnerabilities.csv")
    incidents = load_csv("incidents.csv")
    slos = load_csv("slo-windows.csv")
    costs = load_csv("costs.csv")
    logs = load_jsonl("logs.jsonl")
    metrics = load_csv("metrics.csv")
    alerts_data = load_json("alerts.json")
    alerts = alerts_data if isinstance(alerts_data, list) else alerts_data.get("alerts", [])
    tf = load_json("terraform-plan-summary.json")
    ansible = load_json("ansible-run-summary.json")

    check("Service inventory data present", len(services) >= 5)
    check("All services have SLO targets", all(s.get("slo_target") for s in services))
    check("Dependency data present", len(deps) >= 5)
    check("Shared failure domain identifiable", len(deps) >= 5)
    check("Cloud resource data present", len(cloud) >= 8)
    check("Cloud backup coverage reviewed", any(r.get("backup_enabled") for r in cloud))
    check("Kubernetes objects data present", (BASE / "kubernetes-objects.yaml").exists())
    check("Container image data present", (BASE / "container-images.csv").exists())
    check("Terraform plan data present", bool(tf))
    check("Ansible run data present", bool(ansible))
    check("Log data present", len(logs) >= 10)
    check("Metric data present", len(metrics) >= 10)
    check("Alert data present", len(alerts) >= 5)
    check("SLO window data present", len(slos) >= 3)
    check("Error budget calculable", len(slos) >= 3)
    check("Incident data present", len(incidents) >= 3)
    check("Postmortem complete for at least one incident", any(i.get("postmortem_complete", "").lower() == "true" for i in incidents))
    check("Vulnerability data present", len(vulns) >= 5)
    check("Cost data present", len(costs) >= 8)
    check("Change records file present", (BASE / "change-records.md").exists())
    check("Chat transcript present", (BASE / "chat-transcript.md").exists())
    check("Audit log present", len(load_jsonl("audit-log.jsonl")) >= 5)

    evidence_dir = Path(__file__).resolve().parent.parent / "labs" / "evidence"
    check("Evidence directory created", evidence_dir.exists())

    section("Data Readiness Checks")
    total_weight = sum(w for _, _, w in checks)
    passed_weight = sum(w for _, passed, w in checks if passed)
    for label, passed, _ in checks:
        icon = "OK" if passed else "FAIL"
        print(f"  {icon}  {label}")

    score = int((passed_weight / total_weight) * 100) if total_weight else 0
    print()
    hr("=")
    print(f"  DATA READINESS SCORE: {score}%  ({passed_weight}/{total_weight} checks passed)")
    hr("=")
    print()
    print("  Note: This score reflects data availability only.")
    print("  It does not measure evidence quality or module completion.")
    print("  A score of 100% means all sample data is present and parseable.")
    print("  Portfolio readiness requires completing all 14 modules and")
    print("  producing all 18 evidence artifacts with human review.")
    print()


DISPATCH = {
    "summary": cmd_summary,
    "services": cmd_services,
    "dependencies": cmd_dependencies,
    "cloud": cmd_cloud,
    "kubernetes": cmd_kubernetes,
    "automation": cmd_automation,
    "observability": cmd_observability,
    "slos": cmd_slos,
    "incidents": cmd_incidents,
    "security": cmd_security,
    "costs": cmd_costs,
    "evidence-packet": cmd_evidence_packet,
    "readiness-score": cmd_readiness_score,
}


def usage():
    print("Usage: python tools/capstoneops.py <command>")
    print()
    print("Commands:")
    for cmd in COMMANDS:
        print(f"  {cmd}")
    print()
    print("All data is synthetic. No network calls. No credentials required.")
    sys.exit(1)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        usage()
    cmd = sys.argv[1].lower()
    if cmd not in DISPATCH:
        print(f"Unknown command: {cmd}")
        usage()
    DISPATCH[cmd]()


if __name__ == "__main__":
    main()
