---
name: "university-admissions-research"
description: "Builds verified university admissions research pages for international students. Invoke when user asks to research undergraduate/postgraduate entry requirements, deadlines, tests, or application strategy for a specific country, university, or student profile."
---

# University Admissions Research Skill

Produces a structured, fact-checked HTML research page for international students applying to universities abroad. The output is modeled on the `uk-maths-admissions-ib.html` project, but generalized so it can be reused for any country, student nationality, or curriculum (IB, A-Level, AP, Gaokao, etc.).

## When to Invoke

**Trigger:** User asks to research university admissions requirements, deadlines, tests, or strategy for a specific student profile, country, or set of universities.

Examples:
- "Research UK admissions for an IB student from China who wants to study math"
- "What does a Singaporean student need to get into US computer science programs?"
- "Make a guide for applying to Canadian universities with A-Levels"
- "Build a page about Australian university deadlines for international students"

**Output:** HTML page in `/research/` folder + optional infographics. After the page is created, the skill **must** invoke `research-debunker` to audit links, dates, facts, and logic before presenting the final result to the user.

---

## Workflow Overview

```
STUDENT PROFILE + COUNTRY/UNIVERSITIES
    │
    ├─► Phase 1: Gather Inputs
    │       │
    │       ├─► Student nationality / passport
    │       ├─► Curriculum + predicted/final grades
    │       ├─► English language test (IELTS, TOEFL, Duolingo, etc.)
    │       ├─► Target subject / major
    │       ├─► Target country or specific universities
    │       └─► Entry cycle / intake year
    │
    ├─► Phase 2: Research
    │       │
    │       ├─► Official admissions portals (UCAS, Common App, etc.)
    │       ├─► University course pages and entry requirements
    │       ├─► Standardized tests (SAT, ACT, TMUA, MAT, STEP, GRE, GMAT, etc.)
    │       ├─► English language policies
    │       ├─► Visa and financial evidence requirements
    │       ├─► Fees, scholarships, living costs
    │       └─► Key deadlines
    │
    ├─► Phase 3: Build HTML Page
    │       │
    │       ├─► Use research/research.css as master stylesheet
    │       ├─► Add bilingual language toggle if Chinese version requested
    │       ├─► Include data tables, executive summary, action checklist
    │       ├─► Cite official sources with links
    │       └─► Generate infographics if useful (timelines, comparison charts)
    │
    ├─► Phase 4: Audit with research-debunker
    │       │
    │       └─► Verify links, dates, requirements, and logic
    │
    └─► Phase 5: Finalize
            │
            ├─► Apply fixes from audit
            ├─► Validate HTML
            ├─► Compress images to <100KB
            └─► Update research/index.html if new page is created
```

---

## Phase 1: Gather Inputs

If the user does not explicitly provide all details, ask targeted clarifying questions before researching.

Required context:
1. **Student name or pseudonym** (e.g., "Oscar") — for personalization and file naming.
2. **Nationality / passport** — determines visa rules, differential evidence status, international fees.
3. **Curriculum** — IB, A-Level, AP, Gaokao, SAT/ACT, other local diploma.
4. **Subjects / predicted grades** — especially any math/science/English requirements.
5. **English proficiency** — IELTS, TOEFL, Duolingo, English as first/second language.
6. **Target subject / major** — exact field matters for prerequisites and tests.
7. **Target country** — or specific university shortlist.
8. **Entry year / intake** — e.g., 2027 fall entry.
9. **Budget constraints** — if relevant for fee/living-cost analysis.
10. **Need Chinese translation?** — if yes, create `-zh.html` page with simkai font and language toggle.

---

## Phase 2: Research

### 2.1 Official Sources (Priority Order)

Always prefer primary sources:
1. **National application portals** — UCAS (UK), Common App / Coalition (US), OUAC (Canada), UAC (Australia), Studielink (Netherlands), etc.
2. **University course pages** — entry requirements, prerequisites, tests.
3. **Government visa sites** — UKVI, USCIS/SEVIS, IRCC, Home Affairs, etc.
4. **Official test websites** — College Board, UAT-UK, CAAT, ETS, IDP, British Council.

Avoid relying solely on third-party aggregators (study-abroad consultancies, generic blogs). If used, flag them as secondary and pair with official sources.

### 2.2 Standard Sections to Research

Every admissions research page should cover these sections where relevant:

| Section | Contents |
|---------|----------|
| **Quick Context** | Student profile summary in a highlighted box |
| **Executive Summary** | Key findings + critical path for the student |
| **Application Timeline** | Portal opening, test registration, deadlines, results dates |
| **University / Course Requirements** | Table with IB/A-Level/AP/Gaokao equivalents, HL/SL requirements, tests |
| **Admissions Tests** | Which tests, who requires them, registration links, dates, competitive scores |
| **English Language Requirements** | IELTS/TOEFL/Duolingo scores, waivers, HL English substitutions |
| **Subject-Specific Pathways** | Quantitative finance, engineering, medicine, CS specializations |
| **Official Course Page Links** | Direct links to every university course |
| **Fees & Funding** | Tuition, living costs, scholarships, total estimated budget |
| **Visa & Immigration** | Visa type, CAS/I-20/CoE, financial evidence, health surcharge, TB test |
| **Application Strategies** | 2-4 alternative shortlists based on test scores / risk tolerance |
| **Key Resources & Links** | Portals, test booking, visa pages, scholarships |
| **Action Checklist** | Month-by-month what-to-do, optionally visualized with infographics |
| **References** | Numbered list of all sources with full URLs |

### 2.3 Fact-Gathering Checklist

For each university / course:
- [ ] IB / A-Level / AP / local-curriculum points requirement
- [ ] HL subject requirements (especially math, science, English)
- [ ] Admissions test requirement and registration link
- [ ] English language requirement and waiver policy
- [ ] International tuition fee
- [ ] Course-specific notes (interviews, portfolios, work experience)
- [ ] Application deadline (early / regular / rolling)
- [ ] Offer type (conditional / unconditional / rolling admissions)

---

## Phase 3: Build HTML Page

### 3.1 File Naming

- English: `/research/<country>-<subject>-admissions-<curriculum>.html`
  - Example: `uk-maths-admissions-ib.html`
- Chinese: `/research/<country>-<subject>-admissions-<curriculum>-zh.html`
  - Example: `uk-maths-admissions-ib-zh.html`

### 3.2 HTML Template

Use `/research/research.css` as the master stylesheet. Include a language toggle if a Chinese version exists.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>[Country] [Subject] Admissions: [Curriculum] Guide for [Student] ([Year] Entry)</title>
  <link rel="stylesheet" href="research.css">
  <style>
    .lang-toggle { display: flex; gap: 0.5rem; align-items: center; margin-bottom: 1rem; }
    .lang-toggle a { color: #8b949e; text-decoration: none; font-size: 0.875rem; padding: 0.25rem 0.5rem; border-radius: 4px; }
    .lang-toggle a:hover { color: #00d4aa; }
    .lang-toggle a.active { background: rgba(0, 212, 170, 0.2); color: #00d4aa; }
  </style>
</head>
<body>
  <div class="container">

    <div class="lang-toggle">
      <span>Language:</span>
      <a href="[english-file].html" class="active">English</a>
      <a href="[chinese-file].html">中文</a>
    </div>

    <h1>[Country] [Subject] Admissions: [Curriculum] Guide for [Student]</h1>

    <!-- Sections in order from Phase 2.2 -->

  </div>
</body>
</html>
```

For Chinese pages, load simkai font:

```css
@font-face {
  font-family: 'Kaiti';
  src: url('../fonts/simkai.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}
body { font-family: 'Kaiti', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif; line-height: 1.8; }
h1, h2, h3, h4 { font-family: 'Kaiti', ...; }
```

### 3.3 Tables

Use clean HTML tables with `<th>` headers. Make sure every table cell is properly closed.

### 3.4 Images & Infographics

- Store generated infographics in `/research/images/<project-slug>/`
- Compress all images to <100KB before insertion: `python scripts/compress.py --dir "./research/images/<project-slug>" --max-size 100 --delete-originals`
- Reference compressed JPG files in HTML, not original PNGs
- Add `loading="lazy"` to all `<img>` tags

### 3.5 Update Research Index

Add a card for the new page in `/research/index.html`. Update post count. If a Chinese version exists, add a separate card for it.

---

## Phase 4: Audit with research-debunker

**This step is mandatory.** After the HTML page is complete, invoke the `research-debunker` skill to fact-check the content.

Audit focus areas:
1. **Links** — every URL resolves, no HTTP links to HTTPS sites, no broken course pages
2. **Dates** — application open/close dates, test registration windows, visa fee validity
3. **Facts** — entry requirements match official sources, no contradictory statements
4. **Logic** — strategies align with deadlines, English waivers match actual policies
5. **Missing context** — visa fees, maintenance funds, test score scales are current

Present audit findings to the user. Ask before applying fixes unless user says "apply fixes directly."

---

## Phase 5: Finalize

1. Apply audit fixes.
2. Validate HTML with Python's `HTMLParser`:
   ```bash
   python -c "from html.parser import HTMLParser; p = HTMLParser(); p.feed(open('research/<file>.html', encoding='utf-8').read()); print('OK')"
   ```
3. If images were generated or downloaded, verify they are staged (`A`) not untracked (`??`):
   ```bash
   git status --short research/images/<project-slug>
   ```
4. Commit when user says "push."
5. After pushing, follow AGENTS.md MVP checklist:
   - Offer to create memory artifacts in `/memories/`
   - Offer to codify new hard rules into `AGENTS.md`

---

## Downloadable Resources (PDFs, Past Papers)

When supplying downloadable files (past papers, specimen tests, guides), follow these rules:

### File hosting
- Store PDFs in a dedicated subfolder: `research/<project-slug>/`
- Remove the folder from `.gitignore` and push to GitHub so links work on the live site.
- Create a standalone HTML download page organizing files by year/category, with clear descriptions.

### Batching large binary pushes
- **Rule:** Push large binary files (PDFs, images) in batches of **10 files or ~5MB per push**.
- **Why:** VPN connections may time out on large single pushes (19MB+). Smaller batches succeed reliably.
- **Process:**
  1. Soft-reset so all files are untracked: `git reset HEAD --soft`
  2. Unstage everything: `git reset HEAD research/<folder>/`
  3. Add and commit in batches by year group (e.g., 2016-2017, 2018-2019, etc.)
  4. Push each batch immediately after commit.
  5. Verify the remote caught up after each push with `git ls-remote origin refs/heads/main`.

### Prominent download callout
- Don't bury download links in inline text or table cells.
- Use a visually distinct callout box (`.warning` or `.success` div) with a colored button linking to the downloads page.
- Place it immediately after the relevant section where the user would first need the resource.

---

## Hard Rules

- **Primary sources only for requirements** — official university and government pages; third-party sites only as supporting context.
- **Cite every factual claim** with a footnote or inline link.
- **No CDNs** — all dependencies from `/libs`; Chinese pages use local `/fonts/simkai.ttf`.
- **Images must be compressed** to <100KB before insertion.
- **Always audit with research-debunker** before calling the page complete.
- **Never push without explicit user approval.** Do not `git push origin` after committing. Commit locally; wait for Dan to say "push" before sending to remote. (Reinforced 2026-07-09: "Don't push to git." — pushes should always be a separate, explicit ask.)
- **Workflow integration** — for end-to-end student admissions planning, use the workflow at `.agent/workflows/university-admissions-plan.md`. The workflow orchestrates student intake, research, HTML page creation via this skill, infographics, and audit.
- **Show costs in RMB alongside original currency** — TEHS families budget in CNY. For any cost originally in another currency (GBP, USD, AUD, CAD, EUR, etc.), display the RMB equivalent inline in the format `<original> ≈ ¥<rounded CNY>`. Add a one-line note with the conversion rate and date used. Use approximate spot rate (1 GBP ≈ 9.10 CNY, 1 USD ≈ 7.20 CNY — verify current rate before publishing).

---

## School & Counselor Context (TEHS)

This skill is designed for **Daniel Chung**, Head Counselor at Tianjin Experimental High School International Division (TEHS.ID.IB). When building admissions research pages for TEHS students, always assume these defaults unless the user specifies otherwise:

### Student Profile Defaults
| Attribute | Default |
|-----------|---------|
| School | Tianjin Experimental High School (TEHS), International Division |
| Curriculum | IB Diploma Programme (IB Code: 001788) |
| Nationality | 99% Chinese passport holders |
| Application status | International students when applying to western universities |
| English proficiency | English B HL (or SL); IELTS or TOEFL required (60% take IELTS, 40% TOEFL) |
| Destinations | Canada (51%), UK (18%), US (11%), Hong Kong (9%), Australia (6%), Other (5%) |

### Available IB Subjects (TEHS.ID.IB)
| Group | HL Options | SL Options |
|-------|-----------|-----------|
| Group 1 (Studies in Lang & Lit) | Chinese A1 HL | Chinese A1 SL |
| Group 2 (Language Acquisition) | English B HL | English B SL |
| Group 3 (Individuals & Societies) | Economics HL, Business & Management HL | Economics SL, Business & Management SL |
| Group 4 (Sciences) | Biology HL, Chemistry HL, Physics HL | Biology SL, Chemistry SL, Physics SL |
| Group 5 (Mathematics) | **Math AA HL** (only AA offered, no AI) | Math AA SL |
| Group 6 (Arts) | Visual Arts HL | Visual Arts SL |
| Core | TOK (English or Mandarin), EE Research Skills, CAS |

**Key constraints:**
- **No Math AI offered** — all TEHS students take Analysis and Approaches. When researching entry requirements, only report Math AA compatibility.
- **No Further Math HL offered** — students cannot submit a second HL math subject for Cambridge/LSE math programs that list it as preferred.
- **Chinese A1** is the literature course, not Language & Literature.

### Realistic Score Ranges
TEHS IB Diploma Programme grade distribution (2020-2025):
| Range | % of students |
|-------|---------------|
| 19-24 | 24% |
| 25-30 | 46% |
| 31-36 | 20% |
| 37-42 | 7% |
| 43-45 | 1% |

- **Mean:** 29.6 | **Median:** 28.5 | **Std Dev:** 2.6
- Only ~8% of students score 37+. When suggesting university strategies, calibrate to realistic score ranges.
- **No class rank, no GPA** — TEHS does not provide these. IB 1-7 grades only.

### Counselor Info
- **Counselor:** Daniel Chung, Head Counselor (dan.chung@tehsib.com)
- **IB Coordinator:** Lu Gan (lgan@tehsib.com)
- **School website:** http://tehsib.org/ (English), http://www.tjsyzx.cn (Mandarin)
- **IB school page:** http://www.ibo.org/school/001788/
- **No educational agents** — students apply directly; transcripts mailed via DHL with security features.

### Reference
Full school profile: [`plans/Tianjin Experimental High School Profile.html`](../../plans/Tianjin%20Experimental%20High%20School%20Profile.html)

---

## Example Output Structure

See existing file: `research/uk-maths-admissions-ib.html`
