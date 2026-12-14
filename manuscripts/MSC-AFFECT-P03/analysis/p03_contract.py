"""P03-M0: normalized condition-level contract, synthetic tests only."""
from dataclasses import dataclass, replace
from math import isfinite
import unittest


@dataclass(frozen=True)
class Record:
    session: int
    condition: int
    order: int
    median_hit_rt_ms: float
    accuracy: float
    rsme: float


def validate_session_records(rows):
    """One participant at a time; require complete sessions, never impute."""
    keys, orders = set(), set()
    for r in rows:
        if r.session not in (1, 2, 3) or r.condition not in (0, 1, 2):
            raise ValueError("invalid session or condition")
        if r.order not in (1, 2, 3):
            raise ValueError("unknown condition order")
        key, order = (r.session, r.condition), (r.session, r.order)
        if key in keys or order in orders:
            raise ValueError("duplicate condition or order")
        if not (isfinite(r.median_hit_rt_ms) and 0 < r.median_hit_rt_ms <= 2000
                and 0 <= r.accuracy <= 1 and 0 <= r.rsme <= 150):
            raise ValueError("invalid feature or label")
        keys.add(key)
        orders.add(order)
    if keys != {(s, c) for s in (1, 2, 3) for c in (0, 1, 2)}:
        raise ValueError("incomplete participant; report exclusion")
    return sorted(rows, key=lambda r: (r.session, r.order))


def validate_updates(choices, budget):
    """Conservative release: S2 labels available only before S3 predictions.

    S1 is initial training. S3 is held out. No repeated label charges.
    Choices are (session, condition, update_before_session) triples.
    This validates a log, not an actual learning policy.
    """
    if type(budget) is not int or not 0 <= budget <= 3:
        raise ValueError("invalid budget")
    if len(choices) > budget or len(set(choices)) != len(choices):
        raise ValueError("budget exceeded or duplicate label")
    if any(s != 2 or c not in (0, 1, 2) or t != 3 for s, c, t in choices):
        raise ValueError("label unavailable at update")
    return len(choices)


class SyntheticContractTests(unittest.TestCase):
    def setUp(self):
        self.rows = [Record(s, c, 3-c, 400.0, 0.9, 40.0)
                     for s in (1, 2, 3) for c in (0, 1, 2)]

    def test_order(self):
        self.assertEqual(validate_session_records(self.rows)[0].condition, 2)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate_session_records(self.rows + [self.rows[0]])

    def test_missing(self):
        with self.assertRaises(ValueError):
            validate_session_records(self.rows[:-1])

    def test_invalid_feature(self):
        with self.assertRaises(ValueError):
            validate_session_records([replace(self.rows[0], median_hit_rt_ms=float('nan'))] + self.rows[1:])

    def test_equal_budget(self):
        self.assertEqual(validate_updates([(2, 0, 3)], 1),
                         validate_updates([(2, 1, 3)], 1))

    def test_future_and_early_labels(self):
        for choice in [(3, 0, 3), (2, 0, 2)]:
            with self.assertRaises(ValueError):
                validate_updates([choice], 1)

    def test_budget_and_reuse(self):
        for choices, budget in [([(2, 0, 3), (2, 1, 3)], 1),
                                ([(2, 0, 3)] * 2, 2)]:
            with self.assertRaises(ValueError):
                validate_updates(choices, budget)


if __name__ == '__main__':
    unittest.main()
