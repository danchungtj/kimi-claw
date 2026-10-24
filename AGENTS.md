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
- `research/admissions/students/evidence-mashenpei-2027.html` — Diploma required for ETH entrance exams and German university APS gatekeeper. Assets in `research/admissions/students/mashenpei-assets/`.
- `research/admissions/students/evidence-aerylin-2027.html` — Japan SGU / English-medium admissions. Assets in `research/admissions/students/aerylin-assets/`.
- `research/admissions/students/evidence-alina-yss-cambridge-2027.html` — HKU Young Scientist Scheme confirmed; "Cambridge BA via YSS" claim refuted for 2027 entry (Cambridge-track absent from current HKU materials, 2019–2024 only). Assets in `research/admissions/students/alina-assets/` (7 PDFs + extracted text + 3 archived pages).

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
- Vic (NL + HK + Canada, Biosystems/Bioengineering) — 3+2 pathway, RMB cost breakdown, HK &amp; Canada applications, foundation/pathway programs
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

### 4. admissions-essay-builder

**Location:** `skills/admissions-essay-builder/SKILL.md`
**Workflow:** `skills/admissions-essay-builder/workflow.md`

**What it does:** Edits and rewrites college/UCAS admission essays to sound like a smart teenager, not AI. Transforms textbook-reciting, AI-sounding essays into authentic human-voiced pieces that pass AI detection algorithms (UCAS Copycatch, GPTZero, Turnitin). Built from the Alina essay workshop session where an essay went from "terrible textbook paste" to 100% human through 5 iterations.

**12 Hard Rules (non-negotiable):**
1. No em dashes. EVER.
2. Teenager vocabulary, not textbook vocabulary.
3. Show understanding, not knowledge.
4. Novel research (2024-2026), not textbook recitation.
5. Personal anchor required (family/personal connection).
6. Honest emotion, not performed emotion.
7. Conversational rhythm (mix short/long sentences).
8. Short declarative endings (no grand conclusions).
9. No "this taught me" formula.
10. Imperfect structure is human (meandering is OK).
11. Colloquial expressions are good ("brute forcing," "pretty good to me").
12. Family and personal details ground the essay.

**When to invoke:**
- User says "edit essay" or "review essay"
- User says "UCAS personal statement"
- User says "college essay" or "admission essay"
- User says "humanize essay" or "make this sound human"
- User says "fix this essay" or "rewrite this essay"
- User provides essay text for editing
- User says "sound more like a teenager" or "less AI"
- User mentions character/word count for an essay

**Output:** HTML essay workshop page at `research/admissions/essays/{student-name}-ucas-essay-{year}.html` with diagnosis, research notes, all draft versions (original through final), and character count labels. The essays folder is in .gitignore and NOT linked from any index or college plan page. These are private working documents.

**Existing essay workshop pages:**
- `research/admissions/essays/alina-ucas-essay-2027.html` — UCAS 3-question format. Original essay diagnosed as textbook recitation with AI tone. 5 iterations (original, v1, v2, v3, final). Final version: 100% human, passed AI detection.

---

### 5. us-college-sports-planner

**Location:** `skills/us-college-sports-planner/SKILL.md`
**Workflow:** `skills/us-college-sports-planner/workflow.md`

**What it does:** Builds US-specific college plan sections: application systems (Common App, UC, CSU, ApplyTexas), ED/EA/RD strategy, SAT/IELTS policy verification with inline links, CSS Profile financial aid for international students, and NCAA sports scholarship research (D1/D2/D3 divisions, conference identification, head coach verification, UTR rating requirements, recruiting timeline, House v. NCAA settlement rules, NLI elimination). Includes a mandatory link/email audit workflow that WebFetch-verifies every URL and WebSearch-verifies every coach before publishing.

**When to invoke:**
- User says "research US colleges" or "add US schools to [student]'s plan"
- User says "can [student] get a sports scholarship?" or "research tennis teams"
- User says "find coaches' emails" or "contact coaches"
- User says "verify tennis links" or "audit sources"
- User asks about ED/EA/RD deadlines, Common App vs UC system, or SAT optional policies
- User asks about CSS Profile or financial aid for international students
- User asks about NCAA eligibility, divisions, or recruiting rules

**Key knowledge captured:**
- NCAA Eligibility Center URL is `web3.ncaa.org/ecwr3/` (NOT `ecwr2` — that is 404)
- NLI was eliminated in D1 in 2024 — commitments now use financial aid agreements
- House v. NCAA settlement (2025-26): roster limits replace scholarship caps, revenue sharing up to ~$20.5M/year
- NCAA.org restructured in 2024-2025 — old `/sports/YYYY/M/D/` URLs redirect to homepage
- School athletics domains can differ from main university domains (e.g., `washubears.com` not `bearsports.wustl.edu`)
- Some schools use abbreviated sport URL paths (`/sports/mten` not `/sports/mens-tennis`)
- UTR is the universal metric coaches use; China's CTJ system does NOT auto-flow to UTR
- IB English B does NOT waive IELTS at most US universities
- UC system is test-blind (SAT/ACT not considered at all)

**Output:** Content blocks that integrate into a college plan built with `college-plan-builder`. Does not produce a standalone HTML file.

**Reference implementation:** `research/admissions/students/max-college-plan-2027.html` — 11 US schools (ED/EA/RD), CSS Profile, tennis scholarship analysis for all 11 schools, 9 head coaches verified, UTR/CTJ China callout, all URLs audited and fixed.

---

### 6. text-humanizer

**Location:** `skills/text-humanizer/SKILL.md`
**Workflow:** `skills/text-humanizer/workflow.md`

**What it does:** Humanizes AI-generated text to pass GPTZero and similar detectors by increasing perplexity (word unpredictability) and burstiness (sentence length variation). Based on deep research into how AI detection algorithms actually work: perplexity scanning, burstiness measurement, discourse marker analysis, inter-sentence transition variance (Relational Over-Regularization, Park & Kim 2026), and the 7 AI tells.

**10 Humanization Techniques (for GPTZero — aggregate statistics):**
1. The 3-1-5 Burst Pattern (short-long-medium sentence variation)
2. Unexpected Specificity (details no AI would predict)
3. Sentence Fragments (break grammar rules on purpose)
4. First-Person Experiential Anchors ("What I didn't expect was...")
5. Break Parallel Structures (vary syntax, don't repeat patterns)
6. Conversational Asides and Tangents (wander off topic briefly)
7. Colloquial Vocabulary Injection (shift registers between formal and casual)
8. Uneven Paragraph Lengths (1 sentence, then 6, then 2, then 8)
9. Imperfect Transitions (delete "furthermore/moreover," jump instead)
10. Deliberate Roughness (leave slightly awkward constructions, add uncertainty)

**3 Sapling-Specific Techniques (for Sapling — token-level transformer classifier):**
11. Token Sequence Disruption (rewrite smooth 3+ word phrases that AI would predict: "there is beauty in" → "something gorgeous about")
12. Pronoun and Reference Disruption (remove pronounces, leave references ambiguous, break S-V-O template)
13. Dialectical Injection (anti-absolute statements: replace "I am X" with "Maybe I'm X, I think")

**Why both detector types matter:** GPTZero measures aggregate statistics (perplexity + burstiness at document level). Sapling uses a Transformer model that scores each individual token's AI probability. Text can pass GPTZero but fail Sapling because token-level patterns within sentences look AI-like even when sentence-level statistics look human. The September 2026 Sapling update specifically targets humanized AI text.

**When to invoke — STRICT TRIGGER:**
- User explicitly says "humanize this text" or "humanize the text"
- User says "make this pass GPTZero" or "make this pass Sapling"
- User says "this scored X% on GPTZero, fix it" or "this scored X% on Sapling, fix it"
- User says "lower the AI detection score"
- User explicitly asks to reduce AI detection on existing text

**Do NOT invoke for:**
- General essay writing or editing (use admissions-essay-builder)
- UCAS/Common App essay workshops (use admissions-essay-builder)
- General proofreading or style improvement
- When the user has not mentioned AI detection, GPTZero, Sapling, or humanizing

**Workflow:** Two modes. **Mode 1 (Diagnostic, default):** Identify the 0% human baseline paragraph, analyze it against the 30-pattern library, compare each failing paragraph, output a diagnostic report for the HUMAN to edit. **Mode 2 (AI Rewrite, when explicitly requested):** AI rewrites text using the 30-pattern library as a generation guide. Warning: AI-applied patterns can still be detected. Always verify on both detectors after rewriting. Field-tested: V2 67%, V3 84%, V4 100% on GPTZero (each AI rewrite made scores worse). If Mode 2 scores are worse than the original, discard and use Mode 1.

**The 30-Pattern Library** (8 categories, all with real human text examples from a 0% essay):
- A: Grammar & Syntax (5 patterns) — wrong relative pronouns, missing subjects, double conjunctions, preposition endings, missing Oxford commas
- B: Vocabulary & Word Choice (4 patterns) — ESL near-misses, colloquial intensifiers, formal verbs in casual contexts, vague determiners
- C: Structure & Rhythm (5 patterns) — asymmetric pairs, conceptual parallelism, repetition with variation, moderate paragraph variation, "And" openings
- D: Emotional Expression (4 patterns) — simple declarations, exclamation marks, deflation, narrator as secondary
- E: Content & Detail (3 patterns) — purposeless details, unexplained technical terms, "a type of" qualifiers
- F: Paradox & Contradiction (2 patterns) — unexplained paradoxes, sincere cliches
- G: Punctuation & Typography (4 patterns) — ellipsis endings, colons for emphasis, demonstrative "that," double spaces
- H: Register & Flow (3 patterns) — sudden register elevation, consistent "our," present perfect endings

---

### 7. admissions-essay-sop

**Location:** `skills/admissions-essay-sop/SKILL.md`
**Workflow:** `skills/admissions-essay-sop/workflow.md`

**What it does:** Generates career-focused Statement of Purpose essays (UK, HK, any non-US destination) using the house 6-module Essay Camp template: INSPIRATION (150w hook/origin story) → I WANT TO STUDY (60w near-verbatim thesis with specific blanks) → PERSPECTIVE OF FUTURE (250w creative field prediction + the student's role in it) → DEMONSTRATE PASSION (300w proof, tiered: invention > self-taught > research > reading > club) → ROUNDING PARAGRAPH (60w other interests, contrast pairs) → GOALS AND BEGGING (150w goal + humility + polite ask + callback to the opening). Total budget ~970 words, proportionally rescaleable. Includes UCAS 2027 3-question mapping (Q1 ← Inspiration+Claim+Future, Q2 ← Passion academic half, Q3 ← Passion super-curricular half + Rounding + Goals) and 4,000-character budget allocation. Full template with 5 complete student examples lives at `research/admissions/essays/sop-template.md` (private, gitignored).

**When to invoke:**
- User gives a topic, outline, or student profile for an SOP / UK-style personal statement
- User says "generate essay" for a non-US destination (UK, HK, scholarships)
- User asks for ideas per module for a career-focused essay (Inspiration / Future vision / Passion proof etc.)
- User asks to map an existing outline onto the SOP modules

**Relationship to other skills:** This skill GENERATES from a topic/outline. `admissions-essay-builder` EDITS existing text. `admissions-essay-commonapp` handles the US personality essay. All generated SOP text must also pass the 12 Hard Rules (no em dashes, teenager voice, honest emotion, no AI vocabulary).

---

### 8. admissions-essay-commonapp

**Location:** `skills/admissions-essay-commonapp/SKILL.md`
**Workflow:** `skills/admissions-essay-commonapp/workflow.md`

**What it does:** Generates US Common App personal statements (personality, growth, discovery of self — NOT career) using the house Story Loop formula (the "Tianjin Experimental Essay Formula"): OPENING as Story 1A (partial scene ending in a mystery/question whose theme relates to the middle stories) → STORY 2 and STORY 3 (negative stories with lessons WITHHELD — the withholding is the engine) → THE TURN as Story 1B (the most important paragraph: the same situation succeeds because the student did something they did NOT do before; must be a scene, not a summary) → THE GREATER WISDOM (the lesson finally stated, in the student's own plain words, no "this taught me" formula) → CONCLUSION close the loop (answer the opening question). Includes the current 7 Common App prompts (2026-27, 250-650 words) with selection-rate data, the mode tiers extracted from the 5 house examples (BENCHMARKS: GOOD — the default, RULE BREAKER unique-voice — the ceiling; ADVANCED VARIANT: MEMORABLE WITH STYLE motif/chapter-titles; COUNTER-EXAMPLES: FORGETTABLE and AVERAGE — never generate at these tiers, use only for diagnosis), a 650-word module budget, and prompt-matching AFTER story construction. Full formula with the 5 complete example essays lives at `research/admissions/essays/commonapp-template.md` (private, gitignored).

**When to invoke:**
- User gives a topic, outline, or stories for a US Common App / personal statement essay
- User asks for ideas per module (frame story, negative stories, the Turn, wisdom, loop answer)
- User mentions Common App prompts, personal statement for US colleges, identity/growth/failure essay
- User wants help choosing a prompt or mode for a US essay

**Relationship to other skills:** This skill GENERATES from a topic/outline/stories. `admissions-essay-builder` EDITS existing text. `admissions-essay-sop` handles career-focused non-US essays. UC PIQs (350 words, 4 of 8) and supplementals are different instruments — do not force the Story Loop onto them.

---

### 9. cv-builder

**Location:** `skills/cv-builder/SKILL.md`
**Workflow:** `skills/cv-builder/workflow.md`

**What it does:** Creates professional student CVs in HTML and Word (.docx) formats. Two-phase workflow: first a review page with numbered items for the user to select and fact-check, then the formatted CV with a dark sidebar and accent color. Exports to .docx via `scripts/generate_docx.py` (python-docx, table-based layout).

**When to invoke:**
- User says "create a CV" or "make a CV for [student]"
- User says "build a resume" for a student
- User says "create a Word CV" or "export CV to docx"
- User says "fact-check" a student's activities before building a CV
- User provides student documents (activities list, awards, cover letter) and wants a CV

**Output structure:**
```
research/admissions/CVs/
  {student-name}-cv-review-{year}.html     ← review page with numbered items
  {student-name}-cv-{year}.html            ← final HTML CV (plain-text + formatted)
  {student-name}-cv-{year}.docx            ← Word document
```

**ALL CVs go in `research/admissions/CVs/`, NOT in `students/`.**

**Dependency:** `pip install python-docx`

**Existing CVs:**
- `research/admissions/CVs/wangzihuan-cv-2027.html` + `.docx` — subdued green, fact-checked, toned-down language
- `research/admissions/CVs/alina-cv-2027.html` + `.docx` — gold accent, reference template

**Script:** `scripts/generate_docx.py` — reusable Word generation script (table-based layout, inline cell padding, no CSS grid dependency).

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
