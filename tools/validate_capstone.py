#!/usr/bin/env python3
"""
validate_capstone.py -- OpsBridge Capstone Structural Validator

Checks that all required files, modules, content sections, glossary terms,
and safety constraints are present. Does not evaluate quality -- only structure.

Standard library only. No network calls. No cloud credentials required.
"""

import sys
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PASS = 0
FAIL = 0
WARNINGS = []
FAILURES = []


def ok(msg):
    global PASS
    PASS += 1
    print(f"  \033[32mOK\033[0m  {msg}")


def fail(msg):
    global FAIL
    FAIL += 1
    FAILURES.append(msg)
    print(f"  \033[31mFAIL\033[0m  {msg}")


def warn(msg):
    WARNINGS.append(msg)
    print(f"  \033[33mWARN\033[0m  {msg}")


def hr(char="-", width=72):
    print(char * width)


def section(title):
    print()
    hr()
    print(f"  {title}")
    hr()


def check_file_exists(path, label=None):
    p = ROOT / path if not Path(path).is_absolute() else Path(path)
    label = label or str(path)
    if p.exists() and p.is_file():
        ok(f"File exists: {label}")
        return True
    else:
        fail(f"Missing file: {label}")
        return False


def file_contains(path, substring, label=None):
    p = ROOT / path if not Path(path).is_absolute() else Path(path)
    label = label or f"{path} contains '{substring[:40]}'"
    if not p.exists():
        fail(f"Cannot check (file missing): {label}")
        return False
    content = p.read_text(encoding="utf-8", errors="ignore")
    if substring.lower() in content.lower():
        ok(label)
        return True
    else:
        fail(label)
        return False


def count_questions(path):
    p = ROOT / path
    if not p.exists():
        return 0
    content = p.read_text(encoding="utf-8", errors="ignore")
    patterns = [
        r"^\s*\d+[\.\)]\s+",           # "1. " or "1) "
        r"^\s*#{1,3}\s+Question\s+\d+", # "## Question 1"
        r"^\s*\*\*\d+[\.\)]",           # "**1." or "**1)"
        r"^\*\*Q\d+",                   # "**Q1"
        r"^\s*\*\*Question\s+\d+",      # "**Question 1"
        r"^\s*###\s+\d+[\.\)]",         # "### 1."
        r"^\s*\*\*\d+\.\s+",            # "**1. "
    ]
    count = 0
    for line in content.splitlines():
        for pattern in patterns:
            if re.match(pattern, line, re.IGNORECASE):
                count += 1
                break
    return count


def main():
    print()
    hr("=")
    print("  OpsBridge Capstone -- Structural Validator")
    hr("=")

    # -- TOP-LEVEL DOCS --------------------------------------------------------
    section("1. Top-Level Documentation")
    required_top = [
        "README.md",
        "AGENT_GUIDE.md",
        "STYLE_GUIDE.md",
        "CHECKLIST.md",
        "GLOSSARY.md",
        "TROUBLESHOOTING_INDEX.md",
        "CAPSTONE_BRIEF.md",
        "REFERENCE_ARCHITECTURE.md",
        "PORTFOLIO_GUIDE.md",
        "VALIDATION_GUIDE.md",
    ]
    for f in required_top:
        check_file_exists(f)

    # -- README CONTENT --------------------------------------------------------
    section("2. README Content Checks")
    readme_checks = [
        ("README.md", "python tools/capstoneops.py", "README documents helper commands"),
        ("README.md", "python tools/validate_capstone.py", "README documents validation command"),
        ("README.md", "python -m unittest discover", "README documents test command"),
        ("README.md", "academy placement", "README has Academy Placement section"),
        ("README.md", "what you prove", "README has What You Prove section"),
        ("README.md", "definition of done", "README has Definition of Done section"),
        ("README.md", "module roadmap", "README has Module Roadmap section"),
        ("README.md", "final portfolio", "README mentions final portfolio artifacts"),
    ]
    for path, term, label in readme_checks:
        file_contains(path, term, label)

    # -- MODULES ---------------------------------------------------------------
    section("3. Module Structure")
    modules = [
        "00-capstone-orientation",
        "01-system-architecture-review",
        "02-environment-and-repo-readiness",
        "03-service-and-dependency-mapping",
        "04-cloud-infrastructure-review",
        "05-container-and-kubernetes-review",
        "06-configuration-and-automation-review",
        "07-observability-review",
        "08-sli-slo-and-error-budget-design",
        "09-incident-response-drill",
        "10-security-review",
        "11-cost-and-operational-risk-review",
        "12-final-evidence-packet",
        "13-final-presentation-and-interview-defense",
    ]
    module_files = [
        "lesson.md",
        "lab.md",
        "challenge.md",
        "solution.md",
        "quiz.md",
        "troubleshooting.md",
        "agent-notes.md",
    ]
    for mod in modules:
        mod_path = ROOT / "modules" / mod
        if mod_path.exists() and mod_path.is_dir():
            ok(f"Module directory exists: {mod}")
        else:
            fail(f"Missing module directory: {mod}")
            continue
        for mf in module_files:
            check_file_exists(f"modules/{mod}/{mf}", f"modules/{mod}/{mf}")

    # -- QUIZ QUESTION COUNTS --------------------------------------------------
    section("4. Quiz Question Counts (minimum 10)")
    for mod in modules:
        quiz_path = f"modules/{mod}/quiz.md"
        q_path = ROOT / quiz_path
        if q_path.exists():
            count = count_questions(quiz_path)
            if count >= 10:
                ok(f"{quiz_path}: {count} questions found")
            else:
                fail(f"{quiz_path}: only {count} questions found (need ? 10)")
        else:
            fail(f"{quiz_path}: file missing")

    # -- LAB REQUIRED SECTIONS -------------------------------------------------
    section("5. Lab File Required Sections")
    lab_required = [
        "Synthetic Data Notice",
        "Evidence to Save",
        "Validation",
        "Cleanup",
        "Production Translation",
    ]
    for mod in modules:
        lab_path = f"modules/{mod}/lab.md"
        p = ROOT / lab_path
        if not p.exists():
            continue
        content = p.read_text(encoding="utf-8", errors="ignore").lower()
        for section_name in lab_required:
            if section_name.lower() in content:
                ok(f"modules/{mod}/lab.md: has '{section_name}'")
            else:
                fail(f"modules/{mod}/lab.md: missing '{section_name}'")

    # -- SAMPLE DATA FILES -----------------------------------------------------
    section("6. Sample Data Files")
    sample_data = [
        "labs/sample-data/services.csv",
        "labs/sample-data/dependencies.csv",
        "labs/sample-data/cloud-resources.csv",
        "labs/sample-data/kubernetes-objects.yaml",
        "labs/sample-data/container-images.csv",
        "labs/sample-data/terraform-plan-summary.json",
        "labs/sample-data/ansible-run-summary.json",
        "labs/sample-data/logs.jsonl",
        "labs/sample-data/metrics.csv",
        "labs/sample-data/alerts.json",
        "labs/sample-data/tickets.csv",
        "labs/sample-data/incidents.csv",
        "labs/sample-data/audit-log.jsonl",
        "labs/sample-data/vulnerabilities.csv",
        "labs/sample-data/network-exposure.csv",
        "labs/sample-data/costs.csv",
        "labs/sample-data/slo-windows.csv",
        "labs/sample-data/change-records.md",
        "labs/sample-data/chat-transcript.md",
    ]
    for f in sample_data:
        check_file_exists(f)

    # -- SCENARIO FILES --------------------------------------------------------
    section("7. Scenario Files")
    scenarios = [
        "labs/scenarios/01-architecture-review.md",
        "labs/scenarios/02-cloud-change-risk.md",
        "labs/scenarios/03-kubernetes-rollout-failure.md",
        "labs/scenarios/04-observability-gap.md",
        "labs/scenarios/05-slo-burn-rate-review.md",
        "labs/scenarios/06-major-incident-drill.md",
        "labs/scenarios/07-security-risk-review.md",
        "labs/scenarios/08-cost-and-toil-review.md",
        "labs/scenarios/09-final-executive-briefing.md",
    ]
    for f in scenarios:
        check_file_exists(f)

    # -- TEMPLATE FILES --------------------------------------------------------
    section("8. Template Files")
    templates = [
        "labs/templates/SERVICE_INVENTORY_TEMPLATE.md",
        "labs/templates/DEPENDENCY_MAP_TEMPLATE.md",
        "labs/templates/ARCHITECTURE_REVIEW_TEMPLATE.md",
        "labs/templates/CLOUD_REVIEW_TEMPLATE.md",
        "labs/templates/KUBERNETES_REVIEW_TEMPLATE.md",
        "labs/templates/AUTOMATION_REVIEW_TEMPLATE.md",
        "labs/templates/OBSERVABILITY_REVIEW_TEMPLATE.md",
        "labs/templates/SLI_SLO_TEMPLATE.md",
        "labs/templates/ERROR_BUDGET_REVIEW_TEMPLATE.md",
        "labs/templates/INCIDENT_TIMELINE_TEMPLATE.md",
        "labs/templates/STATUS_UPDATE_TEMPLATE.md",
        "labs/templates/POSTMORTEM_TEMPLATE.md",
        "labs/templates/SECURITY_REVIEW_TEMPLATE.md",
        "labs/templates/RISK_REGISTER_TEMPLATE.md",
        "labs/templates/COST_REVIEW_TEMPLATE.md",
        "labs/templates/EXECUTIVE_SUMMARY_TEMPLATE.md",
        "labs/templates/FINAL_EVIDENCE_PACKET_TEMPLATE.md",
        "labs/templates/INTERVIEW_DEFENSE_TEMPLATE.md",
    ]
    for f in templates:
        check_file_exists(f)

    # -- WORKED EXAMPLES -------------------------------------------------------
    section("9. Worked Examples")
    worked = [
        "docs/architecture/WORKED_ARCHITECTURE_REVIEW.md",
        "docs/runbooks/WORKED_ROLLBACK_RUNBOOK.md",
        "docs/runbooks/WORKED_OBSERVABILITY_GAP_RUNBOOK.md",
        "docs/decision-records/WORKED_SLO_DECISION.md",
        "docs/decision-records/WORKED_SECURITY_RISK_DECISION.md",
        "docs/decision-records/WORKED_COST_RISK_DECISION.md",
        "docs/incident-response/WORKED_MAJOR_INCIDENT_PACKET.md",
        "docs/reliability/WORKED_ERROR_BUDGET_REVIEW.md",
        "docs/security/WORKED_DEFENSIVE_SECURITY_REVIEW.md",
        "docs/reports/WORKED_EXECUTIVE_SUMMARY.md",
        "docs/capstone/WORKED_FINAL_EVIDENCE_PACKET.md",
        "docs/ACADEMY_UPDATE_NOTE.md",
    ]
    for f in worked:
        check_file_exists(f)

    # -- TOOLS AND TESTS -------------------------------------------------------
    section("10. Tools and Tests")
    check_file_exists("tools/capstoneops.py")
    check_file_exists("tools/validate_capstone.py")
    check_file_exists("tests/test_capstoneops.py")

    # -- CHECKLIST CONTENT -----------------------------------------------------
    section("11. CHECKLIST.md Content")
    checklist_terms = [
        "service inventory",
        "dependency map",
        "executive summary",
        "postmortem",
        "risk register",
        "error budget",
        "interview",
        "final sign",
    ]
    for term in checklist_terms:
        file_contains("CHECKLIST.md", term, f"CHECKLIST.md mentions '{term}'")

    # -- GLOSSARY TERMS --------------------------------------------------------
    section("12. Glossary Required Terms")
    required_terms = [
        "service",
        "dependency",
        "critical user journey",
        "SLI",
        "SLO",
        "error budget",
        "burn rate",
        "incident",
        "severity",
        "priority",
        "mitigation",
        "resolution",
        "postmortem",
        "runbook",
        "alert",
        "dashboard",
        "telemetry",
        "audit log",
        "vulnerability",
        "risk",
        "control",
        "cloud resource",
        "container",
        "Kubernetes deployment",
        "Terraform plan",
        "Ansible run",
        "change record",
        "rollback",
        "validation",
        "toil",
        "cost driver",
        "evidence packet",
        "executive summary",
    ]
    for term in required_terms:
        file_contains("GLOSSARY.md", term, f"GLOSSARY.md defines '{term}'")

    # -- PROHIBITED CONTENT ----------------------------------------------------
    section("13. Prohibited Content Checks")
    # Exclude validator itself (contains patterns as strings), tests, and
    # files that legitimately reference prohibited terms in instructional context.
    EXCLUDED_FROM_CONTENT_SCAN = {
        "tools/validate_capstone.py",
        "tools/capstoneops.py",
        "tests/test_capstoneops.py",
    }
    all_md = list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.py")) + list(ROOT.rglob("*.json")) + list(ROOT.rglob("*.csv")) + list(ROOT.rglob("*.yaml"))
    all_md = [
        f for f in all_md
        if ".git" not in str(f)
        and str(f.relative_to(ROOT)).replace("\\", "/") not in EXCLUDED_FROM_CONTENT_SCAN
    ]

    # AI attribution patterns: look for lines that start with or clearly
    # contain these as attributions, not as instructions about what to avoid.
    ai_attribution_pattern = (
        r"(?:^|[\n])\s*(?:Co-Authored-By:\s*Claude|"
        r"Generated\s+by\s+Claude|"
        r"Created\s+with\s+Claude|"
        r"Designed\s+by\s+Claude)"
    )
    found_ai = []
    for fpath in all_md:
        try:
            content = fpath.read_text(encoding="utf-8", errors="ignore")
            if re.search(ai_attribution_pattern, content, re.IGNORECASE):
                found_ai.append(str(fpath.relative_to(ROOT)))
        except Exception:
            pass
    if found_ai:
        fail(f"Found AI attribution in: {', '.join(found_ai[:3])}{'...' if len(found_ai) > 3 else ''}")
    else:
        ok("No AI attribution found")

    # TODO/TBD: look for lines where these appear as actual unfilled placeholders
    # (i.e., the line IS the placeholder, not a sentence mentioning the word)
    todo_pattern = r"(?:^|\n)\s*(?:TODO|TBD|FIXME)[\s:!\-]"
    placeholder_pattern = r"\[(?:TODO|TBD|PLACEHOLDER|INSERT HERE|YOUR .{0,30} HERE)\]"
    for pattern, label in [
        (todo_pattern, "Unfilled TODO/TBD"),
        (placeholder_pattern, "Bracket placeholder"),
    ]:
        found_in = []
        for fpath in all_md:
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
                if re.search(pattern, content, re.IGNORECASE):
                    found_in.append(str(fpath.relative_to(ROOT)))
            except Exception:
                pass
        if found_in:
            fail(f"Found '{label}' in: {', '.join(found_in[:3])}{'...' if len(found_in) > 3 else ''}")
        else:
            ok(f"No '{label}' found")

    # Lorem ipsum — direct match, not contextual
    found_lorem = []
    for fpath in all_md:
        try:
            content = fpath.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"lorem ipsum dolor", content, re.IGNORECASE):
                found_lorem.append(str(fpath.relative_to(ROOT)))
        except Exception:
            pass
    if found_lorem:
        fail(f"Found 'Lorem ipsum dolor' in: {', '.join(found_lorem[:3])}")
    else:
        ok("No 'Lorem ipsum dolor' found")

    # Real secret patterns -- warn only, since these may be in educational examples
    secret_patterns = [
        (r"AKIA[A-Z0-9]{16}", "AWS access key pattern"),
        (r"ghp_[A-Za-z0-9]{36}", "GitHub PAT pattern"),
        (r"sk-[A-Za-z0-9]{48}", "OpenAI-style API key pattern"),
        (r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", "UUID (possible real ID)"),
    ]
    for pattern, label in secret_patterns:
        found_in = []
        for fpath in all_md:
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
                matches = re.findall(pattern, content, re.IGNORECASE)
                if matches:
                    found_in.append(str(fpath.relative_to(ROOT)))
            except Exception:
                pass
        if found_in:
            warn(f"Possible real '{label}' in: {', '.join(found_in[:3])} -- verify these are synthetic")

    # -- SUMMARY ---------------------------------------------------------------
    print()
    hr("=")
    total = PASS + FAIL
    print(f"  VALIDATION RESULTS: {PASS}/{total} checks passed  |  {FAIL} failures  |  {len(WARNINGS)} warnings")
    hr("=")

    if FAIL == 0:
        print()
        print("  \033[32mALL CHECKS PASSED\033[0m -- Repository structure is complete.")
        print("  Run tests: python -m unittest discover -s tests")
        print()
    else:
        print()
        print(f"  \033[31m{FAIL} CHECK(S) FAILED\033[0m -- Fix failures before submitting evidence packet.")
        print()
        print("  Failed checks:")
        for f in FAILURES:
            print(f"    FAIL  {f}")
        print()

    if WARNINGS:
        print("  Warnings (review manually):")
        for w in WARNINGS:
            print(f"    WARN  {w}")
        print()

    sys.exit(0 if FAIL == 0 else 1)


if __name__ == "__main__":
    main()
