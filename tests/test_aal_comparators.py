"""Preparation fixtures only; not primary or held-out architecture experiments."""
from dataclasses import replace
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P01/analysis"))
from aal_p01 import FaultPlan
from comparators import (Budget, Event, Scenario, Traffic, append_record, audit, expectations,
                         feature, generate, infer, run_fixture, run_record)


def fixture(faults=FaultPlan(), events=None):
    if events is None:
        events = (Event("a", 0, (49, 999)), Event("b", 100, (50, 888)))
    return Scenario("development", 0, 7, "fixture", events, faults, duration_ms=1000)


class ComparatorTests(unittest.TestCase):
    def test_feature_sufficiency_exhaustive(self):
        events = tuple(Event(str(x), 0, (x, nonce)) for x in range(100) for nonce in (x+1,))
        self.assertEqual([infer(feature(e)) for e in events], [e.payload for e in expectations(events)])

    def test_no_fault_equivalence(self):
        scenario = generate("development", 1, "none", duration_ms=2000)
        for arm in ("local", "cloud"):
            with self.subTest(arm=arm):
                result = run_fixture(scenario, arm)
                self.assertEqual({c.event_id: c.payload for c in result.commits},
                                 {e.event_id: e.payload for e in expectations(scenario.events)})
                self.assertEqual((result.assessment.misses, result.assessment.unreconciled), (0, 0))
                self.assertTrue(result.assessment.contract_ok)
                self.assertFalse(result.privacy_violations)
                self.assertLessEqual(result.peak_pending, Budget().capacity)

    def test_outage_and_retry(self):
        scenario = fixture(FaultPlan(outages=((0, 3000),)))
        local, cloud = (run_fixture(scenario, arm) for arm in ("local", "cloud"))
        self.assertEqual((local.assessment.misses, cloud.assessment.misses), (0, 2))
        for result in (local, cloud):
            self.assertEqual(result.assessment.unreconciled, 0)
            self.assertTrue(result.assessment.contract_ok)
            self.assertFalse(result.privacy_violations)

    def test_duplicate_delivery_and_lost_ack(self):
        plan = FaultPlan(drops=frozenset({"a/1/back"}),
                         duplicates=frozenset({"a/1/out", "a/2/out", "a/2/back"}))
        for arm in ("local", "cloud"):
            result = run_fixture(fixture(plan), arm)
            self.assertEqual(len(result.commits), 2)
            self.assertTrue(result.assessment.contract_ok)
            self.assertGreater(result.attempts, 2)

    def test_restart_before_and_after_effect(self):
        for restart in (5, 15, 35):
            for arm in ("local", "cloud"):
                with self.subTest(restart=restart, arm=arm):
                    result = run_fixture(fixture(FaultPlan(restarts=(restart,))), arm)
                    self.assertEqual(len(result.commits), 2)
                    self.assertEqual(result.assessment.unreconciled, 0)
                    self.assertTrue(result.assessment.contract_ok)

    def test_remote_inference_survives_gateway_restart(self):
        scenario = fixture(FaultPlan(restarts=(15,)), events=(Event("a", 0, (49, 0)),))
        result = run_fixture(scenario, "cloud")
        self.assertEqual([(t.time, t.purpose) for t in result.traffic],
                         [(0, "request"), (15, "request"), (20, "reply"), (35, "reply")])
        self.assertEqual([c.time_ms for c in result.commits], [45])
        self.assertTrue(result.assessment.contract_ok)
        self.assertFalse(result.privacy_violations)

    def test_remote_late_reply_after_timeout(self):
        scenario = fixture(events=tuple(Event(i, 0, (49, 0)) for i in "abcd"))
        result = run_fixture(scenario, "cloud", Budget(retry_ms=45))
        self.assertEqual([(t.time, dict(t.fields)["id"]) for t in result.traffic if t.purpose == "reply"],
                         [(20, "a"), (30, "b"), (40, "c"), (50, "d"), (65, "c"), (75, "d")])
        self.assertEqual([(c.event_id, c.time_ms) for c in result.commits],
                         [("a", 30), ("b", 40), ("c", 75), ("d", 85)])
        self.assertTrue(result.assessment.contract_ok)
        self.assertFalse(result.privacy_violations)

    def test_remote_arrival_after_gateway_timeout(self):
        scenario = fixture(events=(Event("a", 0, (49, 0)),))
        budget = Budget(link_ms=120000, retry_ms=100000)
        for arm, purpose in (("local", "ack"), ("cloud", "reply")):
            with self.subTest(arm=arm):
                result = run_fixture(scenario, arm, budget)
                self.assertEqual([t.time for t in result.traffic if t.purpose == purpose],
                                 [120010, 220000] if arm == "local" else [120010, 220010])
                self.assertEqual(len(result.commits), int(arm == "local"))
                self.assertTrue(result.assessment.contract_ok)
                self.assertFalse(result.privacy_violations)

    def test_remote_duplicate_attempt_after_restart(self):
        # Duplicate requests must not produce duplicate remote computation.
        scenario = fixture(FaultPlan(restarts=(15,)), events=(Event("a", 0, (49, 0)),))
        # Use the cloud-side deduplication path with a duplicated old request.
        plan = replace(scenario.faults, duplicates=frozenset({"a/1/out", "a/2/out"}))
        result = run_fixture(replace(scenario, faults=plan), "cloud")
        self.assertEqual([t.time for t in result.traffic if t.purpose == "reply"], [20, 35])
        self.assertEqual(len(result.commits), 1)
        self.assertTrue(result.assessment.contract_ok)

    def test_capacity_rejection(self):
        scenario = fixture(events=(Event("a", 0, (0, 1)), Event("b", 0, (99, 2))))
        for arm in ("local", "cloud"):
            result = run_fixture(scenario, arm, Budget(capacity=1))
            self.assertEqual(result.rejected, ("b",))
            self.assertEqual((result.assessment.n, result.assessment.misses, result.assessment.unreconciled), (2, 1, 1))
            self.assertTrue(result.assessment.contract_ok)

    def test_unreconciled_durable_pending(self):
        scenario = replace(fixture(), loss_ppm=1000000)
        result = run_fixture(scenario, "cloud")
        self.assertEqual((result.assessment.misses, result.assessment.unreconciled), (2, 2))
        self.assertTrue(result.assessment.contract_ok)

    def test_seed_partitions_and_replay(self):
        a = generate("primary", 3, "outage")
        self.assertEqual(a, generate("primary", 3, "outage"))
        self.assertEqual(a.checksum, generate("primary", 3, "outage").checksum)
        other = [generate("development", 3, "outage"), generate("primary", 4, "outage"),
                 generate("heldout", 3, "combined")]
        self.assertEqual(len({s.seed for s in [a, *other]}), 4)
        self.assertEqual(len({s.checksum for s in [a, *other]}), 4)
        for stage in ("development", "primary"):
            with self.assertRaises(ValueError):
                generate(stage, 3, "combined")

    def test_disclosure_audit(self):
        scenario = fixture()
        good = Traffic(0, "gateway", "cloud", "request", (("id", "a"), ("feature", 4)))
        bad = [replace(good, destination="other"), replace(good, purpose="other"),
               replace(good, fields=good.fields + (("raw", 999),)),
               replace(good, fields=(("id", "a"), ("feature", 999))),
               replace(good, fields=good.fields + (("id", "a"),)),
               replace(good, fields=(("id", "unknown"), ("feature", 4))),
               replace(good, fields=(("id", "a"), ("feature", 49)))]
        self.assertEqual(audit([good, *bad], scenario.events), tuple(range(1, 8)))

    def test_manifest_keeps_failure_and_denominator(self):
        scenario = fixture()
        def fail(*args):
            raise RuntimeError("fixture failure")
        good = run_record(scenario, "local", "a"*40)
        bad = run_record(scenario, "cloud", "a"*40, runner=fail)
        self.assertEqual((good["status"], bad["status"]), ("ok", "unclassified_failure"))
        self.assertEqual(good["trace_sha256"], bad["trace_sha256"])
        self.assertEqual(bad["n"], 2)
        self.assertIsNone(bad["misses"])
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "runs.jsonl"
            append_record(p, good)
            append_record(p, bad)
            self.assertEqual([json.loads(l)["status"] for l in p.read_text().splitlines()],
                             ["ok", "unclassified_failure"])

    def test_replay_determinism(self):
        scenario = replace(fixture(), loss_ppm=100000, duplicate_ppm=100000)
        self.assertEqual(run_fixture(scenario, "cloud"), run_fixture(scenario, "cloud"))


if __name__ == "__main__":
    unittest.main()
