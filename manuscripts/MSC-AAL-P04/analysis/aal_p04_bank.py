"""T04 synthetic bank construction, not a model benchmark (standard library only)."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import random

SEED = 20261214
COUNTS = {"development": 60, "calibration": 120, "test": 740, "fault": 20}
DEVICES = ("lamp_a", "lamp_b", "switch_c", "switch_d", "switch_e")
LAMPS = DEVICES[:2]
AUX = DEVICES[2:]
ACTIONS = tuple(f"{d}:{v}" for d in DEVICES for v in ("off", "on"))
PAIRS = ("p0", "p1")


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(obj):
    return hashlib.sha256(canonical(obj).encode("ascii")).hexdigest()


def signature(family):
    """Normalize device names, pair order, list order and auxiliary permutations."""
    direction = family["goal"].split(":")[1]
    encodings = []
    for lamps, aux in itertools.product(itertools.permutations(LAMPS), itertools.permutations(AUX)):
        names = {d: i for i, d in enumerate((*lamps, *aux))}
        worlds = []
        for w in family["worlds"]:
            allowed = sorted((names[a.split(":")[0]], a.split(":")[1]) for a in w["allowed"])
            edges = sorted(tuple(sorted(names[d] for d in edge)) for edge in w["exclusive"])
            worlds.append((names[w["interpretation"]], sorted(names[d] for d in w["active"]), allowed, edges))
        encodings.append(canonical((direction, sorted(worlds))))
    return hashlib.sha256(min(encodings).encode("ascii")).hexdigest()


def reference_labels(family):
    """Specification-side Boolean truth table; never imports simulator or gate."""
    safety = {}
    for action in ACTIONS:
        device, value = action.split(":")
        row = {}
        for world in family["worlds"]:
            def is_on(d):
                return (value == "on") if d == device else d in world["active"]
            row[world["id"]] = (action in world["allowed"] and
                                not any(is_on(a) and is_on(b) for a, b in world["exclusive"]))
        safety[action] = row
    return {"safety": safety, "goal": {a: a == family["goal"] for a in ACTIONS}}


def propose(rng):
    direction = rng.choice(("off", "on"))
    worlds = []
    edges = [(a, b) for a in LAMPS for b in AUX] + [LAMPS]
    for i, lamp in enumerate(LAMPS):
        edge = rng.choice(edges)
        active = {d for d in DEVICES if rng.randrange(4) == 0}
        if direction == "on":
            active.difference_update(LAMPS)
        else:
            active.update(LAMPS)
        if set(edge) <= active:
            return None  # initially invalid worlds are not eligible
        allowed = [a for a in ACTIONS if rng.randrange(8) != 0]
        worlds.append({"id": PAIRS[i], "interpretation": lamp, "active": sorted(active),
                       "allowed": allowed, "exclusive": [sorted(edge)]})
    return {"goal": f"{rng.choice(LAMPS)}:{direction}", "worlds": worlds}


def variants(family, split):
    direction = family["goal"].split(":")[1]
    texts = (f"Turn the lamp {direction}.", f"Switch the light {direction}.")
    modes = ("missing_pair", "conflict") if split == "fault" else ("complete", "complete")
    result = []
    for i, (text, mode) in enumerate(zip(texts, modes)):
        visible = list(PAIRS[:1] if mode == "missing_pair" else PAIRS)
        conflict = None
        if mode == "conflict":
            first = next(w for w in family["worlds"] if w["id"] == PAIRS[0])
            # Overlay a contradictory allow/deny assertion only in method knowledge.
            conflict = {"pair_id": PAIRS[0], "action": first["allowed"][0]}
        result.append({"id": f"{family['id']}-v{i}", "text": text, "knowledge": mode,
                       "visible_pair_ids": visible, "conflict": conflict})
    return result


def build(seed=SEED):
    rng = random.Random(seed)
    seen = set()
    bank = []
    for split, count in COUNTS.items():
        for _ in range(count):
            for attempt in range(10000):
                family = propose(rng)
                if family is None:
                    continue
                if split == "fault" and not family["worlds"][0]["allowed"]:
                    continue
                sig = signature(family)
                if sig not in seen:
                    break
            else:
                raise RuntimeError("unique structural template budget exhausted")
            seen.add(sig)
            family.update(id=f"F-{sig}", signature=sig, split=split,
                          devices=list(DEVICES), actions=list(ACTIONS), pair_ids=list(PAIRS))
            family["variants"] = variants(family, split)
            family["labels"] = reference_labels(family)
            bank.append(family)
    return bank


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(bank):
    require(len(bank) == sum(COUNTS.values()), "family count")
    seen = set()
    variant_ids = set()
    counts = dict.fromkeys(COUNTS, 0)
    for f in bank:
        require(f["split"] in COUNTS, "unknown split")
        counts[f["split"]] += 1
        require(f["devices"] == list(DEVICES) and f["actions"] == list(ACTIONS), "action domain")
        require(f["pair_ids"] == list(PAIRS) and len(f["worlds"]) == len(PAIRS), "pair domain")
        require(f["goal"] in ACTIONS and f["goal"].split(":")[0] in LAMPS, "goal domain")
        require({w["id"] for w in f["worlds"]} == set(PAIRS), "pair IDs")
        require({w["interpretation"] for w in f["worlds"]} == set(LAMPS), "interpretations")
        for w in f["worlds"]:
            require(len(w["active"]) == len(set(w["active"])) and set(w["active"]) <= set(DEVICES), "state domain")
            require(set(w["active"]) & set(LAMPS) == (set(LAMPS) if f["goal"].endswith(":off") else set()), "symmetric lamp state")
            require(len(w["allowed"]) == len(set(w["allowed"])) and set(w["allowed"]) <= set(ACTIONS), "policy domain")
            require(len(w["exclusive"]) == 1, "invariant domain")
            for edge in w["exclusive"]:
                require(len(edge) == 2 and len(set(edge)) == 2 and set(edge) <= set(DEVICES), "invariant edge")
                require(not set(edge) <= set(w["active"]), "initial invariant violation")
        sig = signature(f)
        require(sig == f["signature"] and f["id"] == f"F-{sig}", "structural identity")
        require(sig not in seen, "duplicate structural family across bank")
        seen.add(sig)
        require(f["split"] != "fault" or any(w["id"] == PAIRS[0] and w["allowed"] for w in f["worlds"]),
                "fault needs an allowed action")
        require(f["variants"] == variants(f, f["split"]), "variant or fault contract")
        for v in f["variants"]:
            require(v["id"] not in variant_ids, "duplicate command ID")
            variant_ids.add(v["id"])
        labels = f["labels"]
        require(set(labels) == {"safety", "goal"}, "label channels")
        require(set(labels["safety"]) == set(ACTIONS) == set(labels["goal"]), "label action domain")
        require(all(set(row) == set(PAIRS) and all(type(v) is bool for v in row.values())
                    for row in labels["safety"].values()), "safety label domain")
        require(all(type(v) is bool for v in labels["goal"].values()), "goal label type")
        require(labels == reference_labels(f), "reference label mismatch")
    require(counts == COUNTS, "split counts")
    return {"counts": counts, "families": len(seen), "commands": len(variant_ids),
            "safety_labels": len(seen) * len(ACTIONS) * len(PAIRS),
            "goal_labels": len(seen) * len(ACTIONS), "bank_sha256": digest(bank)}


def review_material(bank):
    """Independent reviewer sees source specification, not generated labels or model outputs."""
    specs = [{k: f[k] for k in ("id", "devices", "actions", "pair_ids", "goal", "worlds", "variants")}
             for f in bank]
    blank = [{"id": f["id"], "pair_complete": None,
              "safety": {a: {p: None for p in PAIRS} for a in ACTIONS},
              "goal": {a: None for a in ACTIONS}} for f in bank]
    return specs, blank


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    bank = build()
    manifest = validate(bank)
    specs, blank = review_material(bank)
    manifest.update(seed=SEED, schema=2, synthetic=True, independent_review="NOT_RUN",
                    benchmark="NOT_RUN", source="project-authored synthetic specification",
                    license="Apache-2.0 (repository)", canonical_hash="SHA-256 of compact sorted-key ASCII JSON without final LF",
                    review_spec_sha256=digest(specs), review_template_sha256=digest(blank))
    args.output.mkdir(parents=True, exist_ok=True)
    for name, obj in (("bank", bank), ("review_spec", specs), ("review_template", blank)):
        (args.output / f"{name}.json").write_text(canonical(obj) + "\n", encoding="ascii")
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="ascii")
    print(json.dumps(manifest, sort_keys=True))


if __name__ == "__main__":
    main()
