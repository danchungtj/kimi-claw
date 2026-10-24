# CV Builder Workflow

## Phase 1: Extract & Review

1. Read all source documents from the student's assets folder:
   - DOCX files → extract via `python -c` with zipfile + xml.etree
   - TXT files → read directly
   - PDF files → try `scripts/read_pdf.py` first, fall back to `scripts/pdf_to_markdown.py` for scanned PDFs
2. Piece together a master timeline. Sync dates across documents. Note discrepancies.
3. Create a review page at `research/admissions/CVs/{student-name}-cv-review-{year}.html`:
   - Number every activity, award, and certificate
   - Group by category (Extracurricular Activities, Competition Awards, Certificates)
   - Combine same events at different competition stages (provincial → national) into single entries
   - Include an appendix section for removed items with reasons
4. Present to user for selection ("tell me which numbers to include")

## Phase 2: Fact-Check (if requested)

1. WebSearch each major claim: conference name + dates + location, competition name + edition + city
2. WebFetch conference websites to verify speakers, tracks, submission requirements
3. Search Chinese-language sources for competition results ( provincial education bureaus, news portals)
4. Rate each item: VERIFIED / PLAUSIBLE / UNVERIFIED / INFLATED
5. Add fact-check report section to the review page
6. Tone down all inflated language based on findings

## Phase 3: Revision

1. User tells you which numbers to include and which to remove
2. Move removed items to appendix with reasons
3. Renumber remaining items
4. Apply language fixes (past tense, no inflation, spell out abbreviations)

## Phase 4: Build HTML CV

Create `research/admissions/CVs/{student-name}-cv-{year}.html` with:

1. **Plain-text block** (in `<pre class="cv-text">`):
   - Copy-paste ready for Word
   - Monospace font, aligned columns
   - All items in plain text with dates

2. **Formatted A4 HTML CV**:
   - CSS grid: `grid-template-columns: 68mm 1fr`
   - Sidebar: dark background, accent-colored section headers, bright text (not grey — grey doesn't print well)
   - Main column: name header, tagline, activities, competition awards with prize badges, skills grid
   - Prize badges: accent-colored, inline-block, small font
   - Print styles: hide all non-CV elements, white background

3. **Toolbar**: Copy CV button (clipboard API), Print button

## Phase 5: Export to Word

Run `scripts/generate_docx.py` (adapted for the student):

1. Install: `pip install python-docx`
2. Script creates a .docx with:
   - A4 page, 0 margins
   - 1x2 table (sidebar + main), no borders
   - Cell margins (padding) via XML: sidebar gets 560 twips left, 400 right
   - Sidebar cell shaded dark via XML
   - All text via `run.font` properties (Georgia, accent colors)
   - Paragraph borders for section headers
3. Output: `research/admissions/CVs/{student-name}-cv-{year}.docx`

## Key Rules

- ALL CVs go in `research/admissions/CVs/` — never in `students/`
- Sidebar text must be bright (not grey) for print readability
- Use past tense in descriptions
- Don't inflate: "attendees" not "finalists", "extended abstract" not "paper"
- Contact details: use "xxxxxxxxx" placeholder if not provided
- Accent color: ask the user
