# Resume JSON Schema

`render_resume.py` consumes a single JSON file. This documents every field. Only
`name` and `sections` are strictly required; everything else is optional and is
omitted gracefully when absent.

## Top-level shape

```json
{
  "name": "Jordan A. Mercer",
  "uppercase_name": true,
  "contact": {
    "location": "New York, NY",
    "phone": "+1 212 555 0142",
    "email": "jordan.mercer@email.com",
    "links": [
      { "label": "LinkedIn", "url": "https://linkedin.com/in/jmercer" },
      { "label": "Portfolio", "url": "https://jmercer.dev" }
    ]
  },
  "summary": "FP&A and strategic-finance operator with a transaction record across $2B+ in deals.",
  "sections": [ ... ]
}
```

| Field | Type | Notes |
|---|---|---|
| `name` | string, required | Rendered in large tracked caps. Write it with normal capitalization; the renderer uppercases it by default. |
| `uppercase_name` | boolean, optional | Defaults to `true`. Set to `false` for names that break under all-caps (e.g. `McDonald`, `de la Cruz`, `van der Berg`) to render the name exactly as written. |
| `contact` | object, optional | Any subset of `location`, `phone`, `email`, `links`. |
| `contact.links` | array, optional | Each `{ "label", "url" }`. Label is shown (clickable); the raw URL is not printed. |
| `summary` | string, optional | One italic, centered line under the header. Use for experienced hires / executive style only. Keep it to one line. |
| `sections` | array, required | Order in the array IS the print order. Put Experience first for experienced hires, Education first for students. |

## A section

A section has a `title` and then EITHER `entries` (for Experience / Education)
OR `items` (for Skills / Additional Information). A section may technically carry
both, but pick one per section for clean output.

```json
{
  "title": "Work & Leadership Experience",
  "entries": [ ... ]
}
```

```json
{
  "title": "Additional Information",
  "items": [
    { "label": "Technical", "value": "Excel / VBA, Python, SQL, Bloomberg, Capital IQ" },
    { "label": "Certifications", "value": "CFA Level II Candidate; FMVA" },
    { "label": "Languages", "value": "English (native), French (professional)" },
    { "label": "Interests", "value": "Distance running, Nigerian jazz, competitive chess" }
  ]
}
```

| Field | Type | Notes |
|---|---|---|
| `title` | string, required | Section heading. Rendered as tracked, accented, bold caps with a hairline rule. |
| `entries` | array | Experience / Education entries. See below. |
| `items` | array | `Label: value` lines for Skills / Additional Information. |

## An entry (Experience / Education)

```json
{
  "org": "Evercore, Mergers & Acquisitions",
  "location": "New York, NY",
  "role": "Analyst",
  "dates": "Jul 2022 – Present",
  "summary": "Execution analyst on a four-person industrials coverage team.",
  "subentries_label": "Selected Transaction Experience:",
  "subentries": [
    {
      "title": "$1.2B Cross-Border Acquisition of an Industrials Supplier",
      "dates": "2023",
      "bullets": [
        "Built the merger model and accretion / dilution analysis used in the board presentation",
        "Coordinated diligence across legal, tax, and commercial workstreams for a 6-week close"
      ]
    },
    {
      "title": "$250M Initial Public Offering of a Payments Company",
      "bullets": [
        "Drafted the S-1 business section and owned the comparable-companies analysis"
      ]
    }
  ]
}
```

A simpler, task-centric entry just uses `bullets` directly and omits the
`subentries` machinery:

```json
{
  "org": "Aperio Finance",
  "location": "Lagos, NG",
  "role": "Founder",
  "dates": "2021 – Present",
  "bullets": [
    "Built and shipped an FP&A SaaS product on React, Supabase, and the Claude API",
    "Automated client month-end reporting, cutting turnaround from 5 days to under 1"
  ]
}
```

| Field | Type | Notes |
|---|---|---|
| `org` | string | Employer / institution, optionally with division after a comma. |
| `location` | string | Right-aligned on the org baseline. |
| `role` | string | Title / degree. Right-aligned dates sit on this baseline. |
| `dates` | string | Use a real en dash for ranges: `"Jul 2022 – Present"`. Do not write `--`. |
| `summary` | string, optional | One line under the role, before bullets / subentries. |
| `bullets` | array of strings | Task-centric bullets. Each should be max two printed lines. |
| `subentries_label` | string, optional | Header for a project-centric block, e.g. `"Selected Transaction Experience:"`. |
| `subentries` | array, optional | Named deals / projects. Each `{ "title", "dates"?, "bullets" }`. |

## Formatting rules the caller must honor

- **En dashes for ranges**, never em dashes, never `--`. Example:
  `"2021 – Present"`, `"Jun 2023 – Aug 2023"`.
- **No terminal periods on bullets** (house style); be consistent.
- **Bullets max two lines.** If a bullet is long, shorten the text; do not rely
  on the renderer to fix overflow.
- **Unicode is fine.** xelatex handles accents, curly quotes, and symbols
  natively, so write `José`, `naïve`, `5%`, `$1.2B`, `R&D` directly.
- Put the strongest, most role-relevant entry first within Experience, and the
  strongest bullet first within each entry.
