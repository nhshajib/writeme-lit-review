#!/usr/bin/env python3
"""Extract text from PDFs with page markers, for citing page locators.

Usage:
    extract_pdf_text.py FILE.pdf [FILE2.pdf ...] [--out DIR]

Writes DIR/<name>.txt for each PDF (default DIR: ./extracted). Each page is
preceded by a line "=== Page N ===". Uses `pdftotext` (poppler) if available,
otherwise falls back to the `pypdf` Python package.

Prints a summary line per file; files with very little text are flagged as
likely scanned (needs OCR).
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

LOW_TEXT_CHARS_PER_PAGE = 200


def pages_with_pdftotext(pdf: Path) -> list[str]:
    result = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"],
        capture_output=True,
        check=True,
    )
    text = result.stdout.decode("utf-8", errors="replace")
    pages = text.split("\f")
    # pdftotext emits a trailing form feed after the last page.
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def pages_with_pypdf(pdf: Path) -> list[str]:
    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover - depends on environment
        raise RuntimeError(
            "Neither pdftotext nor pypdf is available. "
            "Install poppler-utils or run: pip install pypdf"
        ) from exc
    reader = PdfReader(str(pdf))
    return [(page.extract_text() or "") for page in reader.pages]


def extract(pdf: Path) -> tuple[list[str], str]:
    if shutil.which("pdftotext"):
        try:
            return pages_with_pdftotext(pdf), "pdftotext"
        except subprocess.CalledProcessError:
            pass  # fall through to pypdf
    return pages_with_pypdf(pdf), "pypdf"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pdfs", nargs="+", type=Path, help="PDF files to extract")
    parser.add_argument("--out", type=Path, default=Path("extracted"),
                        help="output directory (default: ./extracted)")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    failures = 0

    for pdf in args.pdfs:
        if not pdf.is_file():
            print(f"MISSING  {pdf}", file=sys.stderr)
            failures += 1
            continue
        try:
            pages, engine = extract(pdf)
        except Exception as exc:  # report and continue with other files
            print(f"FAILED   {pdf}: {exc}", file=sys.stderr)
            failures += 1
            continue

        body = "\n".join(
            f"=== Page {i} ===\n{page.rstrip()}\n" for i, page in enumerate(pages, 1)
        )
        out_file = args.out / f"{pdf.stem}.txt"
        out_file.write_text(body, encoding="utf-8")

        chars = sum(len(p.strip()) for p in pages)
        n = max(len(pages), 1)
        status = "OK      "
        note = ""
        if chars / n < LOW_TEXT_CHARS_PER_PAGE:
            status = "LOWTEXT "
            note = "  <- little text; likely scanned, needs OCR"
        print(f"{status} {pdf} -> {out_file} "
              f"({len(pages)} pages, {chars} chars, {engine}){note}")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
