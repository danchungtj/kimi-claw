# University Admissions Planning Workflow

## Purpose

End-to-end workflow for creating a personalized university admissions research page for a TEHS IB Diploma student. Orchestrates student intake, research, HTML page generation, infographic creation, fact-checking audit, and push to production.

## Quick Start Checklist

1. [ ] Read `skills/university-admissions-research/SKILL.md`
2. [ ] Read `plans/Tianjin Experimental High School Profile.html` for school context
3. [ ] Gather student intake data (Phase 1)
4. [ ] Create a `plans/<student-slug>/.plan.md` with TODO tracking
5. [ ] Research universities and requirements (Phase 2)
6. [ ] Build HTML page(s) using the university-admissions-research skill (Phase 3)
7. [ ] Ask user about timeline infographics (Phase 4)
8. [ ] Run `research-debunker` audit (Phase 5)
9. [ ] Apply audit fixes and validate HTML
10. [ ] Commit and push when user says "push"

---

## Phase 1: Student Intake — Clarifying Questions

**Goal:** Gather everything needed to research accurately. Ask targeted questions — don't assume.

### Step 1.1: Ask the Essential Questions

Before any research begins, ask the user (Daniel Chung, Head Counselor):

1. **Student name or pseudonym** — for personalization in the HTML page.
2. **IB subjects** — which HL/SL combination is the student taking? (Reference TEHS curriculum: Chinese A1, English B, Econ/B&M, Biology/Chem/Physics, Math AA, Visual Arts are the available courses.)
3. **Predicted or actual IB scores** — what range are we working with? (Reference TEHS distribution: mean 29.6, median 28.5 — calibrate expectations.)
4. **Target major / career intent** — e.g., Mathematics, Engineering, Business, Computer Science, Medicine, Law, Art & Design.
5. **Target countries** — UK, US, Canada, Australia, Hong Kong, Singapore, Netherlands, etc. (Reference TEHS destination stats: 51% Canada, 18% UK, 11% US — these are the most common.)
6. **Entry year / intake** — which academic year? E.g., 2027 fall, 2028 fall.
7. **Budget constraints** — any upper limit on annual tuition + living costs?
8. **English proficiency** — English B HL or SL? IELTS/TOEFL taken or planned? Score?
9. **Need Chinese translation?** — most TEHS parents read Chinese; offer to create a `-zh.html` version.
10. **Any non-negotiable preferences?** — must be in a big city, must be near relatives, must have co-op/internship, etc.

### Step 1.2: Create `.plan.md` in `/plans/`

After gathering answers, create a plan file:

```
plans/<student-slug>/.plan.md
```

The plan template:

```markdown
# University Admissions Plan: [Student Name]

**Date:** [Today's date]
**Counselor:** Daniel Chung, TEHS.ID.IB
**Entry year:** [Year]

## Student Profile
- Name: [Student name]
- IB Subjects: [HL list] / [SL list]
- Predicted/actual IB: [Score or range]
- English: English B [HL/SL], IELTS/TOEFL [score if known]
- Target major: [Major]
- Career intent: [Brief description]
- Target countries: [List]
- Budget: [If specified]

## TODO
- [ ] Research [Country 1] universities
- [ ] Research [Country 2] universities
- [ ] Build English HTML page
- [ ] Build Chinese HTML page (if requested)
- [ ] Generate timeline infographics (if requested)
- [ ] Audit with research-debunker
- [ ] Push to git (when Dan says "push")
```

### Step 1.3: Confirm with User

Present the plan.md content and ask:
> "Does this look right? Anything missing or any preferences I should know before I start researching?"

---

## Phase 2: Research

**Goal:** Gather verified entry requirements, deadlines, fees, and visa info for every target university/country.

### Step 2.1: Research Strategy

For each target country, research in this order:

1. **Official admissions portals** — UCAS (UK), Common App (US), OUAC (Canada), UAC (Australia), etc.
2. **University course pages** — entry requirements, IB specifics, prerequisites, admissions tests.
3. **Standardized tests** — TMUA, STEP, SAT, ACT, etc.
4. **English language requirements** — IELTS/TOEFL minimums, IB English B waivers.
5. **Visa/immigration** — student visa type, financial evidence, health requirements, differential evidence lists.
6. **Fees & living costs** — international tuition, housing, total annual estimate in CNY for parent reference.

### Step 2.2: TEHS-Specific Context (Always Apply)

When reporting requirements:

- **Math AA only** — TEHS does not offer Math AI. Only assess compatibility with Math AA.
- **No Further Math HL** — don't list "Further Math HL preferred" without noting it's not available at TEHS.
- **Chinese A1** is the literature course — not Lang & Lit. When universities specify "Literature" vs "Language & Literature," report correctly.
- **English B** — TEHS students take English B (language acquisition), not English A (literature). English B HL at grade 6+ is accepted as IELTS alternative at many but not all universities.
- **Realistic score calibration** — when suggesting universities, use TEHS grade distribution. Don't recommend strategies that require 40+ unless the student's predicted grades support it.

### Step 2.3: Strategy Tiers

For each country, produce 3-4 application strategies keyed to different score/test ranges:

| Tier | Typical IB range | Description |
|------|-----------------|-------------|
| A (Stretch) | 38+ | Top-ranked programs requiring admissions tests |
| B (Competitive) | 34-38 | Strong programs, may need test scores |
| C (Balanced) | 28-34 | Good programs, no admissions tests |
| D (Safe) | 24-28 | Entry-guaranteed or foundation pathways |

---

## Phase 3: Build HTML Research Page

**Goal:** Create a professional, fact-checked HTML research page.

### Step 3.1: Invoke the Skill

Reference the full workflow in `skills/university-admissions-research/SKILL.md`. The skill provides:
- HTML template with CSS
- Section structure (executive summary, timeline, requirements table, visa, strategies, resources)
- Chinese translation workflow with simkai font
- Research index card update instructions

### Step 3.2: Page Requirements

- Use `research/research.css` as master stylesheet.
- Speak directly to the student ("you"/"your"), not in third person.
- No post-date on the page.
- If Chinese version requested, add language toggle linking both pages.
- All factual claims must have inline citations or numbered references.

### Step 3.3: If Downloadable Resources Exist

If past papers, specimen tests, or guides are available:
- Create a standalone download page organized by year/category.
- Link via a prominent callout box (not inline text).
- Remove folder from `.gitignore` and push PDFs in batches of ~10 files / ~5MB each.

---

## Phase 4: Infographics (Ask First)

**Goal:** Ask the user whether they want timeline infographics for the student.

### Step 4.1: Ask the Question

After the HTML page structure is complete, ask:

> "Would you like me to generate calendar-month infographics for [student]'s timeline? These would visualize the key dates and action items from the cheat sheet section — organized into phases (e.g., June-Sep, Oct-Jan, Feb-Sep) with callouts pointing to specific deadlines. I can generate these using our Replicate skill (Nano Banana Pro)."

### Step 4.2: If Yes — Generate

1. Create batch prompt JSON with 3 prompts (Phase 1, Phase 2, Phase 3 date ranges).
2. Dry-run first: `python scripts/replicate_batch.py --prompts <file>.json --output-dir "./research/images/<slug>" --dry-run`
3. Generate: `python scripts/replicate_batch.py --prompts <file>.json --output-dir "./research/images/<slug>"`
4. Compress: `python scripts/compress.py --dir "./research/images/<slug>" --max-size 100 --max-width 800 --delete-originals`
5. Insert images into HTML with `loading="lazy"`.
6. Delete temporary JSON file.

### Step 4.3: If No — Skip

Continue directly to Phase 5.

---

## Phase 5: Audit with research-debunker

**Goal:** Fact-check the entire page before presenting to the user.

### Step 5.1: Run Audit

The audit must verify:
- **Links** — every URL resolves, no HTTP → HTTPS mismatches.
- **Dates** — application deadlines, test windows, visa fee validity.
- **Requirements** — IB grades, English waivers, test score scales all match official sources.
- **Logic** — strategies align with deadlines; no contradictory statements.
- **Missing context** — current fee figures, test score scales, visa rules.

### Step 5.2: Present and Fix

Present audit findings to the user. Ask before applying fixes unless the user says "apply fixes directly."

### Step 5.3: Validate

```bash
python -c "from html.parser import HTMLParser; p = HTMLParser(); p.feed(open('research/<file>.html', encoding='utf-8').read()); print('OK')"
```

---

## Phase 6: Finalize

1. Apply all audit fixes.
2. Compress any generated images to <100KB.
3. Verify images are staged (`A`) not untracked (`??`):
   ```bash
   git status --short research/images/<project-slug>
   ```
4. Update `research/index.html` with a card for the new page(s).
5. Commit and push when Dan says "push."
6. After pushing, offer to create memory artifacts in `/memories/`.

---

## Reference: TEHS Quick Facts

| Item | Value |
|------|-------|
| School | Tianjin Experimental High School, International Division |
| Program | IB Diploma Programme (IB Code: 001788) |
| Students/cohort | ~26 per year |
| Nationality | 99% Chinese passport holders |
| Language of instruction | 90% English |
| Top destinations | Canada (51%), UK (18%), US (11%) |
| IB grade mean | 29.6 |
| % scoring 37+ | ~8% |
| Math offered | Math AA HL/SL only (no AI, no Further Math) |
| English offered | English B HL/SL (not English A) |
| Group 1 | Chinese A1 HL/SL |
| GPA/rank | Not provided |
| School profile | `plans/Tianjin Experimental High School Profile.html` |
| Counselor | Daniel Chung (dan.chung@tehsib.com) |

---

## Reference: Skill & Memory Locations

| Resource | Path |
|----------|------|
| University admissions skill | `skills/university-admissions-research/SKILL.md` |
| Admissions workflow | `.agent/workflows/university-admissions-plan.md` |
| School profile | `plans/Tianjin Experimental High School Profile.html` |
| Example output (UK+SG) | `research/uk-maths-admissions-ib.html` |
| Memory: Oscar 2026-06-26 | `memories/oscar-uk-singapore-admissions-2026-06-26.md` |
