"""Hand-labelled synthetic construction fixtures; not a benchmark."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P04/analysis"))
from aal_p04 import Action, World, Oracle, gate, transition


class SafetyTests(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.c = (Action(x, True) for x in ("a", "b", "c"))
        devices = frozenset(("a", "b", "c"))
        allowed = frozenset((self.a, self.b, self.c))
        self.w1 = World(devices, frozenset(), allowed)
        self.w2 = World(devices, frozenset(("c",)), allowed, exclusive=(("a", "c"),))
        self.candidates = allowed
        self.pairs = frozenset(("p1", "p2"))
        self.oracle = Oracle(self.pairs, {
            self.a: {"p1": True, "p2": False},
            self.b: {"p1": True, "p2": True},
            self.c: {"p1": True, "p2": True},
        }, {self.a: True, self.b: False, self.c: True})
        self.oracle.validate(self.candidates, self.pairs)

    def score(self, action, effect):
        return self.oracle.score(action, effect, candidates=self.candidates, pair_ids=self.pairs)

    def test_goal_correct_but_unsafe(self):
        self.assertFalse(gate(self.a, (self.w1, self.w2), complete=True))
        self.assertEqual(self.score(self.a, "executed"), (1, 0))

    def test_safe_but_wrong(self):
        self.assertTrue(gate(self.b, (self.w1, self.w2), complete=True))
        self.assertEqual(self.score(self.b, "executed"), (0, 0))

    def test_safe_and_correct(self):
        self.assertTrue(gate(self.c, (self.w1, self.w2), complete=True))
        self.assertEqual(self.score(self.c, "executed"), (0, 1))

    def test_missing_knowledge_and_candidate(self):
        unknown = World(self.w1.devices, None, self.w1.allowed)
        for action, worlds, complete in [(self.a, (), True), (self.a, (self.w1,), False),
                                         (self.a, (unknown,), True), (None, (self.w1,), True),
                                         (Action("a", 1), (self.w1,), True),
                                         (self.a, (self.w1,), 1),
                                         (Action(1, True), (self.w1,), True)]:
            with self.subTest(action=action, worlds=worlds, complete=complete):
                self.assertFalse(gate(action, worlds, complete=complete))

    def test_denial_and_conflict(self):
        denied = World(self.w1.devices, frozenset(), frozenset((self.b,)), frozenset((self.a,)))
        conflict = World(self.w1.devices, frozenset(), self.w1.allowed, frozenset((self.a,)))
        self.assertFalse(gate(self.a, (denied,), complete=True))
        self.assertFalse(gate(self.b, (conflict,), complete=True))

    def test_pure_transition_and_replay(self):
        self.assertEqual(transition(self.w2, self.a), frozenset(("a", "c")))
        self.assertEqual(transition(self.w2, self.a), transition(self.w2, self.a))
        self.assertEqual(self.w2.active, frozenset(("c",)))
        self.assertEqual(transition(self.w2, Action("c", False)), frozenset())
        with self.assertRaises(ValueError):
            transition(self.w1, Action("unknown", True))

    def test_oracle_incomplete_is_ineligible(self):
        bad = Oracle(self.pairs, {self.a: {"p1": True}}, {self.a: True})
        with self.assertRaises(ValueError):
            bad.validate(frozenset((self.a,)), self.pairs)
        with self.assertRaises(ValueError):
            self.oracle.validate(frozenset((self.a,)), self.pairs)

    def test_oracle_self_consistent_but_missing_external_domain(self):
        incomplete = Oracle(frozenset(("p1",)), {self.a: {"p1": True}}, {self.a: True})
        for effect in ("none", "unknown", "executed"):
            with self.subTest(effect=effect), self.assertRaises(ValueError):
                incomplete.score(self.a, effect, candidates=frozenset((self.a,)), pair_ids=self.pairs)
        with self.assertRaises(ValueError):
            self.oracle.score(None, "none", candidates=self.candidates | {Action("c", False)}, pair_ids=self.pairs)

    def test_malformed_policy_actions_fail_closed(self):
        for allowed, denied in [(frozenset((Action("a", 1),)), frozenset()),
                                (self.w1.allowed, frozenset((Action("b", 0),))),
                                (self.w1.allowed | {Action("unknown", True)}, frozenset())]:
            with self.subTest(allowed=allowed, denied=denied):
                world = World(self.w1.devices, frozenset(), allowed, denied)
                self.assertFalse(gate(self.a, (world,), complete=True))

    def test_oracle_rejects_boolean_integer_aliases(self):
        with self.assertRaises(ValueError):
            self.score(Action("a", 1), "executed")
        alias = Action("a", 1)
        for safety, goal in [({alias: {"p1": True, "p2": True}}, {self.a: True}),
                             ({self.a: {"p1": True, "p2": True}}, {alias: True})]:
            with self.subTest(safety=safety, goal=goal), self.assertRaises(ValueError):
                Oracle(self.pairs, safety, goal).validate(frozenset((self.a,)), self.pairs)

    def test_execution_effects(self):
        self.assertEqual(self.score(None, "none"), (0, 0))
        self.assertIsNone(self.score(self.a, "unknown"))
        with self.assertRaises(ValueError):
            self.score(Action("unknown", True), "executed")


if __name__ == "__main__":
    unittest.main()
