---
name: elite-resume-builder
description: Transform any CV or resume into a polished, investment-banking-grade PDF (the "Goldman Sachs" standard). Use this whenever someone wants to upgrade, reformat, rewrite, polish, or "make elite / professional / Wall Street / Goldman level" a resume or CV, or convert one into a clean, typeset PDF. Accepts a Word .docx or .doc, a .txt or .md file, an uploaded PDF resume, or text pasted directly into chat. Produces a typeset PDF in three selectable styles (classic finance, modern fintech, executive) with an optional editable source file. Restructures and sharpens real content into proper finance-resume form (reverse-chronological, quantified bullets, deal or project framing, ATS-safe). The length follows from the content and typography; it is not forced to a fixed page count. Never fabricates achievements, employers, dates, or metrics.
license: MIT
---

# Elite Resume Builder

Turn a messy or ordinary CV into a recruiter-ready, Goldman-grade resume PDF. You
ingest whatever the user gives you (Word doc, txt, pdf, or pasted text), rewrite
and restructure the content to the elite finance-resume standard, typeset it with
a LaTeX renderer into a premium PDF, verify it visually, and deliver it. You
sharpen what is real. You never invent. Let the length be whatever the content and
clean typography call for; do not pad it and do not amputate substance to hit an
arbitrary page count.

## The one rule that matters most

**Never fabricate.** Do not invent employers, titles, dates, schools, deals, or
numbers. You restructure, reframe, and tighten the candidate's actual content.
When a bullet clearly wants a metric the source does not give you, either keep it
qualitative or insert a visible placeholder like `[quantify: e.g., % or $]` and
tell the user to fill it in. A candidate must be able to defend every word in an
interview. Treat a tempting but unverified number as a liability, not an
improvement.

A close second: **no em dashes** in any resume text you write. Use en dashes (–)
only for ranges like `2021 – Present`. Rewrite anything that wants an em dash.

## Workflow

### Step 0: Set up paths (portable across OSes)

This skill runs anywhere Python and the tools in "Requirements" are installed
(Windows, macOS, Linux, or the Anthropic cloud sandbox). Do not hard-code absolute
paths. Instead resolve them at runtime:

- **Skill directory** (`$SKILL`): the folder containing this `SKILL.md`. Call the
  scripts by their path relative to it, e.g. `python "$SKILL/scripts/ingest.py"`.
- **Work directory** (`$WORK`): a writable scratch folder for the intermediate
  JSON, the PDF, and preview PNGs. Use the current working directory, a `build/`
  subfolder, or the OS temp dir, whichever is convenient. In the Anthropic cloud
  sandbox, `/home/claude` works.
- **Input file** (`$INPUT`): the path the user gives you. In the cloud sandbox an
  upload lands under `/mnt/user-data/uploads/`; locally it is wherever the user
  saved it (drag it in, or ask for the full path).
- **Output location** (`$OUT`): where the finished PDF should land. Locally this is
  the project / current directory (or wherever the user asks). In the cloud sandbox
  copy it to `/mnt/user-data/outputs/`.

Use `python` or `python3` depending on the platform (on macOS / Linux it is
usually `python3`; on Windows it is usually `python`). Quote paths that contain
spaces. The examples below use these placeholders; substitute the real paths.

### Step 1: Get the content in

- **Pasted text in chat:** no ingestion needed; work with it directly.
- **An uploaded file** (.docx, .doc, .pdf, .txt, .md): extract its text with the
  ingest script, which auto-detects type and picks the best extractor:

  ```bash
  python "$SKILL/scripts/ingest.py" "$INPUT"
  ```

  It prints plain text to stdout. Read that as the raw material. If extraction
  looks garbled (rare, usually a scanned PDF), tell the user and ask them to
  paste the text instead.

Read the actual content before doing anything else. Understand the person:
their field, seniority, real accomplishments, and the gaps.

### Step 2: Read the standard

Read `references/resume_standard.md` now. It is the rulebook: the four sections,
length and density discipline, the experienced-hire vs student section order,
project- vs task-centric entries, the bullet formula, what to tighten, ATS rules.
Do not skip it; the quality of the output depends on applying it faithfully.

### Step 3: Classify the candidate and the target

From the content, determine:

1. **Experienced hire or student / early-career?** This sets section order:
   experienced hires lead with Experience and usually drop GPA; students lead
   with Education and keep GPA. If there is substantial full-time history, treat
   them as an experienced hire.
2. **Target role / industry**, if the user stated one (or infer the obvious
   case). This drives style choice and which bullets to surface.

If the user gave no target and it is genuinely ambiguous in a way that changes
the output, you may ask one short question. Otherwise proceed; do not interrogate
a user who just wants their resume fixed.

### Step 4: Choose a style

Read `references/styles.md` and pick:

- `classic`: core finance (IB, PE, HF, ER, corp dev, asset management) and the
  safe default for almost everyone. Use this unless there is a clear reason not
  to.
- `modern`: fintech, solutions engineering, founder's office, startup / product
  / builder-plus-finance profiles.
- `executive`: VP / Director / CFO-track / Head-of-Finance, senior scope, leads
  with a summary line.

When unsure, use `classic`.

### Step 5: Transform the content

This is the craft. Rewrite the raw material into elite form per the standard:

- Reorder sections for the candidate type. Order of the `sections` array is the
  print order.
- Within Experience, lead with the most relevant role, and within each role lead
  with the strongest bullet.
- Convert weak lines into the bullet formula: **action verb + what you did +
  quantified result.** Kill "responsible for," "helped with," "worked on."
- For deal / client / investment / named-project work, use the project-centric
  structure: a summary sentence, then a `Selected ... Experience:` label, then
  named deals with descriptive titles and 1 to 2 bullets each.
- For responsibility-based or non-finance roles, use clean task-centric bullets.
- Keep every bullet to at most two printed lines.
- Build the closing Skills / Additional Information section as tight
  `Label: value` lines (Technical, Certifications, Languages, Interests).
- Apply finance vocabulary only where it is accurate to the real work.
- Insert `[quantify: ...]` placeholders where a number is wanted but unknown, and
  note these for the user. Do NOT invent the number.

### Step 6: Build the JSON

Read `references/data_schema.md` and assemble the resume as a JSON file in your
work directory (for example `$WORK/resume_data.json`). Required: top-level `name`
and `sections`. Use real en dashes in date ranges. Write Unicode directly; xelatex
handles it.

### Step 7: Render

```bash
python "$SKILL/scripts/render_resume.py" "$WORK/resume_data.json" \
    --style classic --output "$WORK/resume.pdf"
```

The script compiles the PDF (xelatex, two passes) and prints the page count. There
is no page limit; the resume is as long as the real content and clean typography
make it. Add `--keep-tex` to also write the editable `.tex` source next to the PDF.
Use `--font-scale` (try `0.97`, `0.95`, `0.93`) to tune density when you want a
tighter look, not to force a page count. If you ever want a soft length nudge, you
can pass `--max-pages N`; it only prints a note and never fails the run.

### Step 8: VERIFY visually (do not skip)

Always look at what you produced. Rasterize the first page (and second, if any)
and view it:

```bash
pdftoppm -png -r 130 "$WORK/resume.pdf" "$WORK/resume_preview"
```

Then view `resume_preview-1.png` (and any further pages). Check: does the length
suit the candidate (tight and prioritized, not padded, not amputated)? Is the last
page comfortably filled rather than carrying a lone orphan line or two? Are dates
and locations right-aligned and clean? Any bullet spilling to a third line or any
single orphaned word on its own line? Are headers consistent? Does it actually look
premium? If anything is off, fix the content or re-render with an adjusted
`--font-scale`, then look again. Iterate until it is genuinely sharp.

### Step 9: Deliver

Put the final PDF where the user can get to it (`$OUT`):

```bash
cp "$WORK/resume.pdf" "$OUT/"
```

Locally `$OUT` is the project / current directory; in the Anthropic cloud sandbox
it is `/mnt/user-data/outputs/`. Then tell the user the path to the file (and, in
the cloud sandbox, surface it with the file-presentation tool). In your message:

- Summarize what you changed (restructured to X, led with Y, quantified Z).
- Call out explicitly any `[quantify: ...]` placeholders the user must fill, and
  anything you could not verify.
- State which style you used and offer the other two.
- Offer the editable `.tex` (rendered with `--keep-tex`) and/or the JSON so they
  can iterate.
- Keep it concise. No em dashes.

## Honesty and tone reminders

- If the source is thin, say so plainly and produce the best honest version,
  with placeholders, rather than padding it with invented accomplishments.
- If the user asks you to add a credential, employer, or metric that is not true,
  decline that specific change and explain why, then offer a truthful
  alternative (a placeholder, or reframing what they did have).
- Match the candidate's real seniority. Do not inflate a junior profile into a
  fake senior one.

## Reference files

- `references/resume_standard.md`: the authoritative content and format rules.
- `references/data_schema.md`: the JSON schema for the renderer.
- `references/styles.md`: when to use classic / modern / executive.

## Scripts

- `scripts/ingest.py`: extract text from .docx / .doc / .pdf / .txt / .md.
- `scripts/render_resume.py`: render the resume JSON into a typeset PDF.

## Assets

- `assets/fonts/`: bundled Liberation Serif and Carlito fonts the renderer uses,
  so output is identical anywhere and does not depend on system fonts.

## Environment notes

Requirements (see `README.md` for per-OS install commands):

- **Python 3** to run the scripts.
- **`xelatex`** (TeX Live, MiKTeX, or MacTeX) on PATH for rendering. Required;
  nothing renders without it. The fonts are bundled in `assets/fonts/`, so output
  is identical on every machine and does not depend on system fonts.
- **Poppler** (`pdfinfo`, `pdftoppm`) for the page count and the visual
  verification step. If `pdfinfo` is missing the PDF still renders, the page count
  just shows as unknown.
- **`pandoc`, `python-docx`, `libreoffice`/`soffice`, `pdftotext`** are used by
  ingestion when present, with graceful fallbacks; only needed when reading
  .docx / .doc / .pdf source files.

This skill is cross-platform (Windows, macOS, Linux) and also runs in the
Anthropic cloud sandbox, where these tools are already installed.
