# The Elite Finance Resume Standard

This is the rulebook the skill follows when transforming someone's raw CV into a
"Goldman Sachs level" resume. It is distilled from the canonical
investment-banking resume guidance (Mergers & Inquisitions, Wall Street Oasis,
Wall Street Prep). Follow it precisely. When a rule and a user instruction
conflict, follow the user, but tell them what you changed and why.

---

## 1. The non-negotiable principles

1. **Right length, never padded.** There is no fixed page limit. The resume is
   exactly as long as the candidate's real, relevant content and clean typography
   make it: one page for an early-career profile with little history, often two
   for an experienced hire, more for a senior leader with genuine scope. A
   recruiter spends roughly 30 seconds on the first pass, so what earns space is
   relevance and rigor, not length for its own sake. Prioritize ruthlessly and
   cut filler, but never amputate substantive, role-relevant content just to hit
   a page count, and never pad thin content to look longer. Let line spacing,
   margins, and font do their job; the page count is an output, not a target.

2. **Never fabricate.** This is an absolute ethical and practical line. The
   candidate has to defend every word in an interview. The skill restructures,
   sharpens, and reframes what is already there. It does not invent employers,
   titles, dates, deals, or metrics. Where a bullet clearly wants a number that
   the source does not provide, keep the qualitative phrasing OR insert a
   visible placeholder like `[quantify: e.g., % or $]` and tell the user to fill
   it. Never silently insert a plausible-looking figure.

3. **Density with clarity.** Every line earns its place. No filler, no
   soft verbs, no orphaned words taking a whole line. If a bullet wraps to a
   third line because of one or two words, tighten it to two lines.

4. **Consistency is the signal of rigor.** Same tense within a role (past tense
   for past roles, present for the current one), same date format everywhere,
   same punctuation pattern at the end of bullets (the house style here is no
   terminal period on bullets), aligned dates, identical spacing between
   sections. Inconsistency reads as carelessness, which is disqualifying in
   finance.

5. **No em dashes, ever.** Use en dashes (–) only for ranges such as
   `2021 – Present` or `Jun 2023 – Aug 2023`. Rewrite any sentence that wants an
   em dash into two clauses, a colon, or a comma. This applies to all generated
   resume text.

---

## 2. The four sections (and their order)

A classic finance resume has exactly four sections:

1. **Header** (no section title)
2. **Education**
3. **Work & Leadership Experience** (or just **Experience**)
4. **Skills, Activities & Interests** (a.k.a. **Additional Information**)

### Section order depends on who the candidate is

- **Student / recent graduate / breaking in:** Education goes FIRST (right after
  the header). GPA and test scores matter here. They have little full-time
  experience, so the school and recruiting pipeline is the lead asset.

- **Experienced hire (has real full-time work history):** Experience goes FIRST,
  Education drops to near the bottom. GPA is usually dropped entirely once
  someone has a few years of experience. An optional one-line professional
  summary may sit under the header. Most career-changers and working
  professionals fall here.

Detect which case applies from the source CV (years of full-time experience,
seniority of titles, whether they are currently a student) and set the section
order in the JSON accordingly. When unsure, default to experienced-hire order if
there is any substantial full-time history.

---

## 3. Header

- Name centered, clearly the largest text on the page.
- One contact line directly beneath, center-aligned, parts separated by a thin
  middle dot ( · ): `City, Country · +1 555 123 4567 · name@email.com`.
- Add clickable links (LinkedIn, portfolio, GitHub) as further dot-separated
  items on the contact line or a second line. Show a clean label, not a raw URL.
- US convention: no photo, no date of birth, no marital status, no nationality.
- Optional one-line summary (experienced hires only): a single italic sentence
  positioning the candidate. Keep it factual and specific. No "results-driven
  team player" cliches.

---

## 4. Education

- Reverse chronological. Each entry: institution, then degree / major, then
  graduation date (right-aligned), with location.
- Include GPA if strong and if the candidate is a student or recent grad. Format
  as `GPA: 3.8 / 4.0`. SAT/GMAT/GRE optional and only if impressive.
- Honors, relevant coursework, study abroad, scholarships, and finance clubs can
  go here as short sub-lines for students. Experienced hires keep this minimal:
  school, degree, year.
- Certifications (CFA, FMVA, CPA, etc.) can live here as a line or in the Skills
  / Additional Information section. For finance candidates the CFA designation or
  candidacy is worth surfacing prominently.

---

## 5. Work & Leadership Experience (the core)

2 to 4 entries, reverse chronological. Each entry header carries four pieces of
information with dates AND location right-aligned on the same baseline as the
employer:

```
Employer Name, Division                                   City, Country
Title                                                 Mon YYYY – Mon YYYY
```

Then choose ONE of two body structures per entry:

### 5a. Project-centric (use for deal / client / investment work)

Best for investment banking, private equity, hedge funds, consulting, corporate
development, FP&A on named initiatives, and any client-facing work. Structure:

1. A **summary sentence** describing the firm, group, or your mandate.
2. A labelled block, e.g. `Selected Transaction Experience:` (or
   `Selected Project Experience:`, `Selected Client Experience:`,
   `Selected Investment Experience:`).
3. Under it, 2 to 4 **named deals/projects**, each with a descriptive title and
   1 to 2 bullets. Titles read like:
   - `$250M Initial Public Offering of a Payments Company`
   - `$1.2B Cross-Border Acquisition in Industrials`
   - `Three-Statement Operating Model for a SaaS Carve-Out`

   You may anonymize a real client as "a [sector] company" if the source did so
   or if confidentiality is implied. Do not invent the existence of a deal.

### 5b. Task-centric (use for responsibility-based roles)

Best for part-time jobs, internships without discrete deals, operational roles,
non-finance experience, and early-career work. Structure:

1. An optional one-line summary of the role.
2. 3 to 5 bullets, each a distinct responsibility or accomplishment.

### The bullet formula

Every bullet follows: **strong action verb + what you did + quantified result.**

- Lead with a verb: Built, Led, Analyzed, Modeled, Negotiated, Automated,
  Sourced, Advised, Reconciled, Drove, Launched, Reduced, Delivered.
- Quantify the impact: dollars, percentages, headcount, time saved, rank,
  multiples, basis points. `Cut monthly close from 9 days to 4` beats
  `Responsible for improving the close process`.
- Maximum two lines per bullet. Use precise finance vocabulary (accretion /
  dilution, DCF, LBO, working capital, EBITDA bridge, variance, ARR) where it is
  accurate to the work. Never use jargon the candidate could not explain.
- No "responsible for," "helped with," "worked on," "duties included." Replace
  with the actual verb of the accomplishment.

---

## 6. Skills, Activities & Interests / Additional Information

A compact closing section, usually rendered as `Label: value` lines:

- **Technical / Skills:** modeling, languages, tools (Excel, Python, SQL, VBA,
  Bloomberg, Capital IQ, Tableau). List real proficiencies.
- **Certifications:** CFA, FMVA, CPA, Series exams, etc., if not already in
  Education.
- **Languages:** with honest proficiency levels (Fluent, Professional, Basic).
- **Activities / Leadership:** clubs, volunteering, competitions.
- **Interests:** 3 to 6 genuine, specific interests. Specific is memorable
  ("distance running, Nigerian jazz, chess") and gives an interviewer a hook.
  Avoid generic "reading, music, travelling."

Keep this section to 2 to 4 lines total on an experienced-hire resume.

---

## 7. Keeping it tight (editing for density, not for a page count)

The goal is a resume with no wasted space, whatever its length. When a draft
feels loose or padded, tighten it in this priority order:

1. Cut filler first: soft verbs, throat-clearing, generic interests. Trim
   Interests to a single line, then the oldest / least relevant experience
   bullets, then weaker sub-bullets.
2. Compress older roles to a single summary line (title, employer, dates) with
   no bullets.
3. Drop GPA and coursework (for experienced hires).
4. Tighten any bullet that wraps to a third line so it fits in two.

`--font-scale` is a typographic finish, not an editing tool: nudge it (0.97,
0.95, 0.93) only to balance a page or relax spacing, after the content is right.

Never cut: the most recent and most relevant role, quantified flagship
achievements, or anything central to the target job. A longer resume full of
real, relevant substance always beats a short one that dropped what mattered.

---

## 8. ATS friendliness (built in)

The renderer already produces an ATS-safe document: single column, standard
section headings, selectable real text (not images), no tables-as-layout, common
fonts. Preserve this. Do not add multi-column layouts, text boxes, or graphics
that a parser cannot read. Mirror real keywords from the target job description
into the Skills and Experience sections, but only truthfully.

---

## 9. Tailoring to the target role

If the user names a target role or company, tailor:

- **Investment banking / PE / corporate development:** classic style,
  project-centric entries, transaction language, deal sizes, no GPA if
  experienced.
- **Tech / fintech / solutions engineering / startup / founder's office:**
  `modern` style, mix of project- and task-centric, surface product, automation,
  stack, and shipped outcomes alongside the finance rigor.
- **Senior / leadership / CFO-track:** `executive` style, lead with a one-line
  summary, emphasize scope (team size, budget owned, P&L); let the length carry
  the breadth of real experience rather than squeezing it.

Reorder and reweight bullets so the most role-relevant accomplishments sit at the
top of the most recent entry. Do not change the facts; change the emphasis.
