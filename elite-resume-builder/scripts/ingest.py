#!/usr/bin/env python3
"""
ingest.py - Extract clean, readable text from a resume file of (almost) any format.

The point of this helper is to get the *full* content out of a source resume so
nothing is silently dropped. Word files in particular hide content in tables and
text boxes that a naive reader misses, so we prefer pandoc (which flattens tables)
and fall back to python-docx, then to a plain read.

Usage:
    python ingest.py /path/to/resume.docx
    python ingest.py /path/to/resume.pdf
    python ingest.py /path/to/resume.txt

Prints the extracted text to stdout. If the user pasted their resume as text
directly into the chat, you do not need this script at all -- just use the text.
"""

import subprocess
import sys
from pathlib import Path


def have(cmd: str) -> bool:
    from shutil import which
    return which(cmd) is not None


def from_docx(path: Path) -> str:
    # 1) pandoc: best at flattening tables and preserving structure as markdown.
    if have("pandoc"):
        try:
            out = subprocess.run(
                ["pandoc", str(path), "-t", "markdown", "--wrap=none",
                 "--standalone"],
                capture_output=True, text=True, timeout=60)
            if out.returncode == 0 and out.stdout.strip():
                return out.stdout
        except Exception:
            pass
    # 2) python-docx: paragraphs + tables.
    try:
        import docx  # python-docx
        d = docx.Document(str(path))
        chunks = [p.text for p in d.paragraphs]
        for table in d.tables:
            for row in table.rows:
                cells = [c.text.strip() for c in row.cells]
                line = " | ".join(x for x in cells if x)
                if line:
                    chunks.append(line)
        text = "\n".join(c for c in chunks if c is not None)
        if text.strip():
            return text
    except Exception:
        pass
    return ""


def from_doc(path: Path) -> str:
    # Legacy .doc: convert to .docx via LibreOffice, then reuse the docx path.
    if have("libreoffice") or have("soffice"):
        try:
            outdir = path.parent / "_ingest_tmp"
            outdir.mkdir(exist_ok=True)
            subprocess.run(
                ["libreoffice", "--headless", "--convert-to", "docx", "--outdir",
                 str(outdir), str(path)], capture_output=True, text=True, timeout=120)
            converted = outdir / (path.stem + ".docx")
            if converted.exists():
                return from_docx(converted)
        except Exception:
            pass
    return ""


def from_pdf(path: Path) -> str:
    if have("pdftotext"):
        try:
            out = subprocess.run(
                ["pdftotext", "-layout", str(path), "-"],
                capture_output=True, text=True, timeout=60)
            if out.returncode == 0 and out.stdout.strip():
                return out.stdout
        except Exception:
            pass
    # Fallback: pypdf if present.
    try:
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        return "\n".join((pg.extract_text() or "") for pg in reader.pages)
    except Exception:
        return ""


def from_text(path: Path) -> str:
    for enc in ("utf-8", "latin-1"):
        try:
            return path.read_text(encoding=enc)
        except Exception:
            continue
    return ""


def main():
    # Force UTF-8 stdout. On Windows the console defaults to a legacy codepage
    # (e.g. cp1252), which mangles or crashes on resumes with non-Latin-1 names
    # or punctuation. Resume text is Unicode, so we always emit UTF-8.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    if len(sys.argv) != 2:
        print("Usage: python ingest.py <path-to-resume-file>", file=sys.stderr)
        sys.exit(1)
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        sys.exit(2)

    ext = path.suffix.lower()
    if ext == ".docx":
        text = from_docx(path)
    elif ext == ".doc":
        text = from_doc(path)
    elif ext == ".pdf":
        text = from_pdf(path)
    else:  # .txt, .md, .rtf-as-text, unknown -> read as text
        text = from_text(path)

    if not text.strip():
        print(f"ERROR: could not extract text from {path} (ext {ext}). "
              f"Try opening it and pasting the content directly.", file=sys.stderr)
        sys.exit(3)

    sys.stdout.write(text)


if __name__ == "__main__":
    main()
