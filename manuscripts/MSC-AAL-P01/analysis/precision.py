"""T04 planning only: synthetic scenario-pair differences, not architecture data.
Requires Python >=3.12 (stdlib Random.binomialvariate). Output is deterministic.
"""
import argparse
import csv
import math
import random
import sys

WEIGHTS = (0.25, 0.75)
SIZES = (200, 800, 3200, 8200)
ALPHA = 0.05
DELTA = 0.02  # illustrative planning threshold, not an approved SESOI
# Each pair of probabilities is P(D=-1), P(D=+1); remaining mass at zero.
MODELS = {
    "zero": (((0., 0.), (0., 0.)), 1),
    "rare_null": (((.005, .005), (.005, .005)), 1),
    "rare_alt": (((.02, .005), (.02, .005)), 1),
    "near_threshold": (((.04, .01), (.04, .01)), 1),
    "heterogeneous_null": (((.16, .04), (.04, .08)), 1),
    "moderate_alt": (((.17, .03), (.05, .03)), 1),
    "strong_alt": (((.24, .04), (.07, .03)), 1),
    "clustered_null": (((.16, .04), (.04, .08)), 5),
}


def allocation(n):
    if n <= 0 or n % 20:
        raise ValueError("n must be a positive multiple of 20")
    return n // 4, 3 * n // 4


def hoeffding(ns, alpha=ALPHA):
    return math.sqrt(2 * math.log(2 / alpha) * sum(w*w/n for w, n in zip(WEIGHTS, ns)))


def counts(rng, n, minus, plus):
    m = rng.binomialvariate(n, minus)
    p = rng.binomialvariate(n-m, plus/(1-minus)) if minus < 1 else 0
    return m, p


def estimate(rows, ns):
    return sum(w*(p-m)/n for w, (m, p), n in zip(WEIGHTS, rows, ns))


def bootstrap(rng, rows, ns, draws):
    values = sorted(estimate([counts(rng, n, m/n, p/n) for (m, p), n in zip(rows, ns)], ns)
                    for _ in range(draws))
    return tuple(values[math.ceil(q*draws)-1] for q in (ALPHA/2, 1-ALPHA/2))


def simulate(model, n, reps, draws, rng):
    probs, cluster = MODELS[model]
    ns = allocation(n)
    truth = sum(w*(p-m) for w, (m, p) in zip(WEIGHTS, probs))
    half = hoeffding(ns)  # intentionally naive when cluster > 1
    errors, squares, constant = 0., 0., 0
    totals = [[0., 0., 0., 0.] for _ in range(2)]
    for _ in range(reps):
        rows = [tuple(cluster*c for c in counts(rng, size//cluster, *prob))
                for size, prob in zip(ns, probs)]
        point = estimate(rows, ns)
        errors += point-truth
        squares += (point-truth)**2
        constant += any(m == size or p == size or m+p == 0 for (m, p), size in zip(rows, ns))
        intervals = (bootstrap(rng, rows, ns, draws), (max(-1., point-half), min(1., point+half)))
        for total, (lo, hi) in zip(totals, intervals):
            for i, value in enumerate((lo-1e-12 <= truth <= hi+1e-12, hi-lo, hi < -1e-12, hi < -DELTA-1e-12)):
                total[i] += value
    return [model, n, cluster, truth, errors/reps, math.sqrt(squares/reps), constant/reps,
            *[x/reps for total in totals for x in total]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261212)
    parser.add_argument("--reps", type=int, default=300)
    parser.add_argument("--draws", type=int, default=199)
    args = parser.parse_args()
    if args.reps <= 0 or args.draws < 40:
        parser.error("positive reps and at least 40 bootstrap draws required")
    rng = random.Random(args.seed)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["model", "n", "cluster", "truth", "bias", "rmse", "constant_stratum",
                     "boot_coverage", "boot_width", "boot_stat", "boot_practical",
                     "hoeff_coverage", "hoeff_width", "hoeff_stat", "hoeff_practical"])
    for model in MODELS:
        for n in SIZES:
            row = simulate(model, n, args.reps, args.draws, rng)
            writer.writerow([f"{v:.6f}" if isinstance(v, float) else v for v in row])


if __name__ == "__main__":
    main()
