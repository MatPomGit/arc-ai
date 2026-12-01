"""Validate current v3 metadata and its local projection of the ARC paper index."""
from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator
from _generator_io import safe_target
from validate_registry_v2 import file_inside

ROOT = Path(__file__).resolve().parents[1]


def validate(root: Path = ROOT) -> int:
    def load(relative):
        path = root / relative
        safe_target(root, path)
        return json.loads(path.read_text(encoding="utf-8"))

    Draft202012Validator(load("schemas/program.v3.schema.json")).validate(load("program.json"))
    validator = Draft202012Validator(load("schemas/paper.v3.schema.json"))
    papers = load("config/papers-v2.json")["papers"]
    if len({p["id"] for p in papers}) != len(papers):
        raise ValueError("Duplicate paper IDs")
    local = {p["id"]: p for p in papers if p["owner"]["mode"] == "local"}
    paths = sorted(root.glob("manuscripts/MSC-*/paper.json"))
    if {p.parent.name for p in paths} != set(local):
        raise ValueError("Local v3 paper inventory does not match local registry records")
    for path in paths:
        record = load(path.relative_to(root))
        validator.validate(record)
        if record["id"] != path.parent.name:
            raise ValueError("V3 paper ID does not match package: " + str(path))
        for key in ("owner", "relation", "publication_stage", "research_state",
                    "public_listing", "manuscript", "study_plan"):
            if record[key] != local[record["id"]][key]:
                raise ValueError(f"V3 registry mismatch: {record['id']} / {key}")
        for rel in (record["study_plan"], (record["manuscript"] or {}).get("path")):
            if rel and not file_inside(root, rel):
                raise ValueError("Missing or unsafe v3 manuscript asset: " + rel)
    return len(paths)


def main():
    print(f"PASS: {validate()} local v3 records")


if __name__ == "__main__":
    main()
