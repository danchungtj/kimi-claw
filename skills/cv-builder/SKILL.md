# CV Builder

Creates professional student CVs in HTML and Word (.docx) formats. Two-phase workflow: first a review page with numbered items for the user to select, then the formatted CV with a dark sidebar and accent color.

## When to invoke:
- User says "create a CV" or "make a CV for [student]"
- User says "build a resume" for a student
- User says "create a Word CV" or "export CV to docx"
- User says "fact-check" a student's activities before building a CV
- User provides student documents (activities list, awards, cover letter) and wants a CV

## What it does:
1. Extracts content from source documents (DOCX, TXT, PDF) in the student's assets folder
2. Pieces together a master timeline, syncing dates and events
3. Presents a numbered review page for the user to select items and fact-check claims
4. Builds an HTML CV page with: plain-text version (for Word paste), formatted A4 two-column layout (dark sidebar + main column), and print support
5. Exports a .docx file via `scripts/generate_docx.py` using python-docx (table-based layout, inline cell padding, no CSS grid dependency)

## Input requirements:
- Student name and entry year
- Source documents in `research/admissions/students/{student-name}-assets/`
- Accent color preference (e.g., subdued green, gold)
- Contact details (or placeholders if not yet available)

## Output structure:
```
research/admissions/CVs/
  {student-name}-cv-review-{year}.html     ← review page with numbered items
  {student-name}-cv-{year}.html            ← final HTML CV (plain-text + formatted)
  {student-name}-cv-{year}.docx            ← Word document
  {student-name}-cv-{year}.doc.html        ← Word-compatible HTML (fallback)
```

**ALL CVs go in `research/admissions/CVs/`, NOT in `students/`.**

## CV page architecture (HTML):
1. **Plain-text block** — monospace, copy-paste ready for Word. Includes: personal details, education, academic profile, activities (numbered), competition awards (numbered), skills, interests
2. **Formatted A4 section** — two-column grid: dark sidebar (contact, education, academic profile, key awards, skills) + white main column (name header, activities, competition awards with prize badges, skills & interests grid)
3. **Print styles** — only the CV page prints, on white background

## CV page architecture (DOCX):
- Table-based layout (1 row, 2 columns) — Word does NOT support CSS grid
- Sidebar cell: dark background (`#1a201d`), generous cell margins (560 twips left, 400 right)
- Main cell: white background, generous cell margins
- All fonts: Georgia serif body, Helvetica for dates/contact
- Accent color via RGBColor in python-docx
- Table borders set to none
- Page margins set to 0 (table fills full A4)

## Accent color:
User specifies. Previous CVs:
- Alina: gold (`#d4a84b`)
- Wang Zihuan: subdued green (`#4a8c6d`)

## Fact-checking:
When requested, deep-research each claim (conference existence, competition dates/locations, speaker verification, award plausibility). Rate each: VERIFIED, PLAUSIBLE, UNVERIFIED, or INFLATED. Add findings to the review page before CV creation.

## Tone guidelines (MANDATORY):
Student-provided materials (especially from parents) tend to be boastful and inflated. The CV builder must systematically tone down all language to be professional, humble, and factual. Apply these rules to every activity, award, and skill description:

1. Use past tense for activity descriptions ("Developed", "Wrote", " Used" — not "Builds", "Uses")
2. Do not inflate participation: "attendees" not "finalists" for large competitions; "extended abstract" not "paper"; "attended talks by" not "exchanged ideas with"
3. Spell out abbreviations on first mention (e.g., "brain-computer interfaces" not "BCI")
4. Remove superlatives: no "highest," "record-breaking," "unprecedented," "groundbreaking," or "first in school history" unless independently verified
5. Remove self-promotional adjectives: no "innovative," "outstanding," "exceptional," "remarkable," or "cutting-edge" — let facts speak
6. Downplay scope: "participated in" not "dominated"; "received" not "won"; "entered" not "conquered"
7. Remove implied exclusivity: no "selected from thousands" or "top 1%" — state the prize level and let readers judge
8. Keep descriptions factual and understated — verbs should describe what the student did, not how amazing it was
9. Never claim interactions with famous individuals (laureates, professors, etc.) beyond "attended their talk" or "heard their presentation" unless there is documented evidence of a meeting
10. If a claim cannot be verified during fact-checking, remove it entirely rather than leaving it in

## Dependency:
`pip install python-docx`

## Reference implementations:
- `research/admissions/CVs/wangzihuan-cv-2027.html` + `.docx` — subdued green, fact-checked, toned-down language
- `research/admissions/CVs/alina-cv-2027.html` — gold accent, reference template
- `scripts/generate_docx.py` — reusable Word generation script
