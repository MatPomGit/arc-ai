import importlib.util
import sys
import unittest
from pathlib import Path
import numpy as np

path = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P11/analysis/generator.py"
spec = importlib.util.spec_from_file_location("p11_generator", path)
g = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = g
spec.loader.exec_module(g)


class TestP11(unittest.TestCase):
    def test_seed(self):
        def sample():
            return [g.generate_layout(np.random.default_rng(s))
                    for s in np.random.SeedSequence(123).spawn(2)]
        a, b = sample(), sample()
        np.testing.assert_array_equal(a[0].recipient, b[0].recipient)
        np.testing.assert_array_equal(a[0].observed.cue, b[0].observed.cue)
        self.assertNotEqual(a[0].pi, a[1].pi)

    def test_set(self):
        x = g.generate_layout(np.random.default_rng(42))
        d = g.set_policy(x.observed)
        mask = x.observed.kind == 2
        np.testing.assert_array_equal(d[mask], x.recipient[mask])
        self.assertTrue(np.all(d[~mask] == -1))
        self.assertEqual(set(vars(x.observed)), {"kind", "cue", "adl"})

    def test_posterior(self):
        obs = g.Observations(np.array([2, 2, 0]), np.array([1, 1, 0]), np.zeros(3))
        x = g.Layout(obs, np.array([1, 1, 0]), .5, .7, .5)
        table = g.fit_posterior([x])
        np.testing.assert_allclose(g.posterior(obs, table), [.75, .75, 1/3])
        np.testing.assert_allclose(g.posterior(obs, table, True), [1, 1, 1/3])
        np.testing.assert_allclose(g.oracle(x), [1, 1, .5])
        np.testing.assert_allclose(g.oracle(x, .05), [.95, .95, .5])

    def test_calibration(self):
        ps = [np.array([.9]), np.array([.6, .6, .6])]
        for target in (0, .25, .5, .75, 1):
            t, b = g.calibrate(ps, target)
            actual = np.mean([np.mean((p > t) + b*(p == t)) for p in ps])
            self.assertAlmostEqual(actual, target)

    def test_ties(self):
        p = np.full(100, .5)
        rng = np.random.default_rng(12)
        self.assertTrue(np.all(g.decisions(p, rng, .5, 0) == -1))
        self.assertTrue(np.all(np.isin(g.decisions(p, rng, .5, 1), [0, 1])))

    def test_no_latent_inference(self):
        obs = g.Observations(np.array([0, 2]), np.array([0, 1]), np.zeros(2))
        table = np.full((3, 2), .5)
        np.testing.assert_array_equal(g.set_policy(obs), [-1, 1])
        np.testing.assert_array_equal(g.posterior(obs, table), [.5, .5])


if __name__ == "__main__":
    unittest.main()
