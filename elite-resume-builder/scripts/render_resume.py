#!/usr/bin/env python3
"""
render_resume.py - Turn a structured resume JSON file into a premium PDF.

This is the deterministic rendering engine for the elite-resume-builder skill. It
takes a JSON file describing the resume (see references/data_schema.md) and a style
name, emits a tightly-tuned LaTeX document, and compiles it with xelatex into a PDF
with selectable (ATS-readable) text.

Usage:
    python render_resume.py data.json --style classic --output resume.pdf
    python render_resume.py data.json --style modern -o resume.pdf
    python render_resume.py data.json --style executive -o resume.pdf --font-scale 0.97

Styles:
    classic    Times-equivalent serif, black, tracked all-caps section headers
               with hairline rules. The investment-banking / Goldman-grade look.
    modern     Calibri-equivalent sans, subtle navy accent, a little more open.
               Good for tech-leaning finance, solutions engineering, startups.
    executive  Serif, a touch larger and more refined; supports a summary line
               and up to two pages. For senior / leadership candidates.

The renderer never invents content; it only formats what is in the JSON. It imposes no
page limit; the length follows from the content and the typography. The script reports
the page count for reference. Use --font-scale and good editing to tune density, not to
force an arbitrary page boundary.

Depends only on TeX packages confirmed present: geometry, fontspec, xcolor,
enumitem, hyperref. Fonts are bundled under ../assets/fonts so the skill is portable.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
FONT_DIR = (SCRIPT_DIR.parent / "assets" / "fonts").resolve()

# ---------------------------------------------------------------------------
# Styles. Each style is a parameter set consumed by the single LaTeX generator.
# Adding a style = adding an entry here. Colors are conservative on purpose: a
# resume that screams "designed" reads as junior; restraint reads as senior.
# `*_ls` values are fontspec LetterSpace amounts (percent of font size).
# ---------------------------------------------------------------------------
STYLES = {
    "classic": {
        "font_family": "LiberationSerif",   # Times New Roman metric-compatible
        "base_pt": 11,
        "geometry": "margin=0.6in",
        "accent": "000000", "rule_color": "000000", "link_color": "000000",
        "name_pt": 21, "name_leading": 24, "name_ls": 4.0,
        "header_pt": 11.5, "header_ls": 10.0,
        "rule_below_weight": 0.6,
        "contact_sep": r"\,\textperiodcentered\,",
    },
    "modern": {
        "font_family": "Carlito",            # Calibri metric-compatible
        "base_pt": 11,
        "geometry": "margin=0.7in",
        "accent": "1F3A5F", "rule_color": "1F3A5F", "link_color": "1F3A5F",
        "name_pt": 22, "name_leading": 25, "name_ls": 6.0,
        "header_pt": 11, "header_ls": 14.0,
        "rule_below_weight": 1.0,
        "contact_sep": r"\,\textbar\,",
    },
    "executive": {
        "font_family": "LiberationSerif",
        "base_pt": 11,
        "geometry": "margin=0.75in",
        "accent": "1A1A1A", "rule_color": "666666", "link_color": "333333",
        "name_pt": 23, "name_leading": 26, "name_ls": 6.0,
        "header_pt": 12, "header_ls": 12.0,
        "rule_below_weight": 0.5,
        "contact_sep": r"\,\textperiodcentered\,",
    },
}

# ---------------------------------------------------------------------------
# LaTeX escaping. User content lands only in text mode, so we escape the ten
# TeX specials. xelatex handles Unicode natively, so accents / smart quotes /
# dashes pass through untouched in normal mode. safe_mode additionally folds
# exotic punctuation to ASCII as a last-ditch retry if a compile fails.
# ---------------------------------------------------------------------------
_ESCAPE_MAP = {
    "\\": r"\textbackslash{}",
    "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
    "{": r"\{", "}": r"\}",
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}
_ESCAPE_RE = re.compile("|".join(re.escape(k) for k in _ESCAPE_MAP))

_SAFE_FOLD = {
    "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
    "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u2026": "...",
    "\u00a0": " ", "\u2009": " ", "\u200b": "", "\u2022": "-",
    "\u00b7": ".", "\ufeff": "",
}


def _fold_safe(text: str) -> str:
    for bad, good in _SAFE_FOLD.items():
        text = text.replace(bad, good)
    return "".join(ch for ch in text if unicodedata.category(ch)[0] != "C")


def esc(value, safe_mode: bool = False) -> str:
    """Escape arbitrary user text for LaTeX text mode."""
    if value is None:
        return ""
    text = str(value)
    text = re.sub(r"\s*\n\s*", " ", text)
    text = re.sub(r"[ \t]{2,}", " ", text).strip()
    if safe_mode:
        text = _fold_safe(text)
    return _ESCAPE_RE.sub(lambda m: _ESCAPE_MAP[m.group()], text)


# ---------------------------------------------------------------------------
# Preamble
# ---------------------------------------------------------------------------
def build_preamble(style: dict) -> str:
    fam = style["font_family"]
    # Use forward slashes: a Windows path's backslashes would be read as TeX
    # escape characters inside the fontspec Path= option and break font loading.
    fp = (r"Path=%s/, Extension=.ttf, UprightFont=*-Regular, BoldFont=*-Bold, "
          r"ItalicFont=*-Italic, BoldItalicFont=*-BoldItalic" % FONT_DIR.as_posix())
    p = []
    p.append(r"\documentclass[%dpt]{article}" % style["base_pt"])
    p.append(r"\usepackage[%s]{geometry}" % style["geometry"])
    p.append(r"\usepackage{fontspec}")
    p.append(r"\usepackage{xcolor}")
    p.append(r"\usepackage{enumitem}")
    p.append(r"\usepackage[hidelinks]{hyperref}")
    p.append(r"\definecolor{accent}{HTML}{%s}" % style["accent"])
    p.append(r"\definecolor{rulecol}{HTML}{%s}" % style["rule_color"])
    p.append(r"\definecolor{linkcol}{HTML}{%s}" % style["link_color"])
    p.append(r"\hypersetup{colorlinks=true, urlcolor=linkcol, linkcolor=linkcol}")
    p.append(r"\setmainfont{%s}[%s]" % (fam, fp))
    # Letter-spaced families for the name and section headers (tracked caps).
    p.append(r"\newfontfamily\nametrack{%s}[%s, LetterSpace=%.1f]" % (fam, fp, style["name_ls"]))
    p.append(r"\newfontfamily\headtrack{%s}[%s, LetterSpace=%.1f]" % (fam, fp, style["header_ls"]))
    p.append(r"\pagestyle{empty}")
    p.append(r"\setlength{\parindent}{0pt}")
    p.append(r"\setlength{\parskip}{0pt}")
    p.append(r"\setlist[itemize]{leftmargin=1.35em, labelsep=0.5em, itemsep=1.3pt, "
             r"topsep=2pt, parsep=0pt, partopsep=0pt}")
    p.append(r"\renewcommand{\labelitemi}{\textbullet}")
    return "\n".join(p)


def hrule(weight: float) -> str:
    return r"{\color{rulecol}\hrule height %gpt}" % weight


def section_header(title: str, style: dict, safe_mode: bool) -> str:
    label = esc(title, safe_mode).upper()
    sized = (r"{\headtrack\bfseries\fontsize{%g}{%g}\selectfont\color{accent}%s}"
             % (style["header_pt"], style["header_pt"] + 2, label))
    return "\n".join([
        r"\vspace{7pt}",
        sized + r"\\[1.5pt]",
        hrule(style["rule_below_weight"]),
        r"\vspace{4pt}",
    ])


# ---------------------------------------------------------------------------
# Header block (name + contact)
# ---------------------------------------------------------------------------
def build_header(data: dict, style: dict, safe_mode: bool) -> str:
    name = esc(data.get("name", ""), safe_mode)
    # All-caps is the finance-resume default, but force it off for names that
    # break under uppercasing (McDonald, de la Cruz, van der Berg) via
    # "uppercase_name": false in the JSON.
    if data.get("uppercase_name", True):
        name = name.upper()
    name_tex = (r"{\nametrack\bfseries\fontsize{%g}{%g}\selectfont\color{accent}%s}"
                % (style["name_pt"], style["name_leading"], name))

    contact = data.get("contact", {}) or {}
    bits = []
    if contact.get("location"):
        bits.append(esc(contact["location"], safe_mode))
    if contact.get("phone"):
        bits.append(esc(contact["phone"], safe_mode))
    if contact.get("email"):
        bits.append(r"\href{mailto:%s}{%s}" % (contact["email"], esc(contact["email"], safe_mode)))
    for link in (contact.get("links") or []):
        label = esc(link.get("label", ""), safe_mode)
        url = link.get("url", "")
        if url:
            bits.append(r"\href{%s}{%s}" % (url, label))
        elif label:
            bits.append(label)
    contact_line = (" %s " % style["contact_sep"]).join(bits)

    out = [r"\begin{center}", name_tex]
    if contact_line:
        out.append(r"\\[3.5pt]{\small %s}" % contact_line)
    if data.get("summary"):
        out.append(r"\\[3.5pt]\parbox{0.92\linewidth}{\centering\small\itshape %s}"
                   % esc(data["summary"], safe_mode))
    out.append(r"\end{center}")
    out.append(r"\vspace{-4pt}")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Entry rendering
# ---------------------------------------------------------------------------
def render_bullets(bullets, safe_mode: bool) -> str:
    bullets = [b for b in (bullets or []) if str(b).strip()]
    if not bullets:
        return ""
    lines = [r"\begin{itemize}"]
    for b in bullets:
        lines.append(r"  \item %s" % esc(b, safe_mode))
    lines.append(r"\end{itemize}")
    return "\n".join(lines)


def render_entry(entry: dict, style: dict, safe_mode: bool) -> str:
    org = esc(entry.get("org", ""), safe_mode)
    loc = esc(entry.get("location", ""), safe_mode)
    role = esc(entry.get("role", ""), safe_mode)
    dates = esc(entry.get("dates", ""), safe_mode)

    out = []
    line1_left = r"\textbf{%s}" % org if org else ""
    if loc:
        out.append(r"{%s\hfill %s}\\" % (line1_left, loc))
    elif line1_left:
        out.append(r"{%s}\\" % line1_left)
    line2_left = r"\textit{%s}" % role if role else ""
    if dates:
        out.append(r"{%s\hfill %s}" % (line2_left, dates))
    elif line2_left:
        out.append(r"{%s}" % line2_left)

    if entry.get("summary"):
        out.append(r"\\[1pt]{%s}" % esc(entry["summary"], safe_mode))

    block = "\n".join(out)

    bl = render_bullets(entry.get("bullets"), safe_mode)
    if bl:
        block += "\n" + bl

    subs = entry.get("subentries") or []
    if subs:
        if entry.get("subentries_label"):
            block += "\n" + r"\par\vspace{2pt}\noindent{\itshape %s}\par" % esc(entry["subentries_label"], safe_mode)
        for s in subs:
            stitle = esc(s.get("title", ""), safe_mode)
            sdates = esc(s.get("dates", ""), safe_mode)
            if stitle and sdates:
                block += "\n" + r"\par\vspace{1.5pt}\noindent{\textit{%s}\hfill %s}\par" % (stitle, sdates)
            elif stitle:
                block += "\n" + r"\par\vspace{1.5pt}\noindent{\textit{%s}}\par" % stitle
            sb = render_bullets(s.get("bullets"), safe_mode)
            if sb:
                block += "\n" + sb
    # Always terminate the entry's paragraph so following content (another
    # entry, or an items block in the same section) starts on a fresh line.
    block += "\n" + r"\par"
    return block


def render_items(items, safe_mode: bool) -> str:
    out = []
    for it in (items or []):
        label = esc(it.get("label", ""), safe_mode)
        value = esc(it.get("value", ""), safe_mode)
        if label and value:
            out.append(r"\textbf{%s:} %s\\[1.5pt]" % (label, value))
        elif value:
            out.append(r"%s\\[1.5pt]" % value)
    text = "\n".join(out)
    return re.sub(r"\\\\\[1\.5pt\]\s*$", "", text)


def render_section(section: dict, style: dict, safe_mode: bool) -> str:
    out = [section_header(section.get("title", ""), style, safe_mode)]
    has_entries = bool(section.get("entries"))
    if has_entries:
        rendered = [render_entry(e, style, safe_mode) for e in section["entries"]]
        out.append((r"\vspace{5pt}" + "\n").join(rendered))
    if section.get("items"):
        if has_entries:
            out.append(r"\vspace{5pt}")
        out.append(render_items(section["items"], safe_mode))
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Document assembly + compilation
# ---------------------------------------------------------------------------
def build_document(data: dict, style: dict, safe_mode: bool, font_scale: float) -> str:
    body = [build_header(data, style, safe_mode)]
    for section in (data.get("sections") or []):
        body.append(render_section(section, style, safe_mode))
    doc = [build_preamble(style), r"\begin{document}"]
    if abs(font_scale - 1.0) > 1e-6:
        base = style["base_pt"]
        doc.append(r"\fontsize{%.2f}{%.2f}\selectfont" % (base * font_scale, base * 1.2 * font_scale))
    doc.append("\n\n".join(body))
    doc.append(r"\end{document}")
    return "\n".join(doc)


def compile_tex(tex: str, workdir: Path, jobname: str = "resume") -> tuple:
    (workdir / f"{jobname}.tex").write_text(tex, encoding="utf-8")
    log = ""
    for _ in range(2):
        try:
            proc = subprocess.run(
                ["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"{jobname}.tex"],
                cwd=str(workdir), capture_output=True, text=True)
        except FileNotFoundError:
            # xelatex not on PATH. main() checks for this up front, but guard here
            # too so a missing binary never escapes as a raw traceback.
            return False, None, "xelatex executable not found on PATH"
        log = proc.stdout + "\n" + proc.stderr
    pdf_path = workdir / f"{jobname}.pdf"
    return pdf_path.exists(), (pdf_path if pdf_path.exists() else None), log


def page_count(pdf_path: Path) -> int:
    try:
        out = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.MULTILINE)
        return int(m.group(1)) if m else -1
    except Exception:
        return -1


def extract_error(log: str) -> str:
    lines = log.splitlines()
    err_idx = next((i for i, ln in enumerate(lines) if ln.startswith("!")), None)
    if err_idx is not None:
        return "\n".join(lines[err_idx:err_idx + 12])
    return "\n".join(lines[-15:])


def main():
    ap = argparse.ArgumentParser(description="Render a resume JSON file to a premium PDF.")
    ap.add_argument("data", help="Path to the resume JSON file.")
    ap.add_argument("--style", default="classic", choices=sorted(STYLES.keys()))
    ap.add_argument("--output", "-o", default="resume.pdf", help="Output PDF path.")
    ap.add_argument("--max-pages", type=int, default=0,
                    help="Optional soft warning if the PDF exceeds this many pages. "
                         "0 (default) means no limit; the renderer never fails on length.")
    ap.add_argument("--font-scale", type=float, default=1.0,
                    help="Global content scale to fit the page (e.g. 0.96 to shrink, 1.03 to relax).")
    ap.add_argument("--keep-tex", action="store_true", help="Write the .tex next to the output for editing.")
    args = ap.parse_args()

    data_path = Path(args.data)
    if not data_path.exists():
        print(f"ERROR: data file not found: {data_path}", file=sys.stderr)
        sys.exit(2)
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON in {data_path}: {e}", file=sys.stderr)
        sys.exit(2)
    if not data.get("name"):
        print("ERROR: resume JSON must include a top-level 'name'.", file=sys.stderr)
        sys.exit(2)
    if not data.get("sections"):
        print("ERROR: resume JSON must include at least one section under 'sections'.", file=sys.stderr)
        sys.exit(2)
    if not FONT_DIR.exists():
        print(f"ERROR: bundled font directory missing: {FONT_DIR}", file=sys.stderr)
        sys.exit(3)
    if shutil.which("xelatex") is None:
        print("ERROR: 'xelatex' was not found on PATH. Install a TeX distribution "
              "(TeX Live on Linux, MiKTeX on Windows, or MacTeX on macOS) and ensure "
              "xelatex is on your PATH. See README.md for per-OS install commands.",
              file=sys.stderr)
        sys.exit(3)

    style = STYLES[args.style]
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        workdir = Path(td)
        tex = build_document(data, style, safe_mode=False, font_scale=args.font_scale)
        ok, pdf, log = compile_tex(tex, workdir)
        used_safe = False
        if not ok:
            tex = build_document(data, style, safe_mode=True, font_scale=args.font_scale)
            ok, pdf, log = compile_tex(tex, workdir)
            used_safe = True
        if not ok or pdf is None:
            print("ERROR: LaTeX compilation failed. Most relevant log lines:\n", file=sys.stderr)
            print(extract_error(log), file=sys.stderr)
            dbg = output.with_suffix(".debug.tex")
            dbg.write_text(tex, encoding="utf-8")
            print(f"\nFailing .tex saved to: {dbg}", file=sys.stderr)
            sys.exit(1)
        shutil.copy(str(pdf), str(output))
        if args.keep_tex:
            (output.with_suffix(".tex")).write_text(tex, encoding="utf-8")

    pages = page_count(output)
    print(f"OK: wrote {output} ({pages} page{'s' if pages != 1 else ''}) using style '{args.style}'"
          + (" [safe-mode]" if used_safe else ""))
    # --max-pages is an optional soft check only. Length is allowed to be whatever
    # the content and typography produce; we never fail a run for being "too long".
    if args.max_pages and pages > args.max_pages and pages > 0:
        print(
            f"NOTE: {pages} pages (soft target was {args.max_pages}). If you want it "
            f"tighter, cut the weakest bullets, drop a low-value entry, shorten the "
            f"summary, or re-run with --font-scale "
            f"{max(0.90, round(args.font_scale - 0.03, 2))}. This is not an error.",
            file=sys.stderr)


if __name__ == "__main__":
    main()
