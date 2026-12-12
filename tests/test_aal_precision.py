"""T04 numerical contract tests; no architecture execution."""
import math
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P01/analysis"))
from precision import allocation, bootstrap, counts, estimate, hoeffding, simulate


class PrecisionTests(unittest.TestCase):
    def test_weighted_estimate(self):
        self.assertAlmostEqual(estimate([(1, 0), (0, 1)], (2, 4)), 0.0625)

    def test_proportional_allocation(self):
        self.assertEqual(allocation(200), (50, 150))
        with self.assertRaises(ValueError):
            allocation(201)

    def test_bound(self):
        self.assertAlmostEqual(hoeffding(allocation(200)), math.sqrt(2*math.log(40)/200))
        self.assertLessEqual(hoeffding(allocation(8200)), .03)
        self.assertGreater(hoeffding(allocation(3200)), .03)

    def test_zero_bootstrap(self):
        self.assertEqual(bootstrap(random.Random(3), [(0, 0), (0, 0)], (50, 150), 99), (0., 0.))

    def test_counts_extremes(self):
        self.assertEqual(counts(random.Random(3), 20, 1, 0), (20, 0))
        self.assertEqual(counts(random.Random(3), 20, 0, 1), (0, 20))

    def test_zero_model(self):
        row = simulate("zero", 200, 5, 99, random.Random(1))
        self.assertEqual(row[3:11], [0., 0., 0., 1., 1., 0., 0., 0.])
        self.assertEqual(row[11], 1.)
        self.assertEqual(row[13:], [0., 0.])

    def test_reproducibility(self):
        a = simulate("clustered_null", 200, 10, 99, random.Random(1))
        self.assertEqual(a, simulate("clustered_null", 200, 10, 99, random.Random(1)))
        self.assertEqual(a[2], 5)
        self.assertAlmostEqual(a[3], 0.)


if __name__ == "__main__":
    unittest.main()
