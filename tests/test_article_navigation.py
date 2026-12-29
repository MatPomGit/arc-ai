"""Protect live manuscript navigation after ARC metadata consolidation."""
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from article_metadata import LEGACY_FILES, load_article


class ArticleNavigationTests(unittest.TestCase):
    def test_no_live_links_to_removed_metadata(self):
        packages = {p.parent.resolve() for p in ROOT.glob("manuscripts/MSC-*/article.yaml")}
        paths = list((ROOT / "manuscripts").rglob("*.md")) + list((ROOT / "docs").rglob("*.md"))
        stale = []
        for source in paths:
            for link in re.findall(r"\]\(([^()\s]+)\)", source.read_text(encoding="utf-8")):
                parsed = urlsplit(link)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = (source.parent / parsed.path).resolve()
                if target.parent in packages and target.name in LEGACY_FILES and not target.exists():
                    stale.append(f"{source.relative_to(ROOT)}: {link}")
        self.assertEqual(stale, [])

    def test_canonical_roadmap_wording(self):
        for path in ROOT.glob("manuscripts/MSC-*/article.yaml"):
            with self.subTest(path=path):
                plan = load_article(path.parent)["roadmap"]["plan"]
                self.assertNotRegex(plan, r"ROADMAP\.md(?: jest kanonicznym rejestrem|: kanoniczne)")
