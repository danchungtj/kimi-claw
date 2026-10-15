---
name: "college-plan-builder"
description: "Generates a comprehensive, single-file HTML college plan page for an IB Diploma student. Covers university list, program deep dives, strategy, psych assessment, logistics, and email-ready summary. Invoke when user wants to create or update a student's college plan page."
---

# College Plan Builder

## Purpose

When a student needs a university application plan, this skill produces a complete, self-contained HTML page following the distilled best practices from 12 existing college plans in the `research/admissions/students/` folder. The page is structured for use in parent meetings, student consultations, and email summaries.

## When to Invoke

- User says "create a college plan for [student]"
- User says "build a college plan page"
- User says "make a university application plan"
- User says "update [student]'s college plan"
- User provides student info (IB score, subjects, target countries) and wants a plan

## Pre-Build Step: Read School Profile

**Before starting any college plan, read the TEHS school profile:**

`research/admissions/tehs-school-profile.md`

This file documents:
- All IB courses offered at TEHS (Groups 1-6 + Core)
- Courses NOT offered (critical constraints — e.g., no Math AI, no Geography, no ESS)
- IB grade distribution (mean 29.6, only ~8% score 34+)
- Matriculation statistics by destination
- Grading policies, dual diploma requirements, transcript procedures

**Why this matters:** The school profile determines what subject combinations are actually possible for each student. University requirements must be cross-checked against what TEHS offers. For example, ETH Zurich requires "Language A at HL" — the school profile confirms Chinese A Literature HL is available, making this requirement achievable.

## Input Requirements

Before building, gather or ask for:

1. **Student name** (English + Chinese if applicable)
2. **Predicted IB score** (or range)
3. **HL and SL subjects** (with specific scores if available)
4. **IELTS / language test status** — current score or "not yet taken"
5. **Career interests / target major**
6. **Target destination(s)** — HK, UK, AU, NZ, NL, JP, SG, CH, DE, etc.
7. **Student background** — extracurriculars, work experience, awards, portfolio items (where available)
8. **Meeting notes or parent concerns** (if a consultation happened)
9. **Program codes or university list** the student has already identified (if any)
10. **Entry year** (2027, 2028, etc.)

## Section Architecture (12 sections, in order)

### 1. Student Profile
2-column info grid. Fields: Name, Graduation, Program, Predicted IB Score (color-coded: good/warn/bad), HL Subjects, SL Subjects, IELTS/Language Test, Career Interests, Student Background, Target Destination(s).

### 2. Critical Callouts (conditional)
Placed BEFORE the Bottom Line so problems are visible immediately. Types:
- **Red callout** — Academic misalignment (e.g., target major requires strong math but math score is low)
- **Yellow callout** — Program code corrections, duplicate codes, invalid codes found during research
- **Teal callout** — Positive differentiator the student should leverage

### 3. Bottom Line (hero)
Gold gradient box with 3 paragraphs:
- **Assessment** — where the student stands relative to competitive ranges
- **Strategy** — application count per destination, key positioning
- **Key watch** — the single highest-risk item to monitor

### 4. University Application List
Color-coded table. Columns vary by destination but typically: Region, University, Program (with inline link), Code, IB Competitive Range, IELTS, Gap (student score minus competitive range, with +/− sign), Tier (Reach/Match/Safety). Each program name is a clickable `<a href="..." target="_blank">` link to the official program page. Region cells use `td.region-hk` / `td.region-uk` etc. for color coding.

### 5. Program Deep Dive
One `<h2>` per destination (e.g., "Hong Kong — Program Deep Dive", "United Kingdom — Program Deep Dive"). Within each:
- Brief intro paragraph (application system, key constraints like UCAS 5-choice limit)
- University cards (`uni-card` class) grouped by university, each card containing:
  - `<h3>` with university name, linked program name, code badge, tier badge
  - Requirements grid (2-col: IB Competitive / IELTS)
  - Program description — what the program covers, why it fits this student
  - Competitiveness analysis — gap calculation, buffer assessment
  - Tuition and deposit info

### 6. Application Strategy
Plan A / Plan B / Plan C (or Firm / Insurance / Safety), specific to the student's destinations. Includes:
- **UCAS 5-Choice Strategy** (for UK applications) — which 5 to pick, which to drop, and why
- **Cross-destination strategy** — how many applications per country, independence of HK Non-JUPAS applications
- **Timeline strategy** — early vs regular deadlines, test sitting windows

### 7. Psychological Assessment — Career Matching
2-column grid (`psych-grid`): Strengths (teal column) vs Concerns (red column). Each column has bulleted observations about:
- Academic alignment with target major
- Extracurricular / portfolio fit
- Personality and motivation indicators from meetings
- Parent expectations vs student preferences (if known)
- Career trajectory alignment

### 8. Student Consultation Notes (if meeting occurred)
Summary of what was discussed with the student and/or parents. May include:
- Student quotes (blockquote with speaker attribution)
- Parent concerns and priorities
- Key dynamics observed (e.g., student enthusiasm, hesitation, family pressure)
- Option cards (recommended/not recommended) if multiple pathways were discussed

### 9. Action Plan
Numbered or bulleted list with specific tasks and deadlines. Grouped by timeframe:
- **Immediate Actions (Before Sept 2026)** — test registration, document gathering, university shortlisting
- **Sept–Nov 2026** — application submission, early deadline programs
- **Dec 2026–Jan 2027** — regular deadlines, interview prep
- **Feb–Jul 2027** — offers, IB exams, results

### 10. Application Logistics
Per destination (one `<h3>` per country/region). Each subsection covers:

- **Application procedure** — how applications are submitted (direct to university, via UCAS, via centralized portal). Whether predicted grades or final grades are used:
  - *Predicted grades*: UK (UCAS), HK (Non-JUPAS), Singapore — applications use predicted IB grades
  - *Final grades*: Australia, New Zealand — rolling admission, can apply with predicted but offers are often conditional on final results; some programs accept students based on final IB scores released in July
  - *Mixed*: Some AU/NZ universities offer early conditional offers based on predicted grades, confirmed after final results
  - Note the specific mechanism for each destination
- **Deadlines** — early/advance, regular, final
- **Application fees** — per university
- **Tuition** — per year, non-local rate
- **Deposits** — confirmation deposit amounts
- **Visa** — type, cost, processing time, sponsor
- **IELTS / Language requirements** — minimum overall and band scores, alternatives accepted (e.g., IB English B HL grade, TOEFL, Duolingo), whether the student's current score meets the requirement
- **Documents checklist** — what to prepare (transcripts, predicted grades, personal statement, reference, passport, passport photo, portfolio, etc.)
- **Timeline** — month-by-month from application open to enrollment

### 11. Sources (optional)
For research-heavy pages. Formal source citations with clickable links to official university pages, admission handbooks, and government immigration sites.

### 12. Summary
Plain-text summary in a dark box (`#161b22` background, `#21262d` border, NOT the gold hero). Monospace font, `white-space:pre-wrap`. **No email formatting** — no subject line, no "Dear [parent]", no sign-off, no counselor contact line. Just succinct content:
- Student name, entry year, and strategy headline
- Track-by-track program list with key stats (IB, IELTS, cost, duration)
- Key decisions (2-4 bullets)
- Timeline (month-by-month bullets)
- One-line verification note

**User preference:** The summary should be a standalone quick-reference, NOT a letter to anyone. Remove all salutations and sign-offs.

## CSS Design System

All styles are inline in a `<style>` tag. No external CSS dependency beyond `research.css` for base reset.

### Color Palette

| Token | Hex | Usage |
|---|---|---|
| Background | `#0d1117` | Page background |
| Card background | `#161b22` | Cards, info items |
| Gold | `#d4a84b` | Headings, hero border, table header |
| Gold strong | `#f0d080` | Hero bold text |
| Teal | `#00d4aa` | Match/good/success |
| Red | `#f87171` | Reach/bad/critical |
| Yellow | `#fbbf24` | Safety/warn/caution |
| Link blue | `#58a6ff` | Inline links |
| Body text | `#c9d1d9` | Paragraphs |
| Muted text | `#8b949e` | Labels, subtitles |
| Heading text | `#e6edf3` | h3, card headers |
| Border | `#21262d` | Card borders, table rows |
| Border accent | `#30363d` | h2 underlines |

### Component Styles

#### Hero (Bottom Line)
```css
background: linear-gradient(135deg, rgba(212,168,75,0.12), rgba(212,168,75,0.04));
border: 1px solid #d4a84b; border-left: 6px solid #d4a84b;
border-radius: 10px; padding: 1.5rem 1.75rem;
```

#### Callouts
```css
.callout-teal   { background: rgba(0,212,170,0.06); border-left: 4px solid #00d4aa; }
.callout-yellow { background: rgba(251,191,36,0.08); border-left: 4px solid #fbbf24; }
.callout-red    { background: rgba(248,113,113,0.08); border-left: 4px solid #f87171; }
/* All: border-radius:8px; padding:1.1rem 1.3rem; margin:1.5rem 0; */
```

#### University Cards
```css
.uni-card { background:#161b22; border:1px solid #21262d; border-radius:8px; padding:1.25rem 1.5rem; }
.uni-card.reach   { border-left: 4px solid #f87171; }  /* Red */
.uni-card.match   { border-left: 4px solid #00d4aa; }  /* Teal */
.uni-card.safety  { border-left: 4px solid #fbbf24; }  /* Yellow */
```

#### Badges
```css
.badge.reach   { background: rgba(248,113,113,0.12); color: #f87171; }
.badge.match   { background: rgba(0,212,170,0.12); color: #00d4aa; }
.badge.safety  { background: rgba(251,191,36,0.12); color: #fbbf24; }
```

#### Links
```css
a { color: #58a6ff; text-decoration: none; }
a:hover { text-decoration: underline; }
.uni-card h3 a { color: #58a6ff; }
table a { color: #58a6ff; }
```

#### Email Box
```css
.email-box {
  background: #161b22; border: 1px solid #21262d; border-radius: 8px;
  padding: 1.5rem 1.75rem; margin: 1.5rem 0;
  font-family: Consolas, 'Courier New', monospace;
  font-size: 0.88rem; line-height: 1.8; color: #c9d1d9;
  white-space: pre-wrap;
}
```

#### Info Grid Items — CRITICAL
```css
.info-item .label { display:block; color:#8b949e; font-size:0.75rem; text-transform:uppercase; letter-spacing:0.06em; margin-bottom:0.25rem; }
.info-item .value { display:block; color:#e6edf3; font-size:0.95rem; }
```
**`display:block` is mandatory on both `.label` and `.value`.** Without it, the label and value render inline and text runs together (e.g., "Duration4 years" instead of stacking). This bug was found across 6 student plan pages — always include it.

## Classification System

| Tier | Color | Meaning | Card Class |
|---|---|---|---|
| REACH | Red `#f87171` | Student's score is below the competitive admitted range | `uni-card reach` |
| MATCH | Teal `#00d4aa` | Student's score is at or above the competitive admitted range | `uni-card match` |
| SAFETY | Yellow `#fbbf24` | Student's score is well above the competitive admitted range (+4+ points) | `uni-card safety` |

**Important:** Use **competitive IB ranges** (realistic admitted scores), NOT published minimums. Always show the gap: predicted score minus competitive range low end, with +/− sign.

## Quality Checklist (must complete before delivering)

0. **School profile verified** — HL/SL subject combinations cross-checked against `research/admissions/tehs-school-profile.md` to confirm all courses are actually offered at TEHS. Any university requirement that cannot be met with TEHS course offerings is flagged as a critical callout.

1. **Competitive scores used** — not published minimums. Show gap calculation for each program.
2. **Program codes verified** — each code checked against the official university admissions page. Invalid or duplicate codes flagged in a yellow callout with the correction.
3. **Inline links in table AND cards** — every program name is a clickable `<a href="..." target="_blank">` link to the official program page, in both the application list table and the deep-dive card headers.
4. **Links verified live** — WebFetch each URL to confirm it returns valid content. No dead links.
5. **HTML validated** — no empty `<a></a>` tags, no stray `</a>`, no broken markup. Grep for `target="_blank"></a>` and `</a></a>` after editing.
6. **Application procedure documented** — for each destination, clearly state whether applications use predicted grades or final grades, and the mechanism (direct, UCAS, centralized portal, rolling admission).
7. **IELTS / language requirements listed** — for each program, show the IELTS minimum (overall + band), any accepted alternatives (IB English B HL, TOEFL, Duolingo), and whether the student's current score meets the requirement.
8. **Student background included** — where available, include extracurriculars, work experience, awards, portfolio items, and any relevant personal context in the profile and psych assessment sections.
9. **Logistics complete** — deadlines, costs (tuition + fees + deposits + visa), documents checklist, month-by-month timeline for each destination.
10. **Summary** — plain text in a dark box (NOT gold hero). No email formatting, no salutations, no sign-offs. Just succinct content: tracks, key decisions, timeline. `display:block` on `.info-item .label` and `.value` verified.
11. **Index updated** — student card added to `students-index.html` in the appropriate year section.

## Output Convention

**File path:** `research/admissions/students/{student-name}-college-plan-{year}.html`
**CSS link:** `<link rel="stylesheet" href="../../research.css">`
**Back link:** `<a href="../students-index.html" class="back-link">&larr; Student Plans</a>`
**All page-specific styles:** inline in `<style>` tag within `<head>`

## Lessons Learned & User Preferences

### Summary Section — Plain Text, Not Email
- The bottom summary section should be **plain text in a dark box** (`#161b22` bg), NOT an email-formatted letter.
- Remove: subject lines, "Dear [parent]", sign-offs, counselor contact lines, "NEED TO DISCUSS?" sections.
- Keep: profile headline, track-by-track list, key decisions, timeline, verification note.
- The summary is a **standalone quick-reference**, not directed at anyone.

### CSS Bug — info-item label/value display:block
- `.info-item .label` and `.info-item .value` MUST have `display:block`.
- Without it, label and value render inline: "Duration4 years" instead of stacking on separate lines.
- This bug was found across 6 student plan pages. When fixing CSS bugs on one page, **check ALL student plan pages** for the same issue.

### HKU English B HL — Grade 6 Exception
- HKU requires **Grade 6** in IB English Language B (HL/SL) — NOT Grade 4.
- All other 7 HK UGC universities accept Grade 4 (HL): CUHK, HKUST, CityU, PolyU, HKBU, Lingnan, EdUHK.
- HKU also requires Grade 5 (not 4) for English Language A (HL/SL).
- Always state "7 of 8 UGC universities" — never "all 8" — when discussing English B HL as IELTS waiver.
- Source: `https://admissions.hku.hk/apply/international-qualifications/english-language-requirement`

### English B HL Predicted Grade — IELTS Waiver Mechanism
- Students apply with **predicted grades** (Nov-Jan).
- Universities issue **conditional offers** with English B HL grade as condition (Jan-Apr).
- Final IB results (July) confirm or deny the condition.
- If final grade falls short: offer may be withdrawn, or student must rapidly take IELTS by early August.
- Predicted grades are formal, evidence-based assessments (mock exams, IAs, EE, classroom performance) — not guesses.

### Adding Backup Plans to Existing Pages
- When adding a backup plan section (e.g., Plan D) to an existing student page, first **research whether the target university offers the desired major**.
- If the university doesn't offer the major (e.g., PolyU has no education faculty), identify the closest alternative (e.g., Applied Biology) and outline a two-step pathway (BSc → PGDE/MEd).
- Clearly distinguish between professional qualifications (PGDE = Registered Teacher status) and academic degrees (MEd = no automatic teacher status).

### Cross-Page Consistency
- When correcting a factual error (e.g., HKU Grade 6), **fix it across ALL pages** that reference it — student plans AND country pages.
- Add cross-references between pages (e.g., "The HK country page has been updated to reflect this" with a back-link).

## Destination-Specific Logistics Reference

### Hong Kong (Non-JUPAS)
- **Application procedure:** Direct to each university portal. Predicted grades used. Each HK university is independent — they do not see each other's applications.
- **Deadlines:** Sept 2026 open. Nov 2026 (HKU/CUHK Advance) – Jan 2027 (Regular).
- **IELTS:** 6.0 minimum (most universities). IB English B HL Grade 4 / SL Grade 5 may exempt.
- **Fees:** HKD 300–450 per university. Tuition ~HKD 145,000–198,000/year (non-local). Deposits HKD 20,000 (PolyU) to ~170,000 (HKU).
- **Visa:** Via university sponsor, 6–10 weeks, HKD 330–1,100.

### United Kingdom (UCAS)
- **Application procedure:** Via UCAS. Predicted grades used for application. Conditional offers confirmed by final IB results in July. Max 5 choices. One personal statement.
- **Deadlines:** Oct 15 2026 (Oxbridge/Medicine). Jan 13 2027 (equal consideration).
- **IELTS:** Typically 6.0–7.0 depending on university/program. Some accept IB English B HL Grade 6–7.
- **Fees:** UCAS fee £28.50. Tuition £20,000–£47,000/year (international). Visa application via CAS from university.
- **Visa:** UK Student Visa. Chinese nationals on differential evidence list (no separate financial proof).

### Australia
- **Application procedure:** Direct to each university or via agent. No central portal for international students. Rolling admission. Can apply with predicted grades — early conditional offers common. Offers confirmed after final IB results (July). Some programs (e.g., Pharmacy, Medicine) may require additional assessment.
- **Deadlines:** Rolling. Main intakes: Feb 2027 and Jul 2027. Apply 2–3 semesters ahead.
- **IELTS:** 6.0–7.0 depending on program. Pharmacy/Health typically 7.0.
- **Fees:** Application fee A$100–125 (some free). Tuition A$30,000–62,000/year. OSHC health insurance ~A$600/year.
- **Visa:** Subclass 500. Cost A$2,500 (from Jul 2026). Financial proof: A$29,710/year + tuition + travel.
- **Post-study:** 485 visa: 2 years for bachelors, age ≤35.

### New Zealand
- **Application procedure:** Direct to each university. Rolling admission. Apply with predicted grades — conditional offers common. Confirmed after final IB results. Some programs require portfolios or interviews.
- **Deadlines:** Rolling. Main intake: Feb/Mar 2027. Apply by Oct/Nov 2026.
- **IELTS:** 6.0–6.5 typical.
- **Fees:** Application free at most universities. Tuition NZ$28,000–45,000/year.
- **Visa:** Student Visa. Financial proof required.

### Netherlands
- **Application procedure:** Direct to university via Studielink (centralized portal) or university's own system. Some programs use numerus fixus (selection). Predicted grades may be accepted — check per program. Often, final diploma required for unconditional offer.
- **Deadlines:** Jan 2027 (most programs). Numerus fixus: Jan 15 2027.
- **IELTS:** 6.0–6.5 typical. Some accept IB English B HL.
- **Fees:** Tuition €8,000–18,000/year (non-EU).

### Singapore
- **Application procedure:** Direct to each university. **Uses actual IB results** (July release) for admission decisions, not predicted grades. NUS/NTU/SMU may accept predicted grades for conditional offers but final decision on actual scores.
- **Deadlines:** Feb–Mar 2027 (for actual IB results cycle).
- **IELTS:** 6.5–7.0 typical. Some accept IB English B HL.

### Japan (SGU / English-medium)
- **Application procedure:** Direct to each university. Application periods vary (some as early as Aug–Oct 2026 for Apr 2027 intake, others Jan–Feb 2027 for Sep 2027 intake). Predicted grades may be accepted. Some require standardized tests (SAT, ACT, IB specific scores).
- **IELTS:** 5.5–6.5 typical depending on program (SGU programs). Some accept IB English B.

### Switzerland / Germany
- **Application procedure:** Varies. Switzerland: direct to university, may require entrance exam (ETH). Germany: via uni-assist for international qualifications. **Final IB diploma required** — predicted grades generally not accepted. APS certification required for Chinese mainland students applying to Germany.
- **Deadlines:** Jan–Apr 2027 for Sep 2027 entry (Switzerland). Jul 15 2027 for German winter semester.
- **IELTS:** Varies. Switzerland: proof of language proficiency in German/English. Germany: TestDaF/DSH for German programs, IELTS for English programs.

## Existing College Plans (reference implementations)

| Student | File | Destinations | Notable Features |
|---|---|---|---|
| Wally | wally-college-plan-2027 | HK + UK | Competitive scores, inline links, code validation, UCAS strategy, dual-destination logistics |
| Benny | benny-college-plan-2027 | HK | Critical issue callout (academic misalignment), psych grid, parent notes |
| Selena | selena-college-plan-2027 | AU + HK | AU/PR pathway, pharmacy licensing, logistics with visa details |
| Olivia | olivia-college-plan-2027 | HK + MY + NZ | Multi-destination, 3-country logistics |
| Vivian | vivian-college-plan-2027 | HK | Dream school deep dive, insider intelligence, program type tags |
| Oscar | uk-maths-admissions-oscar | UK + SG | 19-section research guide, TMUA timeline, China test restrictions |
| Ivy | hk-admissions-ivy-2027 | HK + AU | Career licensing, PR pathway, physiotherapy comparison |
| Alina | esat-china-guide-alina-2027 | UK (Cambridge) | ESAT guide, checklist format, China-specific dates |
| Aerylin | jp-sgu-admissions-aerylin-2027 | JP | SGU programs, Japan-specific application periods |
| Ma Shenpei | ch-de-admissions-mashenpei-2027 | CH + DE | Blocker analysis, pathway alternatives, bilingual |
| Vic | vic-college-plan-2027 | NL + HK + CA | 3+2 pathway, HK &amp; Canada applications, foundation/pathway programs, infographic |
| Zoe | zoe-meeting-summary | Multi | Meeting format, option cards, quote blocks |
