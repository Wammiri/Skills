# Elite Resume Builder

A [Claude](https://claude.com/claude-code) agent skill that turns any CV or resume
into a polished, investment-banking-grade ("Goldman Sachs standard") PDF. It
ingests whatever you give it (Word, PDF, text, or pasted content), restructures and
sharpens the real content into proper finance-resume form, typesets it with LaTeX in
one of three styles, and verifies the result visually.

It **sharpens what is real and never fabricates** employers, titles, dates, deals, or
metrics. The output length follows from the content and clean typography; there is no
forced page limit.

## What it produces

- A typeset PDF with selectable, ATS-safe text in one of three styles:
  - **classic** – Times-equivalent serif, all black. The bulge-bracket bank look.
  - **modern** – Calibri-equivalent sans with a navy accent. For fintech / startups.
  - **executive** – serif, more open, leads with a summary line. For senior roles.
- Optionally the editable LaTeX `.tex` source and the structured JSON, so the
  resume can be regenerated or tweaked.

## Requirements

The skill runs on **Windows, macOS, Linux, and the Anthropic cloud sandbox**. You
need these tools on your `PATH`:

| Tool | Why | Required? |
|---|---|---|
| **Python 3** | runs the scripts | Yes |
| **`xelatex`** (TeX Live / MiKTeX / MacTeX) | renders the PDF | Yes |
| **Poppler** (`pdfinfo`, `pdftoppm`) | page count + visual verification | Recommended |
| **Pandoc** | best `.docx` text extraction | Only for Word input |
| **`python-docx`** (pip) | `.docx` fallback | Only for Word input |
| **LibreOffice** (`soffice`) | converts legacy `.doc` | Only for `.doc` input |
| **`pdftotext`** (Poppler) | `.pdf` text extraction | Only for PDF input |

Fonts (Liberation Serif, Carlito) are bundled in `assets/fonts/`, so output looks
identical on every machine.

### Install

**Windows** (using [winget](https://learn.microsoft.com/windows/package-manager/) and
[Chocolatey](https://chocolatey.org/)):

```powershell
winget install Python.Python.3.12
winget install MiKTeX.MiKTeX
winget install JohnMacFarlane.Pandoc
choco install poppler          # provides pdfinfo / pdftoppm / pdftotext
pip install python-docx
```

**macOS** (using [Homebrew](https://brew.sh/)):

```bash
brew install python pandoc poppler
brew install --cask mactex-no-gui   # provides xelatex
pip3 install python-docx
```

**Debian / Ubuntu Linux:**

```bash
sudo apt update
sudo apt install -y python3 python3-pip texlive-xetex poppler-utils pandoc libreoffice
pip3 install python-docx
```

## Using it with Claude

This is an agent skill, not a standalone CLI. Install it where Claude looks for
skills (for Claude Code, drop the `elite-resume-builder/` folder under
`~/.claude/skills/`), then just ask:

> "Make this resume Goldman-level" / "turn my CV into a clean professional PDF"

and attach or paste your resume. Claude reads `SKILL.md` and drives the workflow:
ingest → restructure to the standard → build JSON → render → verify → deliver.

### Running the scripts directly

You can also call the two scripts yourself:

```bash
# 1. Extract text from a source file
python scripts/ingest.py path/to/resume.docx > resume.txt

# 2. Render a structured JSON (see references/data_schema.md) into a PDF
python scripts/render_resume.py resume_data.json --style classic --output resume.pdf
```

Use `python3` instead of `python` on macOS / Linux if `python` is not found.
`render_resume.py` flags: `--style {classic,modern,executive}`, `--output/-o`,
`--font-scale` (e.g. `0.95` to tighten density), `--keep-tex` (also write the
editable `.tex`), and an optional `--max-pages N` that prints a soft note if
exceeded but never fails the run.

## Repository layout

```
elite-resume-builder/
├── SKILL.md                     # the skill definition + workflow Claude follows
├── README.md                    # this file
├── LICENSE                      # MIT
├── references/
│   ├── resume_standard.md       # the content + formatting rulebook
│   ├── data_schema.md           # JSON schema for the renderer
│   └── styles.md                # classic / modern / executive guidance
├── scripts/
│   ├── ingest.py                # extract text from .docx/.doc/.pdf/.txt/.md
│   └── render_resume.py         # render resume JSON -> typeset PDF (xelatex)
└── assets/
    └── fonts/                   # bundled Liberation Serif + Carlito
```

## License

[MIT](LICENSE). Free to use, modify, and distribute.
