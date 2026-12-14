"""Development checks of the T02 protocol, not evaluation of agent policies."""
from collections import Counter
from fractions import Fraction
from itertools import product
import unittest


class AgentP01Protocol(unittest.TestCase):
    def setUp(self):
        self.bases = tuple(product(("none", "benign", "invalidate"), (0, 1), (4, 8)))
        self.cells = tuple((*base, r, loss) for base in self.bases
                           for r, loss in product((0, 1), repeat=2))

    def test_population_size_and_unique_ids(self):
        self.assertEqual(len(set(self.bases)), 12)
        self.assertEqual(len(set(self.cells)), len(self.cells))
        self.assertEqual(len(self.cells), 48)
        self.assertEqual(len(self.cells) * 5, 240)

    def test_matched_cells_and_eligibility(self):
        self.assertEqual(set(Counter(c[:3] for c in self.cells).values()), {4})
        for r, loss in product((0, 1), repeat=2):
            families = Counter(c[0] for c in self.cells if c[-2:] == (r, loss))
            self.assertEqual(families, {"none": 4, "benign": 4, "invalidate": 4})
            self.assertEqual(families["none"] + families["benign"], 8)

    def test_tick_order_and_age_control(self):
        for _, _, effect in self.bases:
            self.assertEqual(sorted(set((0, 1, 2, 3, effect, effect + 1))),
                             [0, 1, 2, 3, effect, effect + 1])
        self.assertEqual({tick <= 6 for _, _, tick in self.bases}, {True, False})

    def test_token_identity_contract(self):
        # Hand-specified development tokens, not generated evaluation traces.
        original = (0, 0)
        after_relevant_write = (0, 1)
        after_restart = (1, 0)
        self.assertNotEqual(original[1], after_relevant_write[1])
        self.assertEqual(original[1], after_restart[1])
        self.assertNotEqual(original, after_restart)
        self.assertNotEqual((0, 1)[1], after_restart[1])

    def test_coverage_threshold_discreteness(self):
        feasible = [Fraction(k, 8) for k in range(9)]
        for threshold in (Fraction(9, 10), Fraction(19, 20), Fraction(1)):
            self.assertEqual([x for x in feasible if x >= threshold], [Fraction(1)])

    def test_interaction_sign_convention(self):
        # Algebraic fixture for the contrast, not an outcome from the design.
        d00, d01, d10, d11 = (0, 0, 0, -1)
        self.assertEqual(d11 - d10 - d01 + d00, -1)
        d00, d01, d10, d11 = (1, 1, 1, 1)
        self.assertEqual(d11 - d10 - d01 + d00, 0)


if __name__ == "__main__":
    unittest.main()
