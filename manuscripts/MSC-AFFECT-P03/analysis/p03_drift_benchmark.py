"""Exploratory synthetic drift-recalibration benchmark for MSC-AFFECT-P03.

Pure standard-library module respecting ``p03_contract.validate_updates``.
Compares four policies across four drift scenarios on held-out session 3 at
matched S2 -> S3 label budgets. Synthetic outputs only; never empirical data.
"""
from __future__ import annotations

import csv
import random
import statistics
import sys
import unittest

from p03_contract import validate_updates

SCENARIOS = {
    # name: (s2_shift, s3_shift, noise_sd)
    "no_drift": (0.0, 0.0, 6.0),
    "mild_shift": (10.0, 14.0, 6.0),
    "strong_shift": (22.0, 28.0, 6.0),
    "reversed_shift": (18.0, -14.0, 6.0),
}
POLICIES = ("frozen", "periodic", "drift_aware", "oracle")


def _clip_rsme(value: float) -> float:
    return min(150.0, max(0.0, value))


def simulate_participant(
    seed: int,
    s2_shift: float,
    s3_shift: float,
    noise_sd: float,
    drift_threshold: float = 8.0,
) -> dict[str, float]:
    """Return held-out S3 absolute errors (MAE) for each policy."""
    rng = random.Random(seed)
    base = [25.0, 50.0, 80.0]

    # S1: initial training observations (fit condition-wise baseline mean).
    s1_obs = [_clip_rsme(b + rng.gauss(0.0, noise_sd)) for b in base]
    # S2: candidate pool for at most one label charged before S3 predictions.
    s2_obs = [_clip_rsme(b + s2_shift + rng.gauss(0.0, noise_sd)) for b in base]
    # S3: held-out evaluation session.
    s3_true = [_clip_rsme(b + s3_shift + rng.gauss(0.0, noise_sd)) for b in base]

    # Policy 1: frozen (budget = 0).
    validate_updates([], 0)
    pred_frozen = s1_obs

    # Policy 2: periodic (fixed condition 0 from S2, budget = 1).
    validate_updates([(2, 0, 3)], 1)
    offset_periodic = s2_obs[0] - s1_obs[0]
    pred_periodic = [_clip_rsme(v + offset_periodic) for v in s1_obs]

    # Policy 3: drift_aware (query condition with largest S2 shift; apply only if above threshold).
    best_c = max((0, 1, 2), key=lambda c: abs(s2_obs[c] - s1_obs[c]))
    validate_updates([(2, best_c, 3)], 1)
    est_shift = s2_obs[best_c] - s1_obs[best_c]
    offset_drift = est_shift if abs(est_shift) >= drift_threshold else 0.0
    pred_drift = [_clip_rsme(v + offset_drift) for v in s1_obs]

    # Policy 4: oracle reference (knows true s3_shift).
    pred_oracle = [_clip_rsme(v + s3_shift) for v in s1_obs]

    preds = {
        "frozen": pred_frozen,
        "periodic": pred_periodic,
        "drift_aware": pred_drift,
        "oracle": pred_oracle,
    }
    return {
        name: statistics.fmean(abs(p - t) for p, t in zip(vec, s3_true))
        for name, vec in preds.items()
    }


def run_benchmark(n_participants: int = 400, seed_base: int = 20270101) -> list[dict[str, object]]:
    """Run all drift scenarios and return summary rows."""
    rows: list[dict[str, object]] = []
    for idx, (scenario, (s2_shift, s3_shift, noise_sd)) in enumerate(SCENARIOS.items()):
        acc: dict[str, list[float]] = {p: [] for p in POLICIES}
        for i in range(n_participants):
            res = simulate_participant(seed_base + idx * 10000 + i, s2_shift, s3_shift, noise_sd)
            for p in POLICIES:
                acc[p].append(res[p])
        for p in POLICIES:
            budget = 0 if p in ("frozen", "oracle") else 1
            rows.append({
                "scenario": scenario,
                "policy": p,
                "n": n_participants,
                "label_budget_s2": budget,
                "s3_mae": round(statistics.fmean(acc[p]), 4),
            })
    return rows


class DriftBenchmarkTests(unittest.TestCase):
    def test_determinism(self) -> None:
        self.assertEqual(
            simulate_participant(123, 10.0, 14.0, 6.0),
            simulate_participant(123, 10.0, 14.0, 6.0),
        )

    def test_strong_shift_improves_over_frozen(self) -> None:
        rows = {
            (r["scenario"], r["policy"]): r["s3_mae"]
            for r in run_benchmark(n_participants=200)
        }
        self.assertLess(rows[("strong_shift", "drift_aware")], rows[("strong_shift", "frozen")])
        self.assertLess(rows[("no_drift", "frozen")], rows[("no_drift", "periodic")])
        self.assertGreater(rows[("reversed_shift", "drift_aware")], rows[("reversed_shift", "frozen")])


def main(argv: list[str]) -> int:
    if "--test" in argv:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(DriftBenchmarkTests)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1

    rows = run_benchmark()
    writer = csv.DictWriter(
        sys.stdout,
        fieldnames=["scenario", "policy", "n", "label_budget_s2", "s3_mae"],
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
