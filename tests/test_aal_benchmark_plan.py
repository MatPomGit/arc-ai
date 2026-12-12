"""Preparation only: small unit fixtures, no evaluation runs."""
from collections import Counter
from dataclasses import replace
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P01/analysis"))
from aal_p01 import Commit, Expected, FaultPlan
from comparators import (Budget, Event, Recovery, ResourceLimit, Scenario, recovery_measure,
                         run_fixture, run_record)
from benchmark_plan import records, register, schedule, transition


class PlanTests(unittest.TestCase):
    def test_schedule(self):
        a = list(schedule(network=3, gateway=5, heldout=2, development=2))
        self.assertEqual(a, list(schedule(network=3, gateway=5, heldout=2, development=2)))
        self.assertEqual(Counter(p.stratum for p in a), dict(network=3, gateway=5, combined=2, development=2))
        self.assertEqual(len({(p.stage, p.index) for p in a}), len(a))
        self.assertEqual(len({p.scenario().seed for p in a}), len(a))
        self.assertTrue(all(p.family == "combined" for p in a if p.stage == "heldout"))
        self.assertTrue(all(p.scenario().probes for p in a))

    def test_durable_pair_and_interrupted_run(self):
        p = next(schedule(development=1, network=0, gateway=0, heldout=0))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "runs.db"
            register(path, p, "a"*40)
            with self.assertRaises(sqlite3.IntegrityError):
                register(path, p, "a"*40)
            transition(path, p, "local")
            self.assertEqual([r[4] for r in records(path)], ["planned", "running"])
            self.assertIsNone(records(path)[1][5])
            with self.assertRaises(ValueError):
                transition(path, p, "local")
            def fail(*args):
                raise RuntimeError("fixture")
            result = run_record(p.scenario(), "local", "a"*40, runner=fail)
            with self.assertRaises(ValueError):
                transition(path, p, "local", result=dict(result, n=0))
            transition(path, p, "local", result=result)
            self.assertEqual(records(path)[1][5]["status"], "unclassified_failure")
            self.assertIsNone(records(path)[1][5]["misses"])
            with self.assertRaises(ValueError):
                transition(path, p, "local", result=result)
            with self.assertRaises(ValueError):
                transition(path, replace(p, root=1), "cloud")

    def test_recovery_inclusive_and_reset(self):
        work = (Expected("a",  "normal", 0, 1000),)
        probes = tuple(Expected(str(i), "alert", 1000*i, 1000*i+1000) for i in range(1, 21))
        commits = [Commit("a", "normal", 1000)] + [Commit(e.event_id, e.payload, e.deadline_ms)
                    for e in probes if e.event_id != "5"]
        self.assertEqual(recovery_measure(work, probes, commits, 1000, 22000), Recovery(15000, False))
        self.assertEqual(recovery_measure(work, probes, commits[1:], 1000, 22000), Recovery(21000, True))
        self.assertEqual(recovery_measure(work, probes, commits, 1000, 22000, complete=False), Recovery(None, None))

    def test_probes_separate_denominator(self):
        s = Scenario("development", 0, 1, "fixture", (Event("a", 0, (49, 0)),),
                     FaultPlan(outages=((0, 2000),)), duration_ms=1000, probes=True)
        for arm in ("local", "cloud"):
            r = run_fixture(s, arm)
            self.assertEqual(r.assessment.n, 1)
            self.assertEqual(r.assessment.unreconciled, 0)
            self.assertTrue(r.assessment.contract_ok)
            self.assertFalse(r.privacy_violations)
            self.assertEqual(len(r.commits), 301)
            self.assertFalse(r.recovery.censored)
            self.assertGreaterEqual(r.recovery.elapsed_ms, 9000)

    def test_restoration_of_persistent_loss(self):
        s = Scenario("development", 0, 1, "fixture", (Event("a", 0, (49, 0)),),
                     loss_ppm=1000000, duration_ms=1000, probes=True)
        r = run_fixture(s, "cloud")
        self.assertEqual((r.assessment.n, r.assessment.misses, r.assessment.unreconciled), (1, 1, 0))
        self.assertFalse(r.recovery.censored)

    def test_resource_guards(self):
        s = Scenario("development", 0, 1, "fixture", (Event("a", 0, (49, 0)),), duration_ms=1000)
        for arm in ("local", "cloud"):
            r = run_fixture(s, arm)
            self.assertGreaterEqual(r.peak_state, 2)
            self.assertGreaterEqual(r.peak_queue, 1)
            for b in (Budget(state_limit=1), Budget(queue_limit=1)):
                with self.assertRaises(ResourceLimit):
                    run_fixture(s, arm, b)
                record = run_record(s, arm, "a"*40, b)
                self.assertEqual(record["status"], "unclassified_failure")
                self.assertIsNone(record["misses"])


if __name__ == "__main__":
    unittest.main()
