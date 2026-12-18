"""Negative inventory tests; no LaTeX or network required."""
import contextlib
import io
import subprocess
import sys
import importlib.util
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compile_arc_ai_manuscripts.py"
spec = importlib.util.spec_from_file_location("arc_ai_compile", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "manuscripts"
        self.root.mkdir()
        self.package = self.root / "MSC-TEST-P01"
        self.package.mkdir()
        self.paper = {"id": "MSC-TEST-P01",
                      "manuscript": {"path": "manuscripts/MSC-TEST-P01/main.tex"}}

    def test_valid_package(self):
        module.validate_inventory([self.paper], self.root)

    def test_missing_package(self):
        self.package.rmdir()
        with self.assertRaisesRegex(ValueError, "missing="):
            module.validate_inventory([self.paper], self.root)

    def test_extra_package(self):
        (self.root / "MSC-EXTRA-P02").mkdir()
        with self.assertRaisesRegex(ValueError, "unregistered="):
            module.validate_inventory([self.paper], self.root)

    def test_symlink_package(self):
        target = self.root / "safe-target"
        self.package.rename(target)
        self.package.symlink_to(target, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "Unsafe manuscript package"):
            module.validate_inventory([self.paper], self.root)

    def test_redirected_registry_path(self):
        self.paper["manuscript"]["path"] = "manuscripts/other/main.tex"
        with self.assertRaisesRegex(ValueError, "Unsafe manuscript package"):
            module.validate_inventory([self.paper], self.root)

    def test_inventory_accepts_new_registered_package(self):
        second = self.root / "MSC-NEW-P02"
        second.mkdir()
        module.validate_inventory([self.paper, {"id": second.name,
            "manuscript": {"path": "manuscripts/MSC-NEW-P02/main.tex"}}], self.root)

    def test_duplicate_registry_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            module.validate_inventory([self.paper, self.paper], self.root)

    def test_package_accepts_arbitrary_sections_and_assets(self):
        nested = self.package / "chapters"
        nested.mkdir()
        (nested / "new-section.tex").write_text("New section")
        (self.package / "main.tex").write_text("Current manuscript")
        (self.package / "main.pdf").write_bytes(b"stale PDF")
        original = self.package / "original"
        original.mkdir()
        (original / "main.tex").write_text("Frozen")
        dst = Path(self.temp.name) / "stage"
        dst.mkdir()
        module.copy_package(self.package, dst)
        self.assertEqual((dst / "chapters/new-section.tex").read_text(), "New section")
        self.assertFalse((dst / "main.pdf").exists())
        self.assertFalse((dst / "original").exists())

    def test_symlinked_asset_is_rejected(self):
        (self.package / "linked.tex").symlink_to(self.root / "outside.tex")
        with self.assertRaisesRegex(ValueError, "Symlinked"):
            module.copy_package(self.package, Path(self.temp.name) / "stage")

    def test_candidate_export_after_success(self):
        (self.package / "main.tex").write_text("Source")
        staging = Path(self.temp.name) / "stage"
        staging.mkdir()
        export = Path(self.temp.name) / "build" / "pdfs"
        def fake_latex(*args, **kwargs):
            (kwargs["cwd"] / "main.pdf").write_bytes(b"%PDF-1.4" + b"x" * 1500)
            return SimpleNamespace(returncode=0, stdout="", stderr="")
        with patch.object(module, "ROOT", self.root.parent), patch.object(module.subprocess, "run", side_effect=fake_latex):
            self.assertEqual(module.compile_papers([self.paper], staging, export), 0)
        self.assertTrue((export / "MSC-TEST-P01.pdf").is_file())
        self.assertFalse((self.package / "main.pdf").exists())

    def test_failed_compile_does_not_export(self):
        (self.package / "main.tex").write_text("Source")
        staging = Path(self.temp.name) / "stage"
        staging.mkdir()
        export = Path(self.temp.name) / "build" / "pdfs"
        with patch.object(module, "ROOT", self.root.parent), patch.object(module.subprocess, "run", return_value=SimpleNamespace(returncode=1, stdout="", stderr="failure")):
            self.assertEqual(module.compile_papers([self.paper], staging, export), 1)
        self.assertFalse(export.exists())

    def test_invalid_utf8_output_reports_compiler_failure(self):
        (self.package / "main.tex").write_text("Source")
        staging = Path(self.temp.name) / "stage"
        staging.mkdir()
        real_run = subprocess.run

        def fake_latex(*args, **kwargs):
            return real_run([sys.executable, "-c",
                             "import os,sys; os.write(1, b'error: \\xff'); sys.exit(1)"],
                            **kwargs)

        error = io.StringIO()
        with patch.object(module, "ROOT", self.root.parent), patch.object(
                module.subprocess, "run", side_effect=fake_latex), contextlib.redirect_stderr(error):
            self.assertEqual(module.compile_papers([self.paper], staging, None), 1)
        self.assertIn("LaTeX FAIL: MSC-TEST-P01", error.getvalue())
        self.assertIn("error: \ufffd", error.getvalue())

    def test_export_cannot_target_public_site(self):
        with patch.object(module, "ROOT", self.root.parent):
            with self.assertRaises(SystemExit) as result:
                module.main(["--pdf-dir", str(self.root.parent / "build/site")])
            self.assertEqual(result.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
