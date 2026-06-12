#!/usr/bin/env python3
"""
test_capstoneops.py — Unit tests for tools/capstoneops.py

Tests every command for exit success and key output content.
Standard library only.
"""

import unittest
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "capstoneops.py"


def run_command(cmd):
    result = subprocess.run(
        [sys.executable, str(TOOL), cmd],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )
    return result


class TestCapstoneOpsCommands(unittest.TestCase):

    def test_summary_exits_successfully(self):
        r = run_command("summary")
        self.assertEqual(r.returncode, 0, f"summary failed:\n{r.stderr}")

    def test_services_exits_successfully(self):
        r = run_command("services")
        self.assertEqual(r.returncode, 0, f"services failed:\n{r.stderr}")

    def test_dependencies_exits_successfully(self):
        r = run_command("dependencies")
        self.assertEqual(r.returncode, 0, f"dependencies failed:\n{r.stderr}")

    def test_cloud_exits_successfully(self):
        r = run_command("cloud")
        self.assertEqual(r.returncode, 0, f"cloud failed:\n{r.stderr}")

    def test_kubernetes_exits_successfully(self):
        r = run_command("kubernetes")
        self.assertEqual(r.returncode, 0, f"kubernetes failed:\n{r.stderr}")

    def test_automation_exits_successfully(self):
        r = run_command("automation")
        self.assertEqual(r.returncode, 0, f"automation failed:\n{r.stderr}")

    def test_observability_exits_successfully(self):
        r = run_command("observability")
        self.assertEqual(r.returncode, 0, f"observability failed:\n{r.stderr}")

    def test_slos_exits_successfully(self):
        r = run_command("slos")
        self.assertEqual(r.returncode, 0, f"slos failed:\n{r.stderr}")

    def test_incidents_exits_successfully(self):
        r = run_command("incidents")
        self.assertEqual(r.returncode, 0, f"incidents failed:\n{r.stderr}")

    def test_security_exits_successfully(self):
        r = run_command("security")
        self.assertEqual(r.returncode, 0, f"security failed:\n{r.stderr}")

    def test_costs_exits_successfully(self):
        r = run_command("costs")
        self.assertEqual(r.returncode, 0, f"costs failed:\n{r.stderr}")

    def test_evidence_packet_exits_successfully(self):
        r = run_command("evidence-packet")
        self.assertEqual(r.returncode, 0, f"evidence-packet failed:\n{r.stderr}")

    def test_readiness_score_exits_successfully(self):
        r = run_command("readiness-score")
        self.assertEqual(r.returncode, 0, f"readiness-score failed:\n{r.stderr}")


class TestCapstoneOpsSummaryContent(unittest.TestCase):

    def test_summary_prints_service_count(self):
        r = run_command("summary")
        self.assertIn("Services", r.stdout, "summary should print service count")

    def test_summary_prints_incident_count(self):
        r = run_command("summary")
        self.assertIn("Incidents", r.stdout, "summary should print incident count")

    def test_summary_prints_cost(self):
        r = run_command("summary")
        self.assertIn("Cost", r.stdout, "summary should mention cost")


class TestCapstoneOpsDependencies(unittest.TestCase):

    def test_dependencies_identifies_shared_failure_domain(self):
        r = run_command("dependencies")
        output = r.stdout
        # Should identify at least one shared failure domain
        self.assertTrue(
            "shared failure domain" in output.lower() or
            "multiple dependents" in output.lower() or
            "depended on by" in output.lower(),
            "dependencies command should identify shared failure domains"
        )


class TestCapstoneOpsKubernetes(unittest.TestCase):

    def test_kubernetes_mentions_probes_or_limits(self):
        r = run_command("kubernetes")
        output = r.stdout.lower()
        self.assertTrue(
            "probe" in output or "limit" in output or "readiness" in output,
            "kubernetes command should mention probes or limits"
        )


class TestCapstoneOpsSLOs(unittest.TestCase):

    def test_slos_mentions_error_budget(self):
        r = run_command("slos")
        self.assertIn("error budget", r.stdout.lower(), "slos command should mention error budget")

    def test_slos_mentions_burn_rate(self):
        r = run_command("slos")
        self.assertIn("burn rate", r.stdout.lower(), "slos command should mention burn rate")


class TestCapstoneOpsIncidents(unittest.TestCase):

    def test_incidents_mentions_severity(self):
        r = run_command("incidents")
        self.assertIn("severity", r.stdout.lower(), "incidents command should mention severity")

    def test_incidents_mentions_postmortem(self):
        r = run_command("incidents")
        self.assertIn("postmortem", r.stdout.lower(), "incidents command should mention postmortem")


class TestCapstoneOpsSecurity(unittest.TestCase):

    def test_security_mentions_vulnerabilities(self):
        r = run_command("security")
        output = r.stdout.lower()
        self.assertTrue(
            "vulnerabilit" in output or "audit" in output,
            "security command should mention vulnerabilities or audit events"
        )

    def test_security_mentions_network_exposure(self):
        r = run_command("security")
        self.assertIn("exposure", r.stdout.lower(), "security command should mention network exposure")


class TestCapstoneOpsCosts(unittest.TestCase):

    def test_costs_mentions_cost_drivers(self):
        r = run_command("costs")
        output = r.stdout.lower()
        self.assertTrue(
            "cost" in output and ("driver" in output or "category" in output or "total" in output),
            "costs command should mention cost drivers or categories"
        )

    def test_costs_mentions_waste(self):
        r = run_command("costs")
        self.assertIn("waste", r.stdout.lower(), "costs command should mention waste candidates")


class TestCapstoneOpsEvidencePacket(unittest.TestCase):

    def test_evidence_packet_lists_required_categories(self):
        r = run_command("evidence-packet")
        output = r.stdout.lower()
        required_terms = [
            "service inventory",
            "postmortem",
            "executive summary",
            "risk register",
        ]
        for term in required_terms:
            self.assertIn(term, output, f"evidence-packet should list '{term}'")

    def test_evidence_packet_lists_18_items(self):
        r = run_command("evidence-packet")
        import re
        items = re.findall(r"\[ \] +\d+\.", r.stdout)
        self.assertGreaterEqual(len(items), 18, f"evidence-packet should list at least 18 items, found {len(items)}")


class TestCapstoneOpsReadinessScore(unittest.TestCase):

    def test_readiness_score_prints_score(self):
        r = run_command("readiness-score")
        output = r.stdout.lower()
        self.assertTrue(
            "score" in output or "readiness" in output,
            "readiness-score should print a score"
        )

    def test_readiness_score_contains_percentage(self):
        r = run_command("readiness-score")
        import re
        # Should contain a percentage like "85%" or "100%"
        self.assertRegex(r.stdout, r"\d+%", "readiness-score should contain a percentage")


class TestCapstoneOpsUnknownCommand(unittest.TestCase):

    def test_unknown_command_exits_nonzero(self):
        r = subprocess.run(
            [sys.executable, str(TOOL), "not-a-real-command"],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        self.assertNotEqual(r.returncode, 0, "unknown command should exit non-zero")


if __name__ == "__main__":
    unittest.main(verbosity=2)
