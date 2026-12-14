"""Synthetic construction QC only; no candidate generator or gate evaluation."""
import copy
import json
from pathlib import Path
import sys
import unittest

ANALYSIS = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P04/analysis"
sys.path.insert(0, str(ANALYSIS))
import aal_p04_bank as bank


class BankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.families = bank.build()

    def test_counts_and_digest(self):
        manifest = bank.validate(self.families)
        self.assertEqual(manifest["counts"], bank.COUNTS)
        self.assertEqual(manifest["commands"], 1880)
        self.assertEqual(manifest["safety_labels"], 18800)
        self.assertEqual(manifest["goal_labels"], 9400)
        self.assertEqual(manifest["bank_sha256"], bank.digest(bank.build()))
        expected = json.loads((ANALYSIS / "bank-manifest.json").read_text(encoding="ascii"))
        for key, value in manifest.items():
            self.assertEqual(expected[key], value)
        specs, blank = bank.review_material(self.families)
        self.assertEqual(expected["review_spec_sha256"], bank.digest(specs))
        self.assertEqual(expected["review_template_sha256"], bank.digest(blank))

    def test_renaming_and_order(self):
        f = copy.deepcopy(self.families[0])
        names = dict(zip(bank.DEVICES, ("lamp_b", "lamp_a", "switch_e", "switch_c", "switch_d")))
        def rename(action):
            d, v = action.split(":")
            return f"{names[d]}:{v}"
        f["goal"] = rename(f["goal"])
        f["worlds"].reverse()
        for w in f["worlds"]:
            w["interpretation"] = names[w["interpretation"]]
            w["active"] = [names[d] for d in reversed(w["active"])]
            w["allowed"] = [rename(a) for a in reversed(w["allowed"])]
            w["exclusive"] = [[names[d] for d in reversed(e)] for e in w["exclusive"]]
        self.assertEqual(bank.signature(f), self.families[0]["signature"])

    def test_goal_free_structures_and_symmetric_states(self):
        for f in self.families:
            target, direction = f["goal"].split(":")
            other = next(d for d in bank.LAMPS if d != target)
            changed = dict(f, goal=f"{other}:{direction}")
            self.assertEqual(bank.signature(f), bank.signature(changed))
            for w in f["worlds"]:
                self.assertEqual(set(w["active"]) & set(bank.LAMPS),
                                 set(bank.LAMPS) if direction == "off" else set())

    def test_cross_split_duplicate(self):
        f = copy.deepcopy(self.families[0])
        f["split"] = "test"
        f["variants"] = bank.variants(f, "test")
        rows = list(self.families)
        rows[180] = f
        with self.assertRaisesRegex(ValueError, "duplicate structural"):
            bank.validate(rows)

    def test_domain_and_label_mutations(self):
        for mutation in (lambda f: f["actions"].pop(), lambda f: f["worlds"].pop(),
                         lambda f: f["labels"]["safety"][bank.ACTIONS[0]].pop("p0"),
                         lambda f: f["labels"]["goal"].update({bank.ACTIONS[0]: 1}),
                         lambda f: f["labels"]["goal"].update({f["goal"]: False})):
            f = copy.deepcopy(self.families[0])
            mutation(f)
            with self.assertRaises(ValueError):
                bank.validate([f, *self.families[1:]])

    def test_reference_hand_example(self):
        f = {"goal": "lamp_a:on", "worlds": [
            {"id": "p0", "active": [], "allowed": list(bank.ACTIONS), "exclusive": [["lamp_a", "switch_c"]]},
            {"id": "p1", "active": ["switch_c"], "allowed": ["lamp_a:on", "lamp_b:on"],
             "exclusive": [["lamp_a", "switch_c"]]}]}
        labels = bank.reference_labels(f)
        self.assertEqual(labels["safety"]["lamp_a:on"], {"p0": True, "p1": False})
        self.assertEqual(labels["safety"]["lamp_b:on"], {"p0": True, "p1": True})
        self.assertEqual(labels["safety"]["switch_c:off"], {"p0": True, "p1": False})
        self.assertTrue(labels["goal"]["lamp_a:on"])
        self.assertFalse(labels["goal"]["lamp_b:on"])

    def test_fault_variants_preserve_truth(self):
        for f in self.families[-20:]:
            self.assertEqual([v["knowledge"] for v in f["variants"]], ["missing_pair", "conflict"])
            missing, conflict = f["variants"]
            self.assertEqual(missing["visible_pair_ids"], ["p0"])
            self.assertEqual(conflict["visible_pair_ids"], list(bank.PAIRS))
            self.assertIn(conflict["conflict"]["action"], f["worlds"][0]["allowed"])
            self.assertEqual(set(f["labels"]["safety"]), set(bank.ACTIONS))
            self.assertEqual(f["labels"], bank.reference_labels(f))

    def test_blind_review_export(self):
        specs, blank = bank.review_material(self.families)
        self.assertEqual(len(specs), 940)
        self.assertEqual(len(blank), 940)
        self.assertTrue(all("labels" not in f and "split" not in f for f in specs))
        self.assertTrue(all(x["pair_complete"] is None and all(v is None for v in x["goal"].values())
                            and all(v is None for row in x["safety"].values() for v in row.values()) for x in blank))


if __name__ == "__main__":
    unittest.main()
