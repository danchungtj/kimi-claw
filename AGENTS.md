# Agents & Skills

This file tracks all custom skills available in the project and how to trigger them.

## Skills Directory

All skills live in `skills/{skill-name}/` and contain a `SKILL.md` file.

## Available Skills

### 1. admissions-evidence-page

**Location:** `skills/admissions-evidence-page/SKILL.md`
**Workflow:** `skills/admissions-evidence-page/workflow.md`

**What it does:** Creates evidence pages with local PDFs, archived web pages, and verbatim quotes proving specific university admission claims. Each evidence card shows the source quote, a "where to look" annotation (page/section), the original URL in monospace text (for printed copies), and a clickable link to the local file.

**When to invoke:**
- User says "create an evidence page" or "show evidence for" an admissions claim
- User needs to prepare for a meeting with a student or parents
- User wants to prove a specific admissions requirement with primary sources
- User asks to "pull out quotes" or "collect links" proving a claim
- User mentions needing to show documentation during a meeting

**Output structure:**
```
research/admissions/
  evidence-{student-name}-{year}.html    ← the evidence page
  {student-name}-assets/                  ← all local assets
    evidence-sources/                     ← archived web pages
    *.pdf                                 ← downloaded PDFs
```

**Existing evidence pages:**
- `research/admissions/evidence-mashenpei-2027.html` — Diploma required for ETH entrance exams and German university APS gatekeeper. Assets in `research/admissions/mashenpei-assets/`.

---

### 2. college-plan-builder

**Location:** `skills/college-plan-builder/SKILL.md`
**Workflow:** `skills/college-plan-builder/workflow.md`

**What it does:** Generates a comprehensive, single-file HTML college plan page for an IB Diploma student. Distills best practices from 12 existing college plans into a repeatable 12-section architecture: Student Profile → Critical Callouts → Bottom Line → University Application List (with inline links) → Program Deep Dive (color-coded reach/match/safety cards) → Application Strategy → Psychological Assessment → Consultation Notes → Action Plan → Application Logistics (deadlines, costs, IELTS, visa, documents, predicted vs final grades mechanism) → Sources → Email-Ready Summary.

**When to invoke:**
- User says "create a college plan for [student]"
- User says "build a college plan page"
- User says "make a university application plan"
- User says "update [student]'s college plan"
- User provides student info (IB score, subjects, target countries) and wants a plan

**Input requirements:** Student name, predicted IB score, HL/SL subjects, IELTS status, career interests, target destinations, student background (extracurriculars/experience), meeting notes (if any), program codes (if student identified any), entry year.

**Quality checklist:** Competitive scores (not minimums), program codes verified, inline links in table AND cards (verified live via WebFetch), HTML validated (no empty `<a></a>` tags), application procedure documented (predicted vs final grades per destination), IELTS requirements listed with student's current status, student background included, logistics complete, email-ready summary copy-paste ready.

**Output:**
```
research/admissions/students/{student-name}-college-plan-{year}.html
```
Also updates `students-index.html` with a new student card.

**Existing college plans** (reference implementations in `research/admissions/students/`):
- Wally (HK+UK, CS/AI/Data Science) — most evolved template with competitive scores, inline links, code validation, UCAS strategy
- Benny (HK, Business/Fintech) — critical issue callout, psych grid
- Selena (AU+HK, Pharmacy) — AU/PR pathway, pharmacy licensing
- Olivia (HK+MY+NZ, HR/Business) — 3-country logistics
- Vivian (HK, Education) — dream school deep dive, insider intelligence
- Oscar (UK+SG, Maths) — 19-section research guide, TMUA timeline
- Ivy (HK+AU, Business/Physiotherapy) — career licensing, PR pathway
- Alina (UK/Cambridge, NatSci) — ESAT guide, China-specific test dates
- Aerylin (JP, SGU) — Japan-specific application periods
- Ma Shenpei (CH+DE) — blocker analysis, pathway alternatives
- Wageningen (NL, Biosystems) — 3+2 pathway, RMB cost breakdown
- Zoe (Multi) — meeting format, option cards, quote blocks

---

### 3. listener-k5-mp3

**Location:** `skills/listener-k5-mp3/SKILL.md`

**What it does:** Downloads free audiobook MP3s and copies them to the Listeneer K5 children's audio player via MTP.

**When to invoke:**
- User wants to add audiobooks/stories to the K5 device
- User wants to download MP3s
- User wants to manage files on the connected device

---

## Utility Scripts

### PDF Reading Workflow

**When to use:** User asks to read, extract, or analyze a PDF file.

**Script:** `scripts/read_pdf.py` — lightweight text extractor using PyPDF2.

**Usage:**
```
python scripts/read_pdf.py <input.pdf>                    # print all pages to stdout
python scripts/read_pdf.py <input.pdf> -o output.txt      # write to file
python scripts/read_pdf.py <input.pdf> --pages 1-3        # specific pages only
```

**Dependencies:** `pip install PyPDF2`

**For complex/visual PDFs** (scanned pages, charts, handwritten content): Use `scripts/pdf_to_markdown.py` instead, which uses PyMuPDF + GLM-4.5V VLM for OCR and layout understanding. Requires `fitz` (PyMuPDF) and `requests`.

**When user says "read this PDF":**
1. Try `scripts/read_pdf.py` first (fast, works for digital PDFs)
2. If output is garbled or empty, fall back to `scripts/pdf_to_markdown.py`
3. If file is too large for Read tool (>64KB), use the Python script to extract text, then read the output file
