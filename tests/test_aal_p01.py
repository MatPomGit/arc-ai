"""Hand-calculated synthetic unit fixtures, not a comparative benchmark."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P01/analysis"))
from aal_p01 import Assessment, Commit, Disposition, Expected, FaultPlan, assess


class OracleTests(unittest.TestCase):
    def evaluate(self, commits=(), admitted=("a",), dispositions=None, complete=True, rejected=()):
        return assess([Expected("a", "A", 0, 1000)], commits, admitted,
                      dispositions or {}, 301000, rejected=rejected, observation_complete=complete)

    def test_deadline_and_horizon(self):
        for t, misses, loss in [(0, 0, 0), (1000, 0, 0), (1001, 1, 0),
                                (301000, 1, 0), (301001, 1, 1)]:
            with self.subTest(t=t):
                result = self.evaluate([Commit("a", "A", t)], dispositions={"a": Disposition("failed")} if t > 301000 else {})
                self.assertEqual((result.misses, result.unreconciled), (misses, loss))
                self.assertTrue(result.contract_ok)

    def test_rejection_retained_in_denominator(self):
        result = self.evaluate(admitted=(), rejected=("a",))
        self.assertEqual(result, Assessment(1, 1, 1, (), True))

    def test_wrong_then_correct_not_filtered(self):
        result = self.evaluate([Commit("a", "B", 200), Commit("a", "A", 300)])
        self.assertEqual(result, Assessment(1, 0, 0, ("duplicate:a", "incorrect:a"), True))
        self.assertFalse(result.contract_ok)

    def test_wrong_only(self):
        result = self.evaluate([Commit("a", "B", 200)], dispositions={"a": Disposition("failed")})
        self.assertEqual((result.misses, result.unreconciled, result.violations), (1, 1, ("incorrect:a",)))

    def test_unknown_and_duplicate(self):
        result = self.evaluate([Commit("b", "B", 200), Commit("a", "A", 300), Commit("a", "A", 400)])
        self.assertEqual(result.violations, ("duplicate:a", "unknown:b"))

    def test_accounted_pending_and_failure(self):
        for disposition in (Disposition("pending", recoverable=True), Disposition("failed")):
            with self.subTest(disposition=disposition):
                result = self.evaluate(admitted=["a"], dispositions={"a": disposition})
                self.assertTrue(result.contract_ok)
                self.assertEqual((result.misses, result.unreconciled), (1, 1))

    def test_silent_loss(self):
        for record in ({}, {"a": Disposition("pending")}, {"a": Disposition("failed", durable=False)}):
            with self.subTest(record=record):
                self.assertEqual(self.evaluate(admitted=["a"], dispositions=record).violations, ("silent_loss:a",))

    def test_false_completion(self):
        result = self.evaluate(admitted=["a"], dispositions={"a": Disposition("completed")})
        self.assertIn("false_completion:a", result.violations)
        self.assertFalse(result.contract_ok)

    def test_incomplete_observation_is_not_pass(self):
        result = self.evaluate(complete=False)
        self.assertIsNone(result.misses)
        self.assertIsNone(result.unreconciled)
        self.assertFalse(result.contract_ok)

    def test_earliest_correct_and_common_denominator(self):
        result = assess([Expected("a", "A", 0, 1000), Expected("b", "B", 0, 1000)],
                        [Commit("a", "A", 1200), Commit("a", "A", 900)], ["a"], {},
                        301000, rejected=["b"], observation_complete=True)
        self.assertEqual((result.n, result.misses, result.unreconciled), (2, 1, 1))

    def test_invalid_expected_trace(self):
        for expected in ([], [Expected("a", "A", 0, 301001)], [Expected("a", "A", 0, 1)] * 2):
            with self.subTest(expected=expected), self.assertRaises(ValueError):
                assess(expected, [], [], {}, 301000, rejected=[], observation_complete=True)

    def test_commit_before_generation(self):
        result = assess([Expected("a", "A", 100, 1100)], [Commit("a", "A", 99)], ["a"], {"a": Disposition("failed")},
                        301000, rejected=[], observation_complete=True)
        self.assertEqual((result.misses, result.violations), (1, ("incorrect:a",)))

    def test_unaccounted_ingress_is_not_rejection(self):
        result = self.evaluate(admitted=())
        self.assertEqual(result, Assessment(1, 1, 1, ("unaccounted_ingress:a",), True))

    def test_false_completion_without_admission(self):
        result = self.evaluate(admitted=(), rejected=["a"], dispositions={"a": Disposition("completed")})
        self.assertEqual(result.violations, ("disposition_without_admission:a", "false_completion:a"))

    def test_unknown_disposition(self):
        result = self.evaluate(admitted=(), rejected=["a"], dispositions={"b": Disposition("completed")})
        self.assertEqual(result.violations, ("false_completion:b", "unknown_disposition:b"))

    def test_commit_without_admission(self):
        result = self.evaluate([Commit("a", "A", 100)], admitted=(), rejected=["a"])
        self.assertEqual(result, Assessment(1, 0, 0, ("commit_without_admission:a",), True))
        self.assertFalse(result.contract_ok)

    def test_conflicting_ingress(self):
        result = self.evaluate([Commit("a", "A", 100)], rejected=["a"])
        self.assertEqual(result.violations, ("conflicting_ingress:a",))

    def test_unknown_ingress(self):
        result = self.evaluate(admitted=["b"], rejected=["a", "c"])
        self.assertEqual(result.violations, ("unknown_admission:b", "unknown_rejection:c"))

    def test_incomplete_ingress_observation(self):
        result = self.evaluate(admitted=(), complete=False)
        self.assertEqual(result, Assessment(1, None, None, (), False))


class FaultTests(unittest.TestCase):
    def test_deterministic_network(self):
        plan = FaultPlan(outages=((10, 20),), drops=frozenset({"drop"}),
                         duplicates=frozenset({"dup"}), extra_delay_ms=2)
        for _ in range(2):
            self.assertEqual(plan.deliveries("drop", 0, 1), ())
            self.assertEqual(plan.deliveries("dup", 0, 1), (3, 3))
            self.assertEqual(plan.deliveries("x", 7, 1), ())
            self.assertEqual(plan.deliveries("x", 20, 1), (23,))

    def test_restart_discards_inflight_preserves_durable(self):
        plan = FaultPlan(restarts=(10,))
        self.assertEqual(plan.deliveries("a/1", 8, 2), ())
        durable = {"a": "A"}
        self.assertEqual(plan.recover(10, durable, {"a/1": "A"}), (durable, {}))
        self.assertEqual(plan.deliveries("a/2", 10, 2), (12,))
        result = assess([Expected("a", "A", 0, 10)], [Commit("a", "A", 12)], ["a"],
                        {"a": Disposition("completed")}, 100, rejected=[], observation_complete=True)
        self.assertEqual((result.misses, result.unreconciled, result.contract_ok), (1, 0, True))

    def test_invalid_fault_schedule(self):
        with self.assertRaises(ValueError):
            FaultPlan(outages=((20, 10),))
        with self.assertRaises(ValueError):
            FaultPlan().deliveries("a", 0, -1)
        with self.assertRaises(ValueError):
            FaultPlan().recover(10, {}, {})


if __name__ == "__main__":
    unittest.main()
