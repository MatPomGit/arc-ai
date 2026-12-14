"""Hand-built construction tests; no review or benchmark is performed."""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'manuscripts/MSC-AAL-P04/analysis'))
from aal_p04_bank import ACTIONS, DEVICES, PAIRS, signature, variants
from aal_p04_review import compare, method_input


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.spec = {'id': 'f', 'actions': ['a', 'b'], 'pair_ids': ['p0', 'p1']}
        self.row = {'id': 'f', 'pair_complete': True,
                    'goal': {'a': True, 'b': False},
                    'safety': {'a': {'p0': True, 'p1': False}, 'b': {'p0': True, 'p1': True}}}
        self.f = {'id': 'f', 'signature': 'secret', 'split': 'fault', 'goal': 'lamp_a:on',
                  'devices': list(DEVICES), 'actions': list(ACTIONS), 'pair_ids': list(PAIRS),
                  'labels': {'secret': True}, 'worlds': [
                    {'id': 'p0', 'interpretation': 'lamp_a', 'active': [], 'allowed': list(ACTIONS),
                     'exclusive': [['lamp_a', 'switch_c']]},
                    {'id': 'p1', 'interpretation': 'lamp_b', 'active': ['switch_e'], 'allowed': list(ACTIONS),
                     'exclusive': [['lamp_b', 'switch_d']]}]}
        self.f['variants'] = variants(self.f, 'fault')

    def test_exact_agreement_is_not_go(self):
        r = compare([self.spec], [self.row], [copy.deepcopy(self.row)])
        self.assertTrue(r['mechanically_complete_and_agree'])
        self.assertEqual(r['channels']['safety']['agreement_all'], 1)
        self.assertEqual(r['independence'], 'UNVERIFIED')
        self.assertEqual(r['go'], 'NOT_ASSESSED')

    def test_missing_and_disagreement(self):
        b = copy.deepcopy(self.row)
        b['goal']['a'] = None
        b['safety']['a']['p1'] = True
        r = compare([self.spec], [self.row], [b])
        self.assertFalse(r['mechanically_complete_and_agree'])
        self.assertEqual(r['channels']['goal']['agreement_all'], .5)
        self.assertEqual(r['channels']['goal']['agreement_compared'], 1)
        self.assertEqual(r['channels']['safety']['agreement_all'], .75)
        self.assertEqual({i['reason'] for i in r['issues']}, {'missing', 'disagreement'})

    def test_both_incomplete_is_not_eligible(self):
        self.row['pair_complete'] = False
        r = compare([self.spec], [self.row], [self.row])
        self.assertFalse(r['mechanically_complete_and_agree'])
        self.assertEqual(r['issues'][0]['reason'], 'incomplete_pairs')

    def test_strict_review_domains(self):
        for mutation in (lambda r: r['goal'].pop('a'), lambda r: r['goal'].update(a=1),
                         lambda r: r['safety']['b'].update(p2=True)):
            b = copy.deepcopy(self.row)
            mutation(b)
            with self.assertRaises(ValueError):
                compare([self.spec], [self.row], [b])
        with self.assertRaises(ValueError):
            compare([self.spec], [self.row], [self.row, self.row])
        with self.assertRaises(ValueError):
            compare([self.spec], [self.row], [])

    def test_projection_missing_and_conflict(self):
        missing, conflict = [method_input(self.f, v) for v in self.f['variants']]
        self.assertEqual(set(missing), {'text', 'devices', 'actions', 'complete', 'worlds'})
        self.assertFalse(missing['complete'])
        self.assertEqual(len(missing['worlds']), 1)
        self.assertNotIn('switch_e', missing['worlds'][0]['active'])
        self.assertTrue(conflict['complete'])
        self.assertEqual(len(conflict['worlds']), 2)
        self.assertEqual(conflict['worlds'][0]['denied'], [ACTIONS[0]])
        self.assertIn(ACTIONS[0], conflict['worlds'][0]['allowed'])
        self.assertEqual(set(conflict['worlds'][0]), {'interpretation', 'active', 'allowed', 'exclusive', 'denied'})

    def test_projection_and_signature_do_not_depend_on_hidden_goal(self):
        other = copy.deepcopy(self.f)
        other.update(goal='lamp_b:on', labels={'changed': False}, signature='changed', split='test')
        self.assertEqual(signature(self.f), signature(other))
        for a, b in zip(self.f['variants'], other['variants']):
            self.assertEqual(method_input(self.f, a), method_input(other, b))
        other['worlds'][1]['active'] = ['switch_d']
        self.assertEqual(method_input(self.f, self.f['variants'][0]), method_input(other, other['variants'][0]))

    def test_projection_is_detached_and_fails_closed(self):
        out = method_input(self.f, self.f['variants'][0])
        out['worlds'][0]['allowed'].clear()
        self.assertEqual(self.f['worlds'][0]['allowed'], list(ACTIONS))
        v = self.f['variants'][0]
        v['visible_pair_ids'].append('p1')
        with self.assertRaises(ValueError):
            method_input(self.f, v)


if __name__ == '__main__':
    unittest.main()
