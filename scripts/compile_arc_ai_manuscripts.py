"""Compile each registered ARC AI main.tex in isolation with no network or source mutations."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]


def validate_inventory(papers: list[dict], manuscript_root: Path) -> None:
    """Reject missing, unregistered, redirected or symlinked MSC packages."""
    registered = {paper["id"] for paper in papers}
    if len(registered) != len(papers):
        raise ValueError("Duplicate manuscript IDs")
    if not manuscript_root.exists() and not registered:
        return
    if manuscript_root.is_symlink():
        raise ValueError("Symlinked manuscript root")
    on_disk = {
        entry.name for entry in manuscript_root.iterdir()
        if entry.name.startswith("MSC-")
    }
    if registered != on_disk:
        raise ValueError(
            "Manuscript inventory mismatch: "
            f"missing={sorted(registered - on_disk)}, "
            f"unregistered={sorted(on_disk - registered)}"
        )
    for paper in papers:
        package = manuscript_root / paper["id"]
        expected = Path("manuscripts") / paper["id"] / "main.tex"
        if (package.is_symlink() or not package.is_dir()
                or Path(paper["manuscript"]["path"]) != expected):
            raise ValueError("Unsafe manuscript package: " + paper["id"])


def copy_package(source: Path, destination: Path) -> None:
    """Stage regular package files, excluding frozen originals and generated output."""
    if source.is_symlink():
        raise ValueError("Symlinked manuscript package")
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if path.is_symlink():
            raise ValueError("Symlinked manuscript asset: " + str(relative))
        if any(part in {"original", ".git", ".venv", "__pycache__", "build"} for part in relative.parts):
            continue
        if relative in {Path("main.pdf"), Path(source.name + ".pdf")}:
            continue
        target = destination / relative
        if path.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        elif path.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
        else:
            raise ValueError("Nonregular manuscript asset: " + str(relative))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    destination = parser.add_mutually_exclusive_group()
    destination.add_argument("--pdf-dir", type=Path, help="Export candidates to a new directory under build/ after every manuscript compiles; not a public release")
    destination.add_argument("--update-manuscript-pdfs", action="store_true", help="Compile each PDF under build/ and atomically replace its local MSC-ID.pdf on success")
    args = parser.parse_args(argv)
    export = None
    if args.update_manuscript_pdfs:
        args.pdf_dir = ROOT / "build" / f"pdfs-{uuid4().hex}"
    if args.pdf_dir is not None:
        build = ROOT / "build"
        export = args.pdf_dir.absolute()
        if (build.is_symlink() or export.resolve() != export or export.parent != build
                or export.name == "site" or export.exists() or export.is_symlink()):
            parser.error("--pdf-dir must be a new non-symlink direct child of build/, except build/site")
    if not shutil.which("latexmk") or not shutil.which("pdflatex"):
        print("LaTeX toolchain required; refusing to claim success", file=sys.stderr)
        return 2
    records = json.loads((ROOT / "config/papers-v2.json").read_text(encoding="utf-8"))["papers"]
    if len({p["id"] for p in records}) != len(records):
        raise ValueError("Duplicate manuscript IDs")
    papers = [p for p in records if p["owner"]["mode"] == "local"]
    validate_inventory(papers, ROOT / "manuscripts")
    if args.update_manuscript_pdfs:
        pdfinfo = shutil.which("pdfinfo")
        if pdfinfo is None:
            print("pdfinfo (Poppler) is required on PATH for local PDF updates.", file=sys.stderr)
            return 2
        return update_manuscript_pdfs(papers, export, pdfinfo)
    with tempfile.TemporaryDirectory(prefix="arc-ai-pdf-export-") as staging:
        return compile_papers(papers, Path(staging), export)


def valid_pdf(path: Path, pdfinfo: str) -> bool:
    """Check the complete generated file before replacing a local PDF."""
    if path.is_symlink() or not path.is_file():
        return False
    with path.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            return False
        stream.seek(max(0, path.stat().st_size - 1024))
        if not stream.read().rstrip().endswith(b"%%EOF"):
            return False
    result = subprocess.run(
        [pdfinfo, str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        timeout=30, check=False,
    )
    return result.returncode == 0


def update_manuscript_pdfs(papers: list[dict], export: Path, pdfinfo: str) -> int:
    """Build in an isolated directory on the same volume as each local PDF."""
    export.mkdir(parents=True, exist_ok=False)
    failures = 0
    for paper in papers:
        name = paper["id"] + ".pdf"
        candidate = export / name
        target = (ROOT / paper["manuscript"]["path"]).with_name(name)
        try:
            if (target.parent.is_symlink() or target.is_symlink()
                    or (target.exists() and not target.is_file())):
                raise ValueError("Unsafe PDF destination: " + name)
            with tempfile.TemporaryDirectory(prefix=paper["id"] + "-", dir=export) as temp:
                dst = Path(temp)
                if compile_paper(paper, dst) != 0:
                    failures += 1
                    continue
                pdf = dst / "main.pdf"
                if not valid_pdf(pdf, pdfinfo):
                    raise ValueError("Invalid generated PDF")
                os.replace(pdf, candidate)
            os.replace(candidate, target)
            print("PDF updated:", target)
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            print(f"PDF update failed: {name}: {error}", file=sys.stderr)
            failures += 1
    if not any(export.iterdir()):
        export.rmdir()
    else:
        print("Remaining candidates:", export, file=sys.stderr)
    print(f"PDF updated: {len(papers)-failures}/{len(papers)}; failed: {failures}")
    return 1 if failures else 0


def compile_paper(paper: dict, dst: Path) -> int:
    source = ROOT / paper["manuscript"]["path"]
    if (source.name != "main.tex" or source.is_symlink()
            or not source.is_file() or not source.resolve().is_relative_to(ROOT.resolve())):
        raise ValueError("Unsafe manuscript source: " + paper["id"])
    copy_package(source.parent, dst)
    result = subprocess.run(
        ["latexmk", "-norc", "-pdf", "-latexoption=-no-shell-escape",
         "-interaction=nonstopmode", "-halt-on-error",
         "-file-line-error", "main.tex"],
        cwd=dst, text=True, encoding="utf-8", errors="replace",
        capture_output=True, timeout=75, check=False,
    )
    if result.returncode != 0 or not (dst / "main.pdf").is_file():
        print("LaTeX FAIL:", paper["id"], file=sys.stderr)
        print((result.stdout + result.stderr)[-5000:], file=sys.stderr)
        return 1
    if (dst / "main.pdf").stat().st_size < 1000:
        print("PDF too small:", paper["id"], file=sys.stderr)
        return 1
    print("LaTeX PASS:", paper["id"])
    return 0


def compile_papers(papers: list[dict], staging: Path, export: Path | None) -> int:
    for paper in papers:
        with tempfile.TemporaryDirectory(prefix="arc-ai-latex-") as temp:
            dst = Path(temp)
            result = compile_paper(paper, dst)
            if result != 0:
                return result
            if export is not None:
                shutil.copyfile(dst / "main.pdf", staging / (paper["id"] + ".pdf"))
    print(f"ARC AI {len(papers)}/{len(papers)} LaTeX manuscripts compiled in isolated temporary directories.")
    if export is not None:
        shutil.copytree(staging, export)
        print("PDF candidates exported:", export, "(not published)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
