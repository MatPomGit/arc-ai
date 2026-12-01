"""Validate current manuscript contracts and preserved historical sources."""
from __future__ import annotations

import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
MANUSCRIPTS = ROOT / "manuscripts"
EXISTING = {
    "MSC-AFFECT-P01", "MSC-AFFECT-P02", "MSC-AFFECT-P03",
    "MSC-AFFECT-P04", "MSC-AFFECT-P06", "MSC-AFFECT-P08",
}


def blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


class AiManuscriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads((ROOT / "config/papers-v2.json").read_text(encoding="utf-8"))
        cls.papers = cls.registry["papers"]

    def test_registered_local_packages_match_disk(self):
        from compile_arc_ai_manuscripts import validate_inventory
        ids = [p["id"] for p in self.papers]
        self.assertEqual(len(ids), len(set(ids)))
        local = [p for p in self.papers if p["owner"]["mode"] == "local"]
        validate_inventory(local, MANUSCRIPTS)

    def test_original_scientific_files_preserved_by_git_blob(self):
        source = json.loads((MANUSCRIPTS / "affective_sources.json").read_text(encoding="utf-8"))
        self.assertEqual(len(source["records"]), 6)
        self.assertEqual(
            {p["id"] for p in source["records"]}, EXISTING
        )
        self.assertEqual(source["source_snapshot_sha"],
                         "0ff5f1531f03270c4f9fdcc7f3af6d2e9aca85dd")
        for record in source["records"]:
            with self.subTest(id=record["id"]):
                copied = MANUSCRIPTS / record["id"] / "source_plan.md"
                self.assertEqual(blob_sha(copied), record["source_blob_sha"])
                self.assertEqual(record["source_license_spdx"], "Apache-2.0")
                provenance = json.loads((MANUSCRIPTS / record["id"] / "provenance.json").read_text(encoding="utf-8"))
                self.assertEqual(provenance, record, "Local provenance differs from canonical source record")
        # Exact blobs verified against the pinned arc-affective snapshot.
        # Check the complete historical source, not only its main.tex.
        expected = {
            "MSC-AFFECT-P01": {
                "main.tex": "3850b11c3b24f575b112334dce565f04b99bd3aa",
                "sections/introduction.tex": "ef19ddad59d7f68a805a1bcf4a49faf078d32833",
                "sections/methods.tex": "94b64ff2730a49b6ecc29694487f415db7a776a5",
                "sections/results.tex": "b0b73f2dd0512affd32f484745c5002e2d47506a",
                "sections/discussion.tex": "d4594337cbe8f70db829ea4cab3c6c3c30b3f51e",
                "protocol.md": "2e01e5fff48851c352dd32e2c65df2eceea0aa49",
                "references.bib": "00e894c8c7c75110a5cddf923c4e2f3f6116cb50",
            },
            "MSC-AFFECT-P08": {
                "main.tex": "4134a2ebcc973d2bb398dbbef4e5d542fba24dfb",
                "sections/introduction.tex": "1478a468d129e0135be792e4934701a52827e74a",
                "sections/methods.tex": "cf170dd7cc6bf01315810201a47847bc6c62545d",
                "sections/results.tex": "9948b78c578ebd133eee585406e5d361e2c7d8b3",
                "sections/discussion.tex": "d7b923df288221972a50ae0539f0d6b21a764c66",
                "protocol.md": "46c1293a4c02d8b7623cc60e2b38edd701dd8a17",
                "references.bib": "fe779b3f8ee776c754e1a4294c792762d80a204d",
            },
        }
        for ident, files in expected.items():
            for rel, source_sha in files.items():
                with self.subTest(id=ident, path=rel):
                    original = MANUSCRIPTS / ident / "original" / rel
                    self.assertTrue(original.is_file(), original)
                    self.assertEqual(blob_sha(original), source_sha)

        self.assertEqual(blob_sha(MANUSCRIPTS / "ORIGINAL_LICENSE_APACHE_2.0"),
                         "261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64")

    def test_historical_drafts_have_active_canonical_sources(self):
        for ident in ("MSC-AFFECT-P01", "MSC-AFFECT-P08"):
            with self.subTest(id=ident):
                active = MANUSCRIPTS / ident / "main.tex"
                historical = MANUSCRIPTS / ident / "original/main.tex"
                self.assertTrue(active.is_file() and not active.is_symlink())
                self.assertTrue(historical.is_file() and not historical.is_symlink())
                self.assertNotEqual(active.resolve(), historical.resolve())

    def test_p01_continuous_endpoint_matches_reporting_contract(self):
        import yaml
        base = MANUSCRIPTS / "MSC-AFFECT-P01"
        plan = yaml.safe_load((base / "study.yaml").read_text(encoding="utf-8"))
        primary = plan["outcomes"]["primary"]
        self.assertEqual(primary["name"], "Lin concordance correlation coefficient (CCC)")
        self.assertEqual(primary["unit"], "unitless")
        self.assertIn("held-out participants", primary["definition"])
        self.assertIn("constant true ratings", primary["definition"])
        self.assertIn("Mean squared error (MSE)",
                      {item["name"] for item in plan["outcomes"]["secondary"]})

    def test_p08_goodput_contract(self):
        import yaml
        base = MANUSCRIPTS / "MSC-AFFECT-P08"
        plan = yaml.safe_load((base / "study.yaml").read_text(encoding="utf-8"))
        self.assertEqual(plan["outcomes"]["primary"]["name"], "On-time valid-output goodput")
        self.assertEqual(plan["outcomes"]["primary"]["unit"], "fraction of attempted input events")

    def test_program_citation_and_publication_documents_are_consistent(self):
        import yaml
        program = json.loads((ROOT / "program.json").read_text(encoding="utf-8"))
        citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
        self.assertEqual(citation["title"], program["title"])
        self.assertEqual(citation["version"], (ROOT / "VERSION").read_text(encoding="utf-8").strip())
        self.assertNotIn("REPLACE", citation["title"])

    def test_study_metadata_correspond_to_registry(self):
        from validate_study import validate_study
        for record in self.papers:
            with self.subTest(id=record["id"]):
                if record["study_plan"] is not None:
                    self.assertEqual(validate_study(ROOT, record["study_plan"], record["id"]), [])


if __name__ == "__main__":
    unittest.main()
