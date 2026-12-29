"""Negative inventory tests; no LaTeX or network required."""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import importlib.util
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace
from pathlib import Path

PDF = b"%PDF-1.4\n" + b"x" * 1500 + b"\n%%EOF\n"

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
        (self.package / "MSC-TEST-P01.pdf").write_bytes(b"previous output PDF")
        original = self.package / "original"
        original.mkdir()
        (original / "main.tex").write_text("Frozen")
        dst = Path(self.temp.name) / "stage"
        dst.mkdir()
        module.copy_package(self.package, dst)
        self.assertEqual((dst / "chapters/new-section.tex").read_text(), "New section")
        self.assertFalse((dst / "main.pdf").exists())
        self.assertFalse((dst / "MSC-TEST-P01.pdf").exists())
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

    def _local_build_fixture(self):
        root = self.root.parent
        config = root / "config"
        config.mkdir()
        (config / "papers-v2.json").write_text(json.dumps({"papers": [
            dict(self.paper, owner={"mode": "local"})
        ]}), encoding="utf-8")
        (self.package / "main.tex").write_text("Source")
        target = self.package / "MSC-TEST-P01.pdf"
        target.write_bytes(b"previous PDF")
        return root, target

    def test_local_manuscript_pdf_build_is_repeatable(self):
        root, target = self._local_build_fixture()
        def fake_latex(command, **kwargs):
            if command[0] != "latexmk":
                return SimpleNamespace(returncode=0)
            self.assertTrue(kwargs["cwd"].is_relative_to(root / "build"))
            (kwargs["cwd"] / "main.pdf").write_bytes(PDF)
            return SimpleNamespace(returncode=0, stdout="", stderr="")
        with patch.object(module, "ROOT", root), patch.object(module.shutil, "which", return_value="tool"), patch.object(module.subprocess, "run", side_effect=fake_latex):
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 0)
            self.assertEqual(target.read_bytes(), PDF)
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 0)
        self.assertEqual(list((root / "build").glob("pdfs-*")), [])
        self.assertFalse((self.package / "main.pdf").exists())

    def test_local_compile_failure_preserves_previous_pdf(self):
        root, target = self._local_build_fixture()
        with patch.object(module, "ROOT", root), patch.object(module.shutil, "which", return_value="tool"), patch.object(module.subprocess, "run", return_value=SimpleNamespace(returncode=1, stdout="", stderr="failure")):
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 1)
        self.assertEqual(target.read_bytes(), b"previous PDF")
        self.assertEqual(list((root / "build").glob("pdfs-*")), [])

    def test_local_build_continues_after_one_failed_manuscript(self):
        root, target = self._local_build_fixture()
        second = self.root / "MSC-TEST-P02"
        second.mkdir()
        (second / "main.tex").write_text("Second source")
        second_pdf = second / "MSC-TEST-P02.pdf"
        second_pdf.write_bytes(b"second previous PDF")
        (root / "config/papers-v2.json").write_text(json.dumps({"papers": [
            dict(self.paper, owner={"mode": "local"}),
            {"id": second.name, "manuscript": {"path": "manuscripts/MSC-TEST-P02/main.tex"},
             "owner": {"mode": "local"}}
        ]}), encoding="utf-8")
        def fake_latex(command, **kwargs):
            if command[0] != "latexmk":
                return SimpleNamespace(returncode=0)
            self.assertTrue(kwargs["cwd"].is_relative_to(root / "build"))
            if kwargs["cwd"].name.startswith("MSC-TEST-P01-"):
                return SimpleNamespace(returncode=1, stdout="", stderr="failure")
            (kwargs["cwd"] / "main.pdf").write_bytes(PDF)
            return SimpleNamespace(returncode=0, stdout="", stderr="")
        with patch.object(module, "ROOT", root), patch.object(module.shutil, "which", return_value="tool"), patch.object(module.subprocess, "run", side_effect=fake_latex):
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 1)
        self.assertEqual(target.read_bytes(), b"previous PDF")
        self.assertEqual(second_pdf.read_bytes(), PDF)

    def test_locked_pdf_preserves_previous_pdf_and_candidate(self):
        root, target = self._local_build_fixture()
        def fake_latex(command, **kwargs):
            if command[0] != "latexmk":
                return SimpleNamespace(returncode=0)
            (kwargs["cwd"] / "main.pdf").write_bytes(PDF)
            return SimpleNamespace(returncode=0, stdout="", stderr="")
        replace = module.os.replace
        def lock_final(src, dst):
            if dst == target:
                raise PermissionError("locked")
            replace(src, dst)
        with patch.object(module, "ROOT", root), patch.object(module.shutil, "which", return_value="tool"), patch.object(module.subprocess, "run", side_effect=fake_latex), patch.object(module.os, "replace", side_effect=lock_final):
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 1)
        self.assertEqual(target.read_bytes(), b"previous PDF")
        candidates = list((root / "build").glob("pdfs-*/MSC-TEST-P01.pdf"))
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0].read_bytes(), PDF)

    def test_staging_rename_failure_preserves_previous_pdf_without_candidate(self):
        root, target = self._local_build_fixture()
        def fake_latex(command, **kwargs):
            if command[0] == "latexmk":
                (kwargs["cwd"] / "main.pdf").write_bytes(PDF)
            return SimpleNamespace(returncode=0, stdout="", stderr="")
        with patch.object(module, "ROOT", root), patch.object(module.shutil, "which", return_value="tool"), patch.object(module.subprocess, "run", side_effect=fake_latex), patch.object(module.os, "replace", side_effect=OSError("staging failed")):
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 1)
        self.assertEqual(target.read_bytes(), b"previous PDF")
        self.assertEqual(list((root / "build").glob("pdfs-*")), [])

    def test_invalid_generated_pdf_never_replaces_previous(self):
        root, target = self._local_build_fixture()
        for data, parse_status in ((b"x" * 1600, 0), (b"%PDF-" + b"x" * 1600, 0), (PDF, 1)):
            def fake_latex(command, **kwargs):
                if command[0] == "latexmk":
                    (kwargs["cwd"] / "main.pdf").write_bytes(data)
                    return SimpleNamespace(returncode=0, stdout="", stderr="")
                return SimpleNamespace(returncode=parse_status)
            with self.subTest(data=data[:5], parse_status=parse_status), patch.object(module, "ROOT", root), patch.object(module.shutil, "which", return_value="tool"), patch.object(module.subprocess, "run", side_effect=fake_latex), patch.object(module.os, "replace") as replace:
                self.assertEqual(module.main(["--update-manuscript-pdfs"]), 1)
                replace.assert_not_called()
            self.assertEqual(target.read_bytes(), b"previous PDF")
            self.assertEqual(list((root / "build").glob("pdfs-*")), [])

    def test_missing_pdfinfo_blocks_local_install_before_build(self):
        root, target = self._local_build_fixture()
        with patch.object(module, "ROOT", root), patch.object(module.shutil, "which", side_effect=lambda name: None if name == "pdfinfo" else "tool"), patch.object(module.subprocess, "run") as run:
            self.assertEqual(module.main(["--update-manuscript-pdfs"]), 2)
            run.assert_not_called()
        self.assertEqual(target.read_bytes(), b"previous PDF")
        self.assertFalse((root / "build").exists())

    @unittest.skipUnless(shutil.which("pdfinfo"), "Poppler is not installed")
    def test_pdfinfo_rejects_malformed_file_with_header_and_eof(self):
        path = self.package / "malformed.pdf"
        path.write_bytes(PDF)
        self.assertFalse(module.valid_pdf(path, shutil.which("pdfinfo")))

    def test_export_cannot_target_public_site(self):
        with patch.object(module, "ROOT", self.root.parent):
            with self.assertRaises(SystemExit) as result:
                module.main(["--pdf-dir", str(self.root.parent / "build/site")])
            self.assertEqual(result.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
