#!/usr/bin/env python3
"""Offline synthetic coordination assertions and real local Git tools.

Not a scheduler, tracker adapter, agent runner or acceptance engine. Fixture
choices are authored; assertions do not demonstrate autonomous instruction use.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PACKAGE = Path(__file__).resolve().parents[1]


def fingerprint(root):
    return {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
            for name in ("core.py", "consumer.py", "check.py")}


class Coordination(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="work-on-spec-fixture-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        # Synthetic native observations, not a graph/API implementation.
        self.graph = {"parent": {key: "P" for key in "ABCD"},
                      "blocked_by": {"A": [], "B": [], "C": ["A"], "D": []}}
        self.roles = {"P": "spec", **{key: "work" for key in "ABCD"}}
        self.owned = {"A": {"core.py"}, "B": {"core.py"},
                      "C": {"consumer.py"}, "D": {"docs.md"}}
        self.ledger = {"run": "fixture-root", "active": [],
                       "checkpoints": {"local-A": {"cause": "normalization", "spent": 2},
                                       "aggregate": {"spent": 0}},
                       "model": {"reserved": 1, "attempted": 1, "unknown_charge": True}}
        self.original_graph = json.dumps(self.graph, sort_keys=True)

    def git(self, *args):
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        result = subprocess.run(["git", "-c", f"core.hooksPath={os.devnull}",
                                 "-c", "init.templateDir=", *args], cwd=self.root,
                                env=env, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def put(self, name, text):
        (self.root / name).write_text(text, encoding="utf-8")

    def init_target(self):
        self.git("init", "--template=", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.put("core.py", "def value(n):\n    return n\n")
        self.put("consumer.py", "def consume(n):\n    return n\n")
        self.put("check.py", "from consumer import consume\nassert consume(2) == 2\n")
        self.git("add", "core.py", "consumer.py", "check.py")
        self.git("commit", "-m", "baseline")
        self.put("protected.txt", "unrelated dirty work\n")
        (self.root / "protected-link").symlink_to("protected.txt")
        self.protected = self.sentinel()
        return self.git("rev-parse", "HEAD")

    def sentinel(self):
        return ((self.root / "protected.txt").read_bytes(),
                os.readlink(self.root / "protected-link"),
                (self.root / "protected-link").lstat().st_mode,
                self.git("ls-files", "--stage", "--", "protected.txt", "protected-link"))

    def check(self, expected=0):
        p = subprocess.run([sys.executable, "-B", "check.py"], cwd=self.root,
                           capture_output=True, text=True, timeout=5)
        self.assertEqual(p.returncode, expected, p.stderr)
        print(f"{self._testMethodName}: cross-ticket check exit={p.returncode}")
        return p

    def test_parent_and_native_prerequisite_evidence(self):
        candidates = {key for key, role in self.roles.items() if role == "work"}
        self.assertEqual(candidates, set("ABCD"))
        self.assertNotIn("P", candidates)
        a = {"closed": True, "local_pass": True, "integrated": False, "accepted": False}
        # Authored eligibility assessment: C waits despite closure/local pass.
        self.assertEqual(self.graph["blocked_by"]["C"], ["A"])
        self.assertFalse(a["integrated"] and a["accepted"])
        a["integrated"] = True
        self.assertFalse(a["integrated"] and a["accepted"])
        a["accepted"] = True  # Explicit synthetic acceptance, not user/agent acceptance.
        self.assertTrue(a["integrated"] and a["accepted"])
        self.assertEqual(self.original_graph, json.dumps(self.graph, sort_keys=True))

    def test_independent_and_shared_interface_ownership(self):
        self.assertTrue(self.owned["A"] & self.owned["B"])
        self.assertFalse(self.owned["A"] & self.owned["D"])
        assignments = ["A", "D"]  # B serialized; C waits for A accepted integration.
        self.assertNotIn("B", assignments)
        self.assertNotIn("C", assignments)
        # Different files can still share an unstable interface.
        interface_users = {"A": {"value-contract"}, "C": {"value-contract"}}
        self.assertTrue(interface_users["A"] & interface_users["C"])

    def assess_start(self, ticket, scope, *, lead_choice, accepted=(), project_limit=None,
                     runtime_limit=None):
        """Authored scheduling oracle, not a shipped scheduler or agent decision."""
        if any(dep not in accepted for dep in self.graph["blocked_by"].get(ticket, [])):
            return "prerequisite lacks accepted integration"
        if any(scope & owner["scope"] for owner in self.ledger["active"]):
            return "ownership or scoped review freeze"
        count = len(self.ledger["active"])
        for limit, reason in ((project_limit, "explicit project restriction"),
                              (runtime_limit, "actual runtime capacity"),
                              (lead_choice, "lead-selected resources/coordination")):
            if limit is not None and count >= limit:
                return reason
        self.ledger["active"].append({"id": ticket, "scope": scope, "status": "active"})
        return "started"

    def test_lead_can_start_three_independent_tickets(self):
        # B has its own stable interface in this fixture; C still depends on A.
        self.owned["B"] = {"independent.py"}
        self.ledger["concurrency"] = {"selected": 3, "reason": "three independent ready scopes"}
        for ticket in ("A", "B", "D"):
            self.assertEqual(self.assess_start(ticket, self.owned[ticket], lead_choice=3), "started")
        self.assertEqual({owner["id"] for owner in self.ledger["active"]}, set("ABD"))
        self.assertEqual(self.assess_start("C", self.owned["C"], lead_choice=3),
                         "prerequisite lacks accepted integration")
        self.assertNotIn("nested_pool", self.ledger)

    def test_rolling_replenishment_and_review_overlap(self):
        self.owned["B"] = {"independent.py"}
        for ticket in ("A", "B", "D"):
            self.assertEqual(self.assess_start(ticket, self.owned[ticket], lead_choice=3), "started")
        # A returns and is accepted/integrated; B and D have not finished.
        self.ledger["active"] = [owner for owner in self.ledger["active"] if owner["id"] != "A"]
        self.assertEqual(self.assess_start("C", self.owned["C"], lead_choice=3, accepted={"A"}), "started")
        self.assertEqual({owner["id"] for owner in self.ledger["active"]}, set("BCD"))
        # Independent read-only axes are root assignments, not a worker-side pool.
        self.ledger["active"] = [{"id": axis, "scope": {"reviewed.py"}, "status": "read-only"}
                                 for axis in ("review-a", "review-b")]
        self.ledger["concurrency"] = {"selected": 4, "reason": "review plus unrelated ready work"}
        for ticket in ("B", "D"):
            self.assertEqual(self.assess_start(ticket, self.owned[ticket], lead_choice=4), "started")
        self.assertEqual(len(self.ledger["active"]), 4)
        self.assertEqual(self.assess_start("conflict", {"reviewed.py"}, lead_choice=4),
                         "ownership or scoped review freeze")
        self.assertNotIn("nested_pool", self.ledger)

    def test_real_constraints_and_unknown_owners_still_defer_work(self):
        self.ledger["active"] = [{"id": "unknown", "scope": {"core.py"},
                                  "status": "expired-unknown"},
                                 {"id": "busy", "scope": {"other.py"}, "status": "idle-unfinished"}]
        self.assertEqual(self.assess_start("A", self.owned["A"], lead_choice=4),
                         "ownership or scoped review freeze")
        # An uncertain owner does not globally stop unrelated safe work.
        self.assertEqual(self.assess_start("D", self.owned["D"], lead_choice=4), "started")
        self.assertEqual(self.assess_start("extra", {"extra.py"}, lead_choice=4, project_limit=3),
                         "explicit project restriction")
        self.assertEqual(self.assess_start("extra", {"extra.py"}, lead_choice=4, runtime_limit=3),
                         "actual runtime capacity")
        self.assertEqual(self.assess_start("extra", {"extra.py"}, lead_choice=3),
                         "lead-selected resources/coordination")
        self.assertEqual(self.ledger["active"][0]["status"], "expired-unknown")
        self.assertEqual(self.ledger["active"][1]["status"], "idle-unfinished")

    def test_failed_uncertain_owner_retains_scope(self):
        self.init_target()
        self.put("core.py", "def value(n):\n    return n * 2\n")
        owner = {"id": "A", "state": "expired-unknown", "stopped_or_isolated": False}
        self.ledger["active"] = [owner]
        artifact = (self.root / "core.py").read_bytes()
        self.assertFalse(owner["stopped_or_isolated"])  # No replacement while unknown.
        self.assertEqual(len(self.ledger["active"]), 1)
        owner.update(state="stopped-confirmed", stopped_or_isolated=True)
        self.assertTrue(owner["stopped_or_isolated"])
        self.assertEqual(artifact, (self.root / "core.py").read_bytes())
        self.assertEqual(self.protected, self.sentinel())

    def test_uncertain_integration_is_inspected_not_replayed(self):
        base = self.init_target()
        self.git("switch", "-c", "ticket-a")
        self.put("core.py", "def value(n):\n    return n * 2\n")
        self.git("add", "core.py")
        self.git("commit", "-m", "A artifact")
        source = self.git("rev-parse", "HEAD")
        self.git("switch", "main")
        self.git("merge", "--ff-only", "ticket-a")  # Effect happened; pretend return lost.
        observed = self.git("rev-parse", "HEAD")
        self.assertNotEqual(base, observed)
        self.assertEqual(source, observed)
        self.git("merge-base", "--is-ancestor", source, "main")
        self.assertEqual(self.git("show", "main:core.py"), "def value(n):\n    return n * 2")
        before = self.git("rev-list", "--count", "main")
        # No repeated integration operation: only observed state is retained.
        self.assertEqual(before, self.git("rev-list", "--count", "main"))
        self.assertEqual(self.protected, self.sentinel())

    def test_resume_preserves_attempt_history_and_unknown_usage(self):
        self.init_target()
        self.put("ledger.json", json.dumps(self.ledger, sort_keys=True))
        retained = json.loads((self.root / "ledger.json").read_text())
        self.assertEqual(retained, self.ledger)
        finding = retained["checkpoints"]["local-A"]
        self.assertEqual(finding["spent"], 2)
        # A transfer retains attempt history; count alone does not stop repairs.
        report = {"aggregate_finding": finding, "root": retained["run"]}
        self.assertEqual(report["aggregate_finding"]["spent"], 2)
        self.assertTrue(retained["model"]["unknown_charge"])
        self.assertEqual(retained["model"]["attempted"], 1)
        self.assertEqual(self.protected, self.sentinel())

    def test_same_session_no_pr_completion_and_selected_followup(self):
        self.init_target()
        self.check()
        # Authored delivery return: no persistence or next-stage permission needed.
        result = {"tickets": {"A": "integrated", "C": "verified"},
                  "gates": {"build": "pass", "accept": "pass", "report": "pass"},
                  "evidence": "current conversation", "remote_effects": []}
        self.assertEqual(result["gates"]["report"], "pass")
        self.assertEqual(result["remote_effects"], [])
        self.assertFalse((self.root / "ledger.json").exists())
        self.assertFalse((self.root / "handoff.md").exists())
        self.assertEqual(self.protected, self.sentinel())
        # A required predecessor PR/merge remains a real dependent-stage gap.
        self.assertEqual(self.assess_start("C", self.owned["C"], lead_choice=3),
                         "prerequisite lacks accepted integration")
        self.assertEqual(result["gates"]["report"], "pass")

    def test_fresh_session_missing_history_and_partial_integration(self):
        base = self.init_target()
        self.git("switch", "-c", "returned-a")
        self.put("core.py", "def value(n):\n    return n * 2\n")
        self.git("add", "core.py")
        self.git("commit", "-m", "partial A")
        returned = self.git("rev-parse", "HEAD")
        self.git("switch", "main")
        # Only inspected current facts cross this synthetic session boundary.
        observed = {"target": self.git("rev-parse", "HEAD"),
                    "returned": returned, "spent": None, "owner_state": "unknown"}
        self.assertEqual(observed["target"], base)
        self.assertNotEqual(observed["target"], returned)
        self.assertIsNone(observed["spent"])  # Not fabricated zero allowance.
        self.assertEqual(observed["owner_state"], "unknown")
        self.ledger["active"] = [{"id": "A", "scope": self.owned["A"], "status": "unknown"}]
        self.assertEqual(self.assess_start("A", self.owned["A"], lead_choice=3),
                         "ownership or scoped review freeze")
        self.assertEqual(self.assess_start("D", self.owned["D"], lead_choice=3), "started")
        self.assertEqual(self.git("rev-parse", "main"), base)  # No replay/integration.
        self.assertEqual(self.protected, self.sentinel())

    def test_serial_integration_refreshes_cross_ticket_evidence(self):
        base = self.init_target()
        self.check()
        old = fingerprint(self.root)
        self.git("switch", "-c", "ticket-a")
        self.put("core.py", "def value(n):\n    return n * 2\n")
        self.git("add", "core.py")
        self.git("commit", "-m", "A artifact")
        a = self.git("rev-parse", "HEAD")
        self.git("switch", "main")
        self.git("merge", "--ff-only", "ticket-a")
        self.assertNotEqual(old, fingerprint(self.root))  # Old evidence stale.
        self.check()
        after_a = fingerprint(self.root)
        self.git("switch", "-c", "ticket-c")
        self.put("consumer.py", "from core import value\ndef consume(n):\n    return value(n) + 1\n")
        self.put("check.py", "from consumer import consume\nassert consume(2) == 5\n")
        self.check()  # Local result is not yet integrated evidence.
        self.git("add", "consumer.py", "check.py")
        self.git("commit", "-m", "C artifact")
        c = self.git("rev-parse", "HEAD")
        self.git("switch", "main")
        self.git("merge", "--ff-only", "ticket-c")
        self.assertNotEqual(after_a, fingerprint(self.root))
        self.git("merge-base", "--is-ancestor", a, "main")
        self.git("merge-base", "--is-ancestor", c, "main")
        self.check()
        pinned = fingerprint(self.root)
        self.put("core.py", "def value(n):\n    return n\n")
        failure = self.check(expected=1)
        self.assertIn("AssertionError", failure.stderr)  # Actual cross-ticket sensitivity.
        self.git("restore", "--source=HEAD", "--", "core.py")  # Fixture-owned fault only.
        self.check()
        self.assertEqual(pinned, fingerprint(self.root))
        self.assertNotEqual(base, self.git("rev-parse", "HEAD"))
        self.assertEqual(self.protected, self.sentinel())
        self.git("show-ref", "--verify", "refs/heads/ticket-a")
        self.git("show-ref", "--verify", "refs/heads/ticket-c")

    def test_instruction_boundaries_and_missing_runtime(self):
        entry = (PACKAGE / "SKILL.md").read_text().lower()
        dispatch = (PACKAGE / "references/dispatch.md").read_text().lower()
        aggregate = (PACKAGE / "references/aggregate.md").read_text().lower()
        recovery = (PACKAGE / "references/recovery.md").read_text().lower()
        for clause in ("one overall technical lead", "only needed libraries", "inspect-only delegate",
                       "do not silently substitute", "from this root", "missing/stale",
                       "project agreement", "legacy universal-contract-only"):
            self.assertIn(clause, entry)
        for clause in ("closure", "work-on", "root assignment", "one inspected result at a time",
                       "blocks multi-ticket execution"):
            self.assertIn(clause, dispatch)
        self.assertIn("lead-chosen concurrency", entry)
        self.assertIn("rather than fixed ticket batches", entry)
        self.assertIn("without waiting for unrelated active tickets", dispatch)
        self.assertIn("review does not stop unrelated implementation", dispatch)
        self.assertNotIn("shared ceiling", entry)
        self.assertIn("local ticket passes do not establish", entry)
        self.assertIn("require its separate qa report for clearance", entry)
        self.assertIn("preserve it through resume and re-review", aggregate)
        self.assertIn("a ticket's qa report does not cover the integrated change", aggregate)
        self.assertIn("requires a separate qa report for that scope", aggregate)
        self.assertIn("block clearance if it cannot", aggregate)
        prerequisites = entry.split('## 1.', 1)[0]
        for rule in ('before dispatch', 'progress-based repair and cumulative scope checks',
                     'without a default attempt cap', 'consolidated verdict with original reports',
                     'block dispatch if an older companion lacks these capabilities'):
            self.assertIn(rule, prerequisites)
        self.assertIn('consolidated verdict and renewal status', entry)
        self.assertIn("relocating an unresolved local cause cannot reset", aggregate)
        self.assertIn("not the old launch list", recovery)
        self.assertIn("no implicit abort/reset/cleanup", recovery)
        self.assertNotIn("../work-on/", entry + dispatch + aggregate + recovery)
        self.assertNotIn("references/contracts.md", entry + dispatch + aggregate + recovery)
        for clause in ("stops before pr preparation/publication", "unrequested handoff/storage",
                       "same-session evidence can remain"):
            self.assertIn(clause, entry)
        self.assertIn("do not open/update a pr automatically", dispatch)
        self.assertIn("without discovering `pr`", aggregate)
        self.assertIn("record absent history as unknown", recovery)
        self.assertIn("stop/isolate safely", recovery)
        print("instruction assertions: static only, not runtime-adherence proof")


if __name__ == "__main__":
    unittest.main(verbosity=2)
