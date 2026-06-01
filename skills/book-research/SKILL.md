---
name: "book-research"
description: "Complete book research with chapter summaries, key quotes, fact verification, and infographic generation. Invoke when user wants to research a book before reading."
---

# Book Research Skill

Produces comprehensive book research pages with actionable insights, verified quotes, and visualizations.

## When to Invoke

**Trigger:** User asks to "research [book name]", "summarize [book]", "book summary", "what is [book] about"

**Output:** HTML page in `/books/` folder + Markdown plan for review first.

## Workflow Overview

```
BOOK TITLE
    │
    ├─► Phase 1: Research (Web + PDF if provided)
    │       │
    │       └─► YouTube, podcasts, Substack, reviews, summaries
    │
    ├─► Phase 1.5: Fetch Book Cover (autonomous)
    │       │
    │       └─► scripts/fetch_book_cover.py → downloads + verifies thumbnail
    │
    ├─► Phase 2: Markdown Plan (present to user first)
    │       │
    │       └─► Chapter structure, key themes, proposed quotes
    │
    ├─► Phase 3: Content Creation (after user approval)
    │       │
    │       ├─► Chapter summaries with excerpts
    │       ├─► Key quote callouts
    │       └─► Actionable insights
    │
    ├─► Phase 4: Fact Verification
    │       │
    │       └─► Cross-check quotes against known excerpts
    │
    └─► Phase 5: Infographics
            │
            ├─► Chapter summary diagrams
            ├─► Concept maps
            └─► Framework illustrations
```

---

## Phase 1: Initial Research

### Step 1.1: Ask User for Book + Source
If user provides a PDF:
- Note: "I'll use the PDF-to-markdown skill to extract content"
If no PDF:
- Note: "I'll research from YouTube, podcasts, Substack, and web summaries"

### Step 1.2: Web Research
Search for:
- `"[book title]" summary site:substack.com`
- `"[book title]" podcast episode`
- `"[book title]" youtube summary OR book summary OR explained`
- `"[book title]" key concepts OR main ideas OR takeaways`
- `"[book title]" quotes OR "best quotes"`
- Author interviews and discussions

### Step 1.3: Collect Information
Gather:
- Book metadata (title, author, year, publisher)
- Main themes and thesis
- Chapter structure
- Key concepts and frameworks
- Famous quotes and excerpts
- Criticism and counter-points
- Reader reviews and ratings

### Step 1.4: Verify Source Credibility
Note which sources are:
- Primary (author interviews, official site)
- Secondary (summarizers, book clubs)
- Tertiary (brief mentions, unrelated)

---

## Phase 1.5: Fetch Book Cover Thumbnail

### Step 1.5.1: Run Cover Fetcher
```bash
python scripts/fetch_book_cover.py --title "Book Title" --author "Author Name" --slug "book-slug"
```

### How It Works
1. **Search (5 strategies):** Open Library exact → title-only → author-relaxed → Google Books → ISBN lookup
2. **Download:** Best candidate cover from Open Library Covers API or Google Books
3. **Verify:** SiliconFlow Qwen3-VL vision model reads title/author from the cover image and cross-references with expected values
4. **Retry:** If verification fails, tries next strategy. Up to 5 total attempts.
5. **Fallback:** On total failure, notifies user to manually download but **continues with summary page creation and git push anyway**.

### Options
```bash
# Preview only (no download)
python scripts/fetch_book_cover.py ... --dry-run

# Skip vision verification (faster, less reliable)
python scripts/fetch_book_cover.py ... --no-verify

# Custom output directory
python scripts/fetch_book_cover.py ... --output-dir "./custom/path"
```

### Output
- Success: `books/images/[slug].jpg` with confidence score
- Failure: Warning message — user must add the image manually

### Verification Rules
| Confidence | Title Match | Author Match | Result |
|-----------|------------|-------------|--------|
| high | >40% | — | Accept |
| medium | >60% | >50% | Accept |
| low | any | any | Retry next source |
| api_error | — | — | Accept (key missing/invalid) |

---

## Phase 2: Create Markdown Plan (PRESENT TO USER FIRST)

### Step 2.1: Draft Research Plan
Create `/books/[book-slug]/plan.md`:

```markdown
# [Book Title] — Research Plan

## Book Info
- **Author:**
- **Published:**
- **Pages:**
- **Rating (Goodreads):**
- **Genre:**

## Main Thesis
[One sentence summary of the book's core argument]

## Chapter Structure (Proposed)

### Part 1: [Theme]
- Chapter 1: [Topic]
- Chapter 2: [Topic]
- Key Quote: "[Quote]"
- Actionable Insight: [What readers can do]

### Part 2: [Theme]
...

## Key Frameworks & Concepts
1. [Framework 1] - [Brief description]
2. [Framework 2] - [Brief description]

## Proposed Infographics
1. [Chapter Summary Diagram] - Visual overview of chapter
2. [Concept Map] - How key ideas connect
3. [Framework Illustration] - [Name of framework]

## Sources to Verify
- [Source 1] - [What it claims]
- [Source 2] - [What it claims]

## Questions for User
1. Focus more on [specific aspect]?
2. Include case studies/examples?
3. Any specific frameworks to prioritize?

---

Want me to proceed with content creation?
```

### Step 2.2: Present to User
Show the plan and ask:
> "Here's my research plan for [Book]. Key findings: [thesis in one sentence], [N] chapters identified, [N] infographics proposed. Want me to proceed?"

**Wait for user approval before Phase 3.**

---

## Phase 3: Content Creation

### Step 3.1: Chapter Summaries
For each chapter:
```markdown
### Chapter [N]: [Title]

**Summary:** [2-3 sentences on what this chapter covers]

**Key Points:**
1. [Point 1]
2. [Point 2]
3. [Point 3]

**Excerpt:** "[Direct quote from the book, if available]"

**Actionable Insight:** [What readers can do with this knowledge]
```

### Step 3.2: Key Quote Callouts
Create a quotes section:
```markdown
## Key Quotes

> "[Quote 1]"
> — [Book], Chapter [N]
> *Context:* [Brief explanation of why this matters]

> "[Quote 2]"
> — [Book], Chapter [N]
> *Context:* [Brief explanation]
```

### Step 3.3: Actionable Insights
For each chapter, include:
- What the concept/framework is
- Why it matters
- How to apply it
- Real-world examples (if from book)

---

## Phase 4: Fact Verification

### Step 4.1: Cross-Check Quotes
For each quote claimed to be from the book:
1. Search for the quote with book title
2. Verify exact wording (quotes must be precise)
3. Note source of verification

### Step 4.2: Flag Unverified Claims
If a claim cannot be verified:
```markdown
⚠️ **Unverified claim:** "[claim]"
- Source: [where you found it]
- Could not verify against primary source
- Use with caution
```

### Step 4.3: Document Verification Status
```markdown
## Fact Verification Status

| Claim | Status | Source |
|-------|--------|--------|
| "[Quote 1]" | ✓ Verified | [Source] |
| "[Claim 2]" | ⚠️ Unverified | [Source] |
```

---

## Phase 5: Infographic Generation

### Step 5.1: Identify Infographic Needs
- Chapter summary diagram for each major section
- Concept map showing how ideas connect
- Framework illustration for key models

### Step 5.2: Create Prompts
Generate prompts for Replicate:

**Chapter Summary:**
```json
{
  "name": "[book-slug]-chapter-[n]-summary",
  "prompt": "Clean dark infographic showing Chapter [N] of [Book] by [Author]. Key topics: [list]. Visual summary diagram with icons and text labels. Professional textbook style. Minimal text, use icons and arrows."
}
```

**Concept Map:**
```json
{
  "name": "[book-slug]-concept-map",
  "prompt": "Concept map showing key ideas from [Book] by [Author]. Main theme in center: [thesis]. Branching to: [concept 1], [concept 2], [concept 3]. Clean dark visualization with connecting lines. Professional infographic style."
}
```

**Framework Illustration:**
```json
{
  "name": "[book-slug]-[framework-name]",
  "prompt": "Framework diagram showing [Framework Name] from [Book]. [Brief description of framework structure]. Clean dark infographic, professional style."
}
```

### Step 5.3: Generate Images
```bash
python scripts/replicate_batch.py --prompts "[book-slug]-prompts.json" --output-dir "./books/images/[book-slug]"
```

### Step 5.4: Compress Images (MANDATORY)
```bash
python scripts/compress.py --dir "./books/images/[book-slug]"
```

---

## Phase 6: Create HTML Page

### Step 6.1: HTML Structure
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>[Book Title] — Research Summary</title>
  <!-- Standard research page styles -->
  <link rel="stylesheet" href="../research/research.css">
  <link rel="stylesheet" href="book.css">
  <style>
    /* Page-specific overrides only */
  </style>
</head>
<body>
  <div class="container">
    <!-- Book header with cover, author, rating -->
    <!-- Executive summary -->
    <!-- Chapter-by-chapter summaries -->
    <!-- Key quotes section -->
    <!-- Frameworks & concepts -->
    <!-- Sources & verification -->
  </div>
</body>
</html>
```

### Step 6.2: Insert Infographics
```html
<img src="images/[book-slug]/chapter-[n]-summary.jpg" alt="Chapter [N] Summary">
```

---

## Output Structure

```
books/
  images/
    [book-slug].jpg            ← Auto-fetched cover thumbnail (by fetch_book_cover.py)
  index.html                    ← Library landing page (links all books)
  [book-slug]/
    [book-slug].html            ← Main research page (EN)
    [book-slug]-zh.html         ← Chinese version (if requested)
    plan.md                     ← User-reviewed plan
    sources.md                  ← Research sources
    images/
      concept-map.jpg
      framework-1.jpg
```

---

## Phase 7: Bilingual Output (Optional)

When user requests Chinese version:

### Step 7.1: Create Chinese HTML
- Copy English HTML to `[book-slug]-zh.html`
- Translate all content while preserving structure
- Load Kaiti font: `src: url('../fonts/simkai.ttf') format('truetype')`
- Set `<html lang="zh-CN">`
- Update language toggle links between EN/中文 versions

### Step 7.2: Chinese Content Standards
- Use established Chinese book title if available (e.g., 思考，快与慢)
- Keep author name in original English
- Translate chapter titles meaningfully, not literally
- Maintain all infographics (images are language-agnostic)

---

## Autonomous Mode

When user says "work autonomously", "don't wait for input", "complete everything", or similar:

1. **Skip plan approval** — create plan.md for reference but do NOT wait for user approval
2. **Fetch book cover** — run `scripts/fetch_book_cover.py` to auto-download and verify the cover thumbnail (up to 5 retries; continues even on failure)
3. **Auto-proceed through all phases** — research → cover fetch → plan → content → verification → infographics → HTML → bilingual (if requested)
4. **Self-correct** — if a quote can't be verified, flag it and continue; don't halt
5. **Auto-generate infographics** — create prompts, run replicate_batch.py, run compress.py without asking
6. **Auto-build both languages** — if user mentions Chinese or bilingual, build EN + 中文 together
7. **Auto-update library** — append new book card to `/books/index.html`
8. **Push on completion** — commit and push to git without asking (unless user explicitly said not to push)

### Cover Fetcher Failure Handling
If `fetch_book_cover.py` fails all 5 attempts:
- The workflow **does not stop**
- HTML pages still reference the expected image path `../../images/[slug].jpg`
- A clear warning is printed: "ACTION REQUIRED: Please manually download cover image..."
- Commit and push proceed normally
- The book card on the landing page will show a blank/missing cover until the user adds the image

### .env Location
All API keys load from: `e:\AI CODING\= DAN PROJECTS\kimi-claw\.env`
- `REPLICATE_API_TOKEN` for infographic generation
- `SILICON_FLOW_API_KEY` for cover verification (Qwen3-VL vision model)

---

## Hard Rules

1. **Always create markdown plan first** — present to user for approval before content creation (unless autonomous mode)
2. **Fetch cover thumbnail autonomously** — run `scripts/fetch_book_cover.py` before creating HTML pages; up to 5 retries, never blocks the workflow
3. **Verify quotes against sources** — never claim something is from the book without verification
4. **Use Replicate for infographics** — compress to <100KB before inserting
5. **Actionable insights required** — every chapter must include "what to do with this"
6. **PDF workflow:** If user provides PDF, use `pdf-to-markdown` skill first
7. **No PDF:** Fall back to web research from YouTube, podcasts, Substack, summaries
8. **HTML page naming:** Use `[book-slug].html` not `index.html` inside the book folder
9. **Bilingual when requested:** Create both EN and 中文 versions with language toggle
10. **Library landing page:** Update `/books/index.html` to link each new book summary
11. **Autonomous completion:** When user requests autonomous mode, complete all phases including cover fetch, commit, and push without stopping for approval

## Skills Used

- `pdf-to-markdown` — Extract content if PDF provided
- `replicate-image-generation` — Generate infographics (loads REPLICATE_API_TOKEN from .env)
- `fetch_book_cover.py` — Auto-download and verify book cover thumbnail (loads SILICON_FLOW_API_KEY from .env)
- `research-debunker` — Fact-check controversial claims in the book
- `chinese-page-audit` — Verify Chinese page fonts and fallbacks
- `i18n-localization` — Chinese localization guidance
