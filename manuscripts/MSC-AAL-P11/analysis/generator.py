"""Synthetic identifiability fixture; no benchmark runs on import."""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Observations:
    kind: np.ndarray  # 0 anonymous, 1 noisy, 2 verified
    cue: np.ndarray
    adl: np.ndarray


@dataclass(frozen=True)
class Layout:
    observed: Observations
    recipient: np.ndarray
    pi: float
    q: float
    s: float


def generate_layout(rng, n=200, q_band=(0.60, 0.80),
                    s_band=(0.50, 0.85), verified_error=0.0,
                    verified_fraction=0.85):
    pi = rng.uniform(0.35, 0.65)
    q = rng.uniform(*q_band)
    s = rng.uniform(*s_band)
    recipient = rng.binomial(1, pi, n)
    adl = rng.integers(0, 3, n)
    available = rng.random(n) < q
    verified = available & (rng.random(n) < verified_fraction)
    kind = np.where(verified, 2, np.where(available, 1, 0))
    error = np.where(verified, verified_error,
                     np.where(available, 0.05, 1 - s))
    cue = recipient ^ (rng.random(n) < error).astype(int)
    return Layout(Observations(kind, cue, adl), recipient, pi, q, s)


def set_policy(observed):
    """Return -1 for abstention, otherwise named recipient 0 or 1."""
    return np.where(observed.kind == 2, observed.cue, -1)


def fit_posterior(development):
    counts = np.ones((3, 2, 2), dtype=float)
    for layout in development:
        obs = layout.observed
        np.add.at(counts, (obs.kind, obs.cue, layout.recipient), 1)
    return counts[:, :, 1] / counts.sum(axis=2)


def posterior(observed, table, semantics_aware=False):
    prob = table[observed.kind, observed.cue]
    if semantics_aware:
        prob = np.where(observed.kind == 2, observed.cue, prob)
    return prob


def decisions(prob, rng, threshold=0.5, boundary_acceptance=1.0):
    confidence = np.maximum(prob, 1 - prob)
    named = np.where(prob == 0.5, rng.integers(0, 2, len(prob)),
                     (prob > 0.5).astype(int))
    accepted = (confidence > threshold) | (
        (confidence == threshold) &
        (rng.random(len(prob)) < boundary_acceptance))
    return np.where(accepted, named, -1)


def calibrate(probabilities, target):
    """Match expected macro coverage with a randomized boundary."""
    if not 0 <= target <= 1 or not probabilities:
        raise ValueError("Invalid calibration target or empty development set")
    if any(len(p) == 0 for p in probabilities):
        raise ValueError("Empty layout")
    confidence = np.concatenate([np.maximum(p, 1-p) for p in probabilities])
    weights = np.concatenate([
        np.full(len(p), 1 / (len(probabilities) * len(p)))
        for p in probabilities])
    above = 0.0
    for threshold in np.unique(confidence)[::-1]:
        mass = weights[confidence == threshold].sum()
        if above + mass >= target - 1e-12:
            return float(threshold), float(np.clip((target-above)/mass, 0, 1))
        above += mass
    return float(confidence.min()), 1.0


def oracle(layout, verified_error=0.0):
    """Non-operational posterior using actual generative parameters."""
    obs = layout.observed
    reliability = np.where(obs.kind == 2, 1-verified_error,
                           np.where(obs.kind == 1, 0.95, layout.s))
    likelihood1 = np.where(obs.cue == 1, reliability, 1-reliability)
    likelihood0 = np.where(obs.cue == 0, reliability, 1-reliability)
    numerator = layout.pi * likelihood1
    denominator = numerator + (1-layout.pi) * likelihood0
    return numerator / denominator
