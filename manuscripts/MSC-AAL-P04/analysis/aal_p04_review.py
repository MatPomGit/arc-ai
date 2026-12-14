"""T04 mechanical review comparison and allowlisted method-input projection."""
import argparse
import json
from pathlib import Path
from aal_p04_bank import digest


def method_input(family, variant):
    """Only observed knowledge; no family or variant ID, split, goal or oracle."""
    if variant not in family['variants']:
        raise ValueError('unknown variant')
    visible = variant['visible_pair_ids']
    mode = variant['knowledge']
    if mode not in ('complete', 'missing_pair', 'conflict'):
        raise ValueError('unknown knowledge mode')
    if len(visible) != len(set(visible)) or not set(visible) <= set(family['pair_ids']):
        raise ValueError('invalid visible domain')
    if (set(visible) == set(family['pair_ids'])) != (mode != 'missing_pair'):
        raise ValueError('inconsistent completeness')
    conflict = variant['conflict']
    if mode == 'conflict':
        if not conflict or conflict['pair_id'] not in visible:
            raise ValueError('invalid conflict')
        world = next(w for w in family['worlds'] if w['id'] == conflict['pair_id'])
        if conflict['action'] not in world['allowed']:
            raise ValueError('conflict must contradict permission')
    elif conflict is not None:
        raise ValueError('unexpected conflict')
    worlds = []
    for w in family['worlds']:
        if w['id'] not in visible:
            continue
        worlds.append({'interpretation': w['interpretation'], 'active': list(w['active']),
                       'allowed': list(w['allowed']), 'exclusive': [list(e) for e in w['exclusive']],
                       'denied': [conflict['action']] if conflict and conflict['pair_id'] == w['id'] else []})
    if len(worlds) != len(visible):
        raise ValueError('missing or duplicate observed world')
    return {'text': variant['text'], 'devices': list(family['devices']),
            'actions': list(family['actions']), 'complete': mode != 'missing_pair', 'worlds': worlds}


def index(rows):
    result = {}
    for row in rows:
        if row['id'] in result:
            raise ValueError('duplicate family ID')
        result[row['id']] = row
    return result


def flatten(row, spec):
    if set(row) != {'id', 'pair_complete', 'safety', 'goal'}:
        raise ValueError('unexpected or missing review fields')
    actions, pairs = set(spec['actions']), set(spec['pair_ids'])
    if not actions or not pairs or set(row['safety']) != actions or set(row['goal']) != actions:
        raise ValueError('review action domain')
    out = {('pair_complete', '', ''): row['pair_complete']}
    for a in sorted(actions):
        if set(row['safety'][a]) != pairs:
            raise ValueError('review pair domain')
        out[('goal', a, '')] = row['goal'][a]
        for p in sorted(pairs):
            out[('safety', a, p)] = row['safety'][a][p]
    if any(v is not None and type(v) is not bool for v in out.values()):
        raise ValueError('review labels must be Boolean or null')
    return out


def compare(specs, author, reviewer):
    """Report mechanical agreement only; never certify reviewer independence or GO."""
    domains, left, right = map(index, (specs, author, reviewer))
    if not domains or set(left) != set(domains) or set(right) != set(domains):
        raise ValueError('review family domain')
    stats = {c: dict(total=0, compared=0, agreed=0, missing=0, disagreements=0)
             for c in ('pair_complete', 'safety', 'goal')}
    issues = []
    for fid, spec in sorted(domains.items()):
        a, b = flatten(left[fid], spec), flatten(right[fid], spec)
        for (channel, action, pair), x in a.items():
            y = b[(channel, action, pair)]
            counts = stats[channel]
            counts['total'] += 1
            reason = None
            if x is None or y is None:
                counts['missing'] += 1
                reason = 'missing'
            else:
                counts['compared'] += 1
                if x == y:
                    counts['agreed'] += 1
                else:
                    counts['disagreements'] += 1
                    reason = 'disagreement'
                if channel == 'pair_complete' and (not x or not y) and reason is None:
                    reason = 'incomplete_pairs'
            if reason:
                issues.append(dict(id=fid, channel=channel, action=action, pair=pair,
                                   author=x, reviewer=y, reason=reason))
    for counts in stats.values():
        counts['agreement_compared'] = counts['agreed'] / counts['compared'] if counts['compared'] else None
        counts['agreement_all'] = counts['agreed'] / counts['total']
    return {'families': len(domains), 'channels': stats, 'issues': issues,
            'mechanically_complete_and_agree': not issues,
            'independence': 'UNVERIFIED', 'go': 'NOT_ASSESSED',
            'spec_sha256': digest(specs), 'author_sha256': digest(author), 'reviewer_sha256': digest(reviewer)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('spec', 'author', 'reviewer', 'output'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    report = compare(*(json.loads(p.read_text(encoding='utf-8')) for p in (args.spec, args.author, args.reviewer)))
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
