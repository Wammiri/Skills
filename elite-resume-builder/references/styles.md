# Style Guide: classic, modern, executive

The renderer ships three styles. They differ in typeface, accent color, spacing,
and density. Pick based on the candidate and the target role. When in
doubt, use `classic`.

---

## `classic` (default): the Goldman / Wall Street standard

- **Typeface:** Liberation Serif (metric-equivalent to Times New Roman).
- **Color:** all black. Section headers are tracked, bold, all-caps with a thin
  black rule beneath.
- **Feel:** restrained, traditional, dense, authoritative. This is the look
  recruiters at bulge-bracket banks expect.
- **Length:** as long as the content warrants; typically one page for early
  career, one to two for an experienced hire. Tight and prioritized, never padded.

**Use for:** investment banking, private equity, hedge funds, equity research,
corporate development, asset management, anything in core / traditional finance,
and for students recruiting into those paths. This is the safe, correct default
for almost every finance candidate.

```
python scripts/render_resume.py data.json --style classic -o resume.pdf
```

---

## `modern`: finance meets technology

- **Typeface:** Carlito (metric-equivalent to Calibri), a clean humanist sans.
- **Color:** deep navy (#1F3A5F) accent on the name, section headers, and rules.
- **Feel:** contemporary and crisp while still conservative. Reads well at
  fintechs and startups without looking flashy.
- **Length:** as long as the content warrants; typically one to two pages.

**Use for:** fintech, solutions engineering, founder's office, product or
strategy roles at startups, growth-stage companies, and finance-plus-builder
profiles where showing technical range (automation, stack, shipped product)
helps. Good for a finance operator who also writes code.

```
python scripts/render_resume.py data.json --style modern -o resume.pdf
```

---

## `executive`: senior and leadership

- **Typeface:** Liberation Serif, set slightly larger and more open, with grey
  rules and a refined hierarchy.
- **Color:** near-black text with subtle grey rules.
- **Feel:** spacious, confident, senior. Designed to lead with a one-line
  professional summary and to carry scope (team size, budget, P&L ownership).
- **Length:** whatever the depth of real experience warrants, commonly two pages
  at this level. Do not pad; let genuine scope fill the space.

**Use for:** VP / Director / CFO-track / Head-of-Finance candidates, and anyone
with deep experience whose story needs a summary line and breadth of scope. Do
not use it to pad a junior resume; the extra space invites filler.

```
python scripts/render_resume.py data.json --style executive -o resume.pdf
```

---

## Tuning length and density

There is no page limit; length follows from the content. All three styles accept
`--font-scale` (default `1.0`) to fine-tune density: step down `0.97`, `0.95`,
`0.93` to tighten, or nudge up toward `1.03` to open things out. Below `0.93` the
type starts to look cramped, so prefer editing the content (see
`resume_standard.md`, section 7) over shrinking further. The renderer prints the
page count after every run for reference; if you pass an optional `--max-pages N`
it prints a soft note when exceeded but never fails the run.
