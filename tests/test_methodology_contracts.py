"""Finite analytical fixtures for prospective ARC-AI methodology, not benchmarks."""
import itertools
import json
from pathlib import Path
import math
import unittest
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from article_metadata import read_study


class MethodologyContracts(unittest.TestCase):
    def test_aal_p10_known_single_erasure(self):
        signatures = ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0))
        pairs = tuple(itertools.combinations(signatures, 2))
        feasible = []
        for k in range(4):
            for subset in itertools.combinations(range(3), k):
                multicover = all(sum(x[j] != y[j] for j in subset) >= 2
                                 for x, y in pairs)
                explicit = all(any(x[j] != y[j] for j in subset if j != erased)
                               for x, y in pairs for erased in (None, *subset))
                self.assertEqual(multicover, explicit)
                if explicit:
                    feasible.append(subset)
        self.assertEqual(feasible, [(0, 1, 2)])

    def test_aal_p11_observational_equivalence(self):
        for recipient in ("A", "B", None):
            coverage = float(recipient is not None)
            error = sum(recipient is not None and recipient != truth
                        for truth in ("A", "B")) / 2
            self.assertEqual(error, coverage / 2)

    def test_policy_p01_cost_threshold(self):
        reject_cost = 0.2
        for p in (0.0, 0.5, 0.8, 1.0):
            loss = 1 - p if p > 0.8 else reject_cost
            self.assertAlmostEqual(loss, min(1 - p, reject_cost))

    def test_policy_p02_bounded_missing_rewards(self):
        values = [(1 + a + b) / 4 for a, b in itertools.product((0, 1), repeat=2)]
        self.assertEqual((min(values), max(values)), (0.25, 0.75))

    def test_sync_p01_affine_duration(self):
        offset, scale = 2.0, 1.0001
        start, end = 10.0, 70.0
        first, last = offset + scale * start, offset + scale * end
        self.assertAlmostEqual((last - first) - (end - start), 0.006)
        self.assertAlmostEqual((last - first) / scale, end - start)

    def test_aal_p01_fixed_hoeffding_precision(self):
        self.assertEqual(math.ceil(2 * math.log(40) / 0.03**2), 8198)
        half_width = math.sqrt(2 * math.log(40) / 8200)
        self.assertLessEqual(half_width, 0.03)
        self.assertAlmostEqual(-0.02 - half_width, -0.049995445, places=9)


    @staticmethod
    def _plan(paper):
        folder = Path(__file__).resolve().parents[1] / "manuscripts" / paper
        return read_study(folder), (folder / "main.tex").read_text(encoding="utf-8")

    def test_p09_primary_is_validation_selected(self):
        plan, tex = self._plan("MSC-AAL-P09")
        self.assertIn(plan["outcomes"]["primary"]["definition"], tex)
        self.assertIn("held-out maximum", plan["outcomes"]["secondary"][0]["definition"])
        self.assertIn("never reselect", tex)
        self.assertFalse(plan["evidence"]["protocol_frozen"])

    def test_p10_minimum_sensor_count_not_empirical_threshold(self):
        plan, tex = self._plan("MSC-AAL-P10")
        self.assertIn(plan["outcomes"]["primary"]["name"].lower(), tex)
        self.assertIn("single known sensor erasure", tex)
        self.assertIn("at least two distinguishing sensors", tex)
        self.assertNotIn("Minimal sensor count at fixed sensitivity", tex)
        self.assertFalse(plan["evidence"]["protocol_frozen"])

    def test_p11_acceptance_coverage_and_oracle(self):
        plan, tex = self._plan("MSC-AAL-P11")
        self.assertIn(plan["outcomes"]["primary"]["definition"], tex)
        self.assertIn("true-posterior argmax", tex)
        self.assertIn("no universal superiority", plan["hypotheses"][0]["statement"])
        # One correct, one wrong, two abstentions.
        n, correct, wrong = 4, 1, 1
        acceptance = (correct + wrong) / n
        self.assertEqual((acceptance, correct / n, wrong / n, wrong / (correct + wrong)),
                         (0.5, 0.25, 0.25, 0.5))

    def test_p06_current_scope_is_synthetic(self):
        plan, tex = self._plan("MSC-AFFECT-P06")
        self.assertEqual(plan["study_type"], "simulation")
        self.assertIn(plan["research_question"], tex)
        self.assertIn("matched ungated performance-only controller", tex)
        self.assertIn("no human recordings or recruitment are authorized", tex)
        self.assertNotIn("randomized evidence of within-person", tex)
        self.assertFalse(plan["evidence"]["protocol_frozen"])


if __name__ == "__main__":
    unittest.main()
