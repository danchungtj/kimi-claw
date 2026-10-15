# College Plan Builder — Workflow

## Step 0: Read School Profile

**Before anything else, read `research/admissions/tehs-school-profile.md`.**

This is critical because:
- It lists all IB courses TEHS actually offers (and which are NOT available)
- It shows the IB grade distribution (mean 29.6) to contextualize student scores
- It documents transcript/counseling procedures (blue seal = predicted, red seal = final)
- University requirements must be cross-checked against TEHS course offerings

When building the plan, verify every HL/SL subject combination against the school profile. If a university requires a subject TEHS doesn't offer, flag it as a critical callout.

## Step 1: Gather Student Information

Ask the user for (or collect from meeting notes / existing files):

- **Name** (English + Chinese)
- **Entry year** (2027, 2028, etc.)
- **Predicted IB score** (or range)
- **HL subjects** and **SL subjects** (with individual scores if available)
- **IELTS / language test status** — current score or "not yet taken"
- **Career interests / target major**
- **Target destination(s)**
- **Student background** — extracurriculars, work experience, awards, portfolio, personal context
- **Meeting notes** — if a consultation already happened, get the notes file or summary
- **Program codes / university list** — if the student or parent already identified specific programs
- **Parent concerns** — financial constraints,地理位置 preferences, career expectations

Check `research/admissions/students/` for any existing page about this student. Check `zoe_meeting.txt` or similar files for raw meeting notes.

## Step 2: Research Universities and Programs

For each target destination:

1. **Identify programs** that match the student's career interests and IB level
2. **Find competitive IB ranges** — NOT published minimums. Search for:
   - University admission statistics pages
   - Non-JUPAS admission score ranges (HK)
   - "Admitted students" or "successful applicant" profiles
   - Web search for `[university] [program] IB admitted score range 2025 2026`
3. **Find official program page URLs** — the direct link to the program's admissions or course page. URL patterns:
   - CUHK: `https://admission.cuhk.edu.hk/programme/{code}/`
   - HKU: `https://www.admissions.hku.hk/programmes/undergraduate-programmes/{slug}`
   - PolyU: `https://www.polyu.edu.hk/study/ug/jupas/2026/{code}`
   - UK universities: search `[university] [course] [year] entry site:ac.uk`
4. **Find IELTS / language requirements** for each program:
   - Overall minimum and band minimums
   - Accepted alternatives (IB English B HL grade, TOEFL, Duolingo, PTE)
   - Whether the student's current IELTS score meets the requirement
5. **Find application procedure details** for each destination:
   - How to apply (direct, UCAS, portal)
   - Whether predicted or final grades are used
   - Whether there are interviews, portfolios, or admissions tests
   - Early vs regular deadlines

Record all findings in a structured format before building the page.

## Step 3: Verify Program Codes

For each program code the student provided:

1. Check the code against the official university admissions page
2. If the code is invalid → search for the correct code by program name
3. If the code is a duplicate (two codes for the same program) → note it
4. If the code belongs to a different program than expected → flag it

Document all corrections in a yellow callout for the page.

## Step 4: Calculate Tier Classifications

For each program, calculate the gap:

```
Gap = Student's Predicted IB Score − Competitive IB Range Low End
```

| Gap | Tier |
|---|---|
| Negative (−1 to −6) | REACH (red) |
| 0 to +3 | MATCH (teal) |
| +4 or more | SAFETY (yellow) |

If the gap is significantly negative (−7 or worse), reconsider including the program unless it's a dream school.

## Step 5: Verify Links

For each program URL collected in Step 2:

1. Use `WebFetch` to fetch the URL
2. Confirm the page loads and contains program-relevant content (not a 404, not a redirect to a generic page)
3. If a URL is dead → search for the correct URL and verify the replacement
4. Record all verified URLs

This is critical — the user explicitly requires no dead links.

## Step 6: Research Application Logistics

For each destination, gather:

1. **Application procedure** — portal or direct, predicted vs final grades, interview requirements
2. **Deadlines** — early/advance, regular, final. Format as a table.
3. **Application fees** — per university
4. **Tuition** — non-local rate, per year
5. **Deposits** — confirmation deposit
6. **Visa** — type, cost, processing time, financial proof requirements
7. **IELTS / Language requirements** — minimum scores, accepted alternatives, student's current status
8. **Documents checklist** — transcripts, predicted grades, personal statement, reference, passport, photos, portfolio, etc.
9. **Timeline** — month-by-month from application open to enrollment

Refer to the destination-specific reference in SKILL.md for baseline data, but verify current information via web search for the specific application year.

## Step 7: Build the HTML Page

Create `research/admissions/students/{student-name}-college-plan-{year}.html`

### File Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>College Plan — {Name} ({Year} Entry)</title>
  <link rel="stylesheet" href="../../research.css">
  <style>
    /* Full CSS design system from SKILL.md */
  </style>
</head>
<body>
<div class="container">

  <!-- Top nav -->
  <div class="top-nav">
    <a href="../students-index.html" class="back-link">&larr; Student Plans</a>
  </div>

  <!-- 1. Student Profile -->
  <!-- 2. Critical Callouts (if any) -->
  <!-- 3. Bottom Line (hero) -->
  <!-- 4. University Application List (table with links) -->
  <!-- 5. Program Deep Dive (per destination, uni-cards) -->
  <!-- 6. Application Strategy -->
  <!-- 7. Psychological Assessment (2-col grid) -->
  <!-- 8. Student Consultation Notes (if available) -->
  <!-- 9. Action Plan -->
  <!-- 10. Application Logistics (per destination) -->
  <!-- 11. Sources (optional) -->
  <!-- 12. Summary -->

</div>
</body>
</html>
```

### Building Each Section

#### Student Profile
Use `info-grid` with `info-item` cards. Include all available fields. Color-code the predicted IB score:
- `value good` (teal) — strong score for target programs
- `value warn` (yellow) — borderline
- `value bad` (red) — below target range

Include IELTS score and status (met/not met). Include student background (extracurriculars, experience, awards).

#### Critical Callouts
Only include if there are issues. Place BEFORE the Bottom Line. Use:
- `callout-red` for academic misalignment, blocking factors
- `callout-yellow` for code corrections, caveats
- `callout-teal` for standout strengths to leverage

#### Bottom Line
3 paragraphs in a `hero` box. Be specific — cite actual scores, actual gaps, actual strategy.

#### University Application List
Build the table with ALL programs. Each program name is:
```html
<a href="{verified-url}" target="_blank">{Program Name}</a>
```
Include columns: Region, University, Program (linked), Code, IB Competitive, IELTS, Gap, Tier.
Color-code tier cells with `td.bad` (reach), `td.good` (match), `td.warn` (safety).

#### Program Deep Dive
One `<h2>` per destination. Brief intro paragraph. Then `uni-card` blocks.
Each card:
```html
<div class="uni-card {tier}">
  <h3>{University} — <a href="{url}" target="_blank">{Program Name}</a>
    <span class="code-note">{Code}</span>
    <span class="badge {tier}">{TIER}</span>
  </h3>
  <div class="reqs">
    <div><span class="label">IB Competitive</span><span class="val {color}">{Range}</span></div>
    <div><span class="label">IELTS</span><span class="val {color}">{Score}</span></div>
  </div>
  <p class="fit"><strong>Program:</strong> {description}</p>
  <p class="fit"><strong>Competitiveness:</strong> {gap analysis}</p>
  <p class="fit"><strong>Tuition:</strong> {cost}</p>
</div>
```

**CRITICAL:** When editing card headers, ensure the link wraps the program name text:
```html
<!-- CORRECT -->
<a href="..." target="_blank">Program Name</a>
<!-- WRONG (empty link + stray tag) -->
<a href="..." target="_blank"></a>Program Name</a>
```

#### Application Strategy
Present Plan A / B / C or Firm / Insurance structure. For UK, include UCAS 5-choice recommendation with drop logic. For multi-destination, show total application count and independence of each system.

#### Psychological Assessment
2-column grid. Left column (teal header): strengths for target field, academic alignment, portfolio fit, motivation. Right column (red header): areas to monitor, risks, misalignments, external pressures.

#### Consultation Notes
If meeting notes exist, summarize key points. Use `blockquote` with speaker attribution for direct quotes. Use option cards if multiple pathways were discussed.

#### Action Plan
Grouped by timeframe with specific tasks. Each task should be actionable, not vague.

#### Application Logistics
One `<h3>` per destination. For each, cover:
- Application procedure (direct, UCAS, portal; predicted vs final grades)
- Deadlines table
- Costs (application fee, tuition, deposit)
- IELTS / Language requirements (with student's current status)
- Visa
- Documents checklist
- Month-by-month timeline

Include a clear statement of the predicted vs final grades mechanism:
- **Predicted grades used:** UK (UCAS), HK (Non-JUPAS) — apply with predicted, conditional offers confirmed by final IB results in July
- **Final grades preferred:** Australia, New Zealand — rolling admission; can apply with predicted for conditional offers, but many offers are confirmed after final results
- **Final grades required:** Singapore (NUS/NTU/SMU) — admission decisions based on actual IB results; Switzerland/Germany — final diploma required

#### Summary
Plain text in a dark box (`#161b22` bg, NOT gold hero). **No email formatting** — no subject line, no "Dear [parent]", no sign-off, no counselor contact. Just a succinct quick-reference: tracks, key decisions, timeline, verification note.
```
College Plan — {Name} ({Year} Entry)

Target: {destinations}
Predicted IB: {score}

Universities:
  [TIER] {University} — {Program} (IB {range}, IELTS {score})
  ...

Key Dates:
  {date} — {event}
  ...

IELTS: {current score or "not yet taken"} — {requirement status}

Estimated Annual Cost: {range}

Next Steps:
  1. {action}
  2. {action}
  ...

Counselor: Dan Chung, Tianjin Experimental High School
```

## Step 8: Quality Check

Run the 11-point checklist from SKILL.md:

1. [ ] Competitive scores used (not minimums), gap shown for each program
2. [ ] Program codes verified against official sources; invalid codes flagged in yellow callout
3. [ ] Inline links in BOTH table and card headers — every program name is clickable
4. [ ] Links verified live via WebFetch — no dead links
5. [ ] HTML validated — grep for `target="_blank"></a>` and `</a></a>` (should return no matches)
6. [ ] Application procedure documented for each destination (predicted vs final grades)
7. [ ] IELTS / language requirements listed for each program with student's current status
8. [ ] Student background included in profile and psych assessment (where available)
9. [ ] Logistics complete — deadlines, costs, visa, documents, timeline per destination
10. [ ] Summary — plain text in dark box, no email formatting, no salutations. Succinct: tracks, decisions, timeline
11. [ ] Index updated — student card added to `students-index.html`

### HTML Validation Commands

After building or editing the file, run:
```
Grep for: target="_blank"></a>
Grep for: </a></a>
```
Both should return "No matches found." If matches exist, fix the broken `<a>` tags before delivering.

## Step 9: Update Student Index

Open `research/admissions/students-index.html`. Add a new card in the appropriate year section (2027 or 2028).

Card format:
```html
<a href="students/{student-name}-college-plan-{year}.html" class="student-card">
  <div class="flag-row">{SVG flags for destinations}</div>
  <div class="student-name">{NAME} {Year}</div>
  <div class="student-desc">{one-sentence description}</div>
</a>
```

Use SVG flags for each destination country (not emoji). One-sentence description should capture the student's target field and destination (e.g., "CS/Data Science at HK + UK universities").

## Step 10: Update Project Memory

Update `project_memory.md` with:
- New student count
- Student name, file, IB score, targets, key notes added to the student plans table

Update the day's `topics.md` with a summary of what was done.

## Step 11: Cross-Page CSS Consistency Check

When fixing any CSS bug on one student plan page, **check ALL student plan pages** for the same issue:

```bash
# Check for missing display:block on info-item labels
grep -L "display:block" */students/*.html
# Check for info-item label/value definitions
grep -n "info-item .label" */students/*.html
```

Known recurring bugs:
- **`.info-item .label` and `.value` missing `display:block`** — causes label and value to render inline ("Duration4 years"). Fix: add `display:block` to both selectors on every student plan page.

## Step 12: Cross-Page Factual Consistency

When correcting a factual error on one page (e.g., HKU English B HL Grade 6):

1. **Find all references** — grep across student plans AND country pages for the old incorrect value
2. **Fix all pages** — update every page that references the error
3. **Add cross-references** — if a student plan references a country page, add "The [country] page has been updated" with a back-link
4. **Verify consistency** — grep to confirm no page still has the old value
