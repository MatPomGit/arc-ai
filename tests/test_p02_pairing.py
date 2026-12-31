"""Synthetic-only tests of the P02 metadata pairing contract."""
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from p02_pairing import Marker, Rating, audit_pairing


def trial(person="synthetic-A", run="run-1", trial_id="t1"):
    return Marker(person, run, trial_id, "stim-1", "clock-1", 100, 200)


def rating(marker):
    return Rating(marker, 5, 210)


class PairingTests(unittest.TestCase):
    def test_exact_key_matching_and_repeated_stimulus(self):
        rows = [trial(), trial(trial_id="t2"), trial(run="run-2"),
                trial(person="synthetic-B")]
        r = audit_pairing(rows, reversed(rows), map(rating, rows), tolerance_ns=0)
        self.assertEqual(r["classification"]["aligned_markers"], 4)
        self.assertEqual(r["union_trials"], 4)
        self.assertNotIn("synthetic-A", repr(r))

    def test_duplicate_and_missing_never_repaired_by_stimulus(self):
        a, b, c = trial(), trial(trial_id="t2"), trial(trial_id="t3")
        r = audit_pairing([a, a, b], [a, c], [rating(a), rating(b)],
                          tolerance_ns=0)
        self.assertEqual(r["union_trials"], 3)
        self.assertEqual(r["duplicate_keys"], {"eeg": 1, "face": 0, "rating": 0})
        self.assertEqual(r["missing_keys"], {"eeg": 1, "face": 1, "rating": 1})
        self.assertEqual(r["classification"]["ambiguous_or_missing"], 3)
        self.assertEqual(r["classification"]["aligned_markers"], 0)

    def test_wrong_stimulus_or_clock_rejected(self):
        a = trial()
        for field, reason in (("stimulus", "stimulus_mismatch"),
                              ("clock", "clock_mismatch")):
            with self.subTest(field=field):
                r = audit_pairing([a], [replace(a, **{field: "other"})],
                                  [rating(a)], tolerance_ns=100)
                self.assertEqual(r["classification"][reason], 1)
                self.assertEqual(r["classification"]["aligned_markers"], 0)

    def test_tolerance_is_inclusive_and_pairwise(self):
        a = trial()
        for delta, expected in ((2, 1), (3, 0)):
            r = audit_pairing([a], [replace(a, onset_ns=100+delta)],
                              [rating(a)], tolerance_ns=2)
            self.assertEqual(r["classification"]["aligned_markers"], expected)
        r = audit_pairing([replace(a, onset_ns=98)], [replace(a, onset_ns=102)],
                          [rating(a)], tolerance_ns=2)
        self.assertEqual(r["classification"]["timing_mismatch"], 1)

    def test_late_end_never_permitted_by_large_tolerance(self):
        a = trial()
        r = audit_pairing([a], [replace(a, end_ns=211)], [rating(a)],
                          tolerance_ns=100)
        self.assertEqual(r["classification"]["post_response"], 1)

    def test_overlap_required_even_with_large_tolerance(self):
        a = trial()
        ref = Rating(a, 5, 400)
        for start, expected in ((199, 1), (200, 0), (201, 0)):
            with self.subTest(start=start):
                r = audit_pairing([a], [replace(a, onset_ns=start, end_ns=300)],
                                  [ref], tolerance_ns=500)
                self.assertEqual(r["classification"]["aligned_markers"], expected)
                self.assertEqual(r["classification"]["no_common_overlap"], 1-expected)

    def test_half_open_response_onset_boundary(self):
        a = trial()
        for end, expected in ((200, 1), (201, 0)):
            with self.subTest(end=end):
                r = audit_pairing([a], [replace(a, end_ns=end)],
                                  [Rating(a, 5, 200)], tolerance_ns=100)
                self.assertEqual(r["classification"]["aligned_markers"], expected)
                self.assertEqual(r["classification"]["post_response"], 1-expected)

    def test_invalid_units_intervals_identifiers_and_rating(self):
        a = trial()
        for changes in ({"onset_ns": float("nan")}, {"onset_ns": True},
                        {"end_ns": 100}, {"person": "  "}, {"clock": ""}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                audit_pairing([replace(a, **changes)], [a], [rating(a)],
                              tolerance_ns=0)
        for value in (0, 10, True, 4.5):
            with self.subTest(value=value), self.assertRaises(ValueError):
                audit_pairing([a], [a], [Rating(a, value, 210)], tolerance_ns=0)
        with self.assertRaises(ValueError):
            audit_pairing([a], [a], [Rating(a, 5, 199)], tolerance_ns=0)
        for tolerance in (-1, True, 0.1):
            with self.subTest(tolerance=tolerance), self.assertRaises(ValueError):
                audit_pairing([a], [a], [rating(a)], tolerance_ns=tolerance)

    def test_empty_inputs_do_not_imply_qualification(self):
        r = audit_pairing([], [], [], tolerance_ns=0)
        self.assertEqual(r["data_qualification"], "not_assessed")
        self.assertEqual(r["union_trials"], 0)
        self.assertEqual(r["classification"]["aligned_markers"], 0)

    def test_accounting_and_order_invariance(self):
        rows = [trial(trial_id=str(k)) for k in range(5)]
        eeg = rows[:-1]
        face = rows[:2] + [replace(rows[2], clock="other"), rows[3]]
        labels = list(map(rating, rows))
        r = audit_pairing(eeg, face, labels, tolerance_ns=0)
        self.assertEqual(r, audit_pairing(reversed(eeg), reversed(face),
                          reversed(labels), tolerance_ns=0))
        self.assertEqual(sum(r["classification"].values()), r["union_trials"])
        self.assertEqual(r["classification"]["aligned_markers"], 3)


if __name__ == "__main__":
    unittest.main()
