"""Exact illustration of the scheduling contrast. No participant data or benchmark."""
from fractions import Fraction
from itertools import product
from collections import Counter
import unittest


def scores(y2, y3, y4, alarm):
    """Two equal rating codes per session; zero slope, unpenalized intercept."""
    y = (y2, y3, y4)
    initial = Fraction(4)
    early = (initial, (initial + y2) / 2, (initial + y2) / 2)
    late = (initial, initial, (initial + y3) / 2)
    candidate = early if alarm else late
    def mae(pred):
        return sum(abs(p-v) for p,v in zip(pred, y)) / 3
    return mae(early), mae(candidate)


def grid():
    counts = Counter()
    for y in product((4, 10, 16), repeat=3):
        for alarm in (False, True):
            early, candidate = scores(*y, alarm)
            delta = candidate - early
            counts[(alarm, (delta > 0) - (delta < 0))] += 1
    return counts


class TimingCases(unittest.TestCase):
    def test_equal_early_schedule(self):
        for y in product((4, 10, 16), repeat=3):
            early, candidate = scores(*y, True)
            self.assertEqual(early, candidate)

    def test_opposite_directions(self):
        self.assertEqual(scores(4, 10, 10, False), (Fraction(4), Fraction(3)))
        self.assertEqual(scores(10, 10, 10, False), (Fraction(4), Fraction(5)))

    def test_complete_grid(self):
        self.assertEqual(grid(), Counter({
            (False, -1): 6, (False, 0): 9, (False, 1): 12,
            (True, 0): 27,
        }))


if __name__ == "__main__":
    print("Finite artificial grid: (alarm, sign of delta) -> count", dict(sorted(grid().items())))
    unittest.main()
