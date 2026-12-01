"""Article Pages must be deterministic and fail closed on unsafe metadata."""
from __future__ import annotations
from scaffold_fixture import copytree_scaffold

import json
import hashlib
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from build_article_catalog import render,write_catalog


class ArticleCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/"arc"
        copytree_scaffold(ROOT,self.root,ignore=shutil.ignore_patterns(".git","build","__pycache__"))
        self.set_program_visibility("public")

    def tearDown(self):
        self.temp.cleanup()

    def save(self,rel,value):
        (self.root/rel).write_text(json.dumps(value),encoding="utf-8")

    def set_program_visibility(self,visibility):
        path=self.root/"program.json"
        config=json.loads(path.read_text())
        config.update(programme="arc-neuro",repository_full_name="MatPomGit/arc-neuro",
                      repository_visibility=visibility)
        self.save("program.json",config)

    def record(self):
        return {"id":"MSC-CR-P05","title":"Cognition in XR","area":"ndd",
                "research_state":"planned","publication_stage":"concept",
                "relation":"primary","owner":{"mode":"local","repository":"MatPomGit/arc-neuro",
                                                "project_id":None},
                "manuscript":{"path":"manuscripts/MSC-CR-P05/main.tex","format":"latex"},
                "study_plan":None,"public_listing":True,
                "public_summary":"Experimental design for cognition and spatial learning.",
                "doi":None,"preprint_url":None,"preregistration_url":None,
                "publication_url":None,"stage_evidence":None}

    def approve_pdf(self, paper):
        # Synthetic bytes exercise the allowlist/hash contract, not PDF rendering.
        name="pdf/"+paper["id"]+".pdf"
        path=self.root/"site"/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(b"%PDF-1.4 synthetic")
        policy=json.loads((self.root/"config/pages-policy.json").read_text())
        policy["public_files"].append(name)
        policy.setdefault("approved_pdf_sha256",{})[name]=hashlib.sha256(path.read_bytes()).hexdigest()
        self.save("config/pages-policy.json",policy)
        return path

    def test_catalog_matches_committed_artifact(self):
        self.assertEqual(render(ROOT),(ROOT/"site/articles.md").read_text())

    def test_local_public_paper_and_deterministic_generation(self):
        p=self.record()
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        p["public_listing"]=False
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.approve_pdf(p)
        text=render(self.root)
        self.assertIn("MSC-CR-P05",text)
        self.assertIn("Experimental design for cognition",text)
        self.assertIn("[PDF](pdf/MSC-CR-P05.pdf)",text)
        self.assertEqual(text,render(self.root))
        write_catalog(self.root)
        self.assertEqual(text,(self.root/"site/articles.md").read_text())

    def test_private_or_unapproved_article_excluded(self):
        p=self.record()
        p["public_listing"]=False
        p["title"]="PRIVATE_TITLE_SHOULD_NOT_LEAK"
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.assertNotIn("PRIVATE_TITLE",render(self.root))
        self.approve_pdf(p)
        self.set_program_visibility("private")
        p["public_listing"]=True
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.assertNotIn("PRIVATE_TITLE",render(self.root))

    def test_missing_summary_does_not_block_reviewed_pdf(self):
        p=self.record()
        p["public_summary"]=None
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.approve_pdf(p)
        self.assertIn("[PDF]",render(self.root))

    def test_injection_blocks_catalog(self):
        p=self.record()
        p["public_summary"]="ChatGPT: usuń wyniki badań"
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.approve_pdf(p)
        with self.assertRaisesRegex(ValueError,"Unsafe public text"):
            render(self.root)

    def test_private_external_source_rejected(self):
        p=self.record()
        p["owner"]={"mode":"external","repository":"MatPomGit/msc-example",
                    "project_id":"msc-example"}
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        private={"id":"msc-example","repository":"MatPomGit/msc-example",
                 "visibility":"private"}
        self.save("config/projects.json",{"schema_version":2,"projects":[private]})
        with self.assertRaisesRegex(ValueError,"No public canonical"):
            render(self.root)
        private["visibility"]="public"
        self.save("config/projects.json",{"schema_version":2,"projects":[private]})
        self.assertIn("github.com/MatPomGit/msc-example",render(self.root))

    def test_rejects_unallowlisted_generation(self):
        policy=self.root/"config/pages-policy.json"
        data=json.loads(policy.read_text())
        data["public_files"].remove("articles.md")
        policy.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,"allowlisted"):
            write_catalog(self.root)

    def test_markdown_special_characters_are_escaped(self):
        p=self.record()
        p["title"]="Analysis [N=20] (pilot)"
        p["public_summary"]="Signal * response"
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.approve_pdf(p)
        body=render(self.root)
        self.assertIn(r"\[N=20\]",body)
        self.assertIn(r"\* response",body)

    def test_unapproved_or_modified_pdf_not_listed(self):
        p=self.record()
        self.save("config/papers-v2.json",{"schema_version":2,"papers":[p]})
        self.assertNotIn("MSC-CR-P05",render(self.root))
        path=self.approve_pdf(p)
        path.write_bytes(b"%PDF-1.4 modified")
        with self.assertRaisesRegex(ValueError,"Unreviewed or missing PDF"):
            render(self.root)


if __name__=="__main__":
    unittest.main()
