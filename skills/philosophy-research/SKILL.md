---
name: "philosophy-research"
description: "Complete philosopher research with core ideas, key arguments, influence map, modern relevance, and verified quotes. Invoke when user wants a one-page summary of a philosopher (Socrates, Nietzsche, Confucius, etc.) they can use to discuss them knowledgeably."
---

# Philosophy Research Skill

Produces compact, one-page philosopher summaries modeled on the book-research skill. The output should be enough that Dan can read one page and confidently discuss the philosopher with friends at a dinner party.

## When to Invoke

**Trigger:** User asks to "research [philosopher name]", "summarize [philosopher]", "tell me about [philosopher]", "add [philosopher] to philosophy library"

**Output:** HTML page in `/philosophers/` folder + Markdown plan for review first.

## Workflow Overview

```
PHILOSOPHER NAME
    │
    ├─► Phase 1: Research (Web + Stanford Encyclopedia of Philosophy)
    │       │
    │       └─► SEP, IEP, Wikipedia, secondary sources
    │
    ├─► Phase 1.5: Fetch Portrait (autonomous)
    │       │
    │       └─► Wikimedia Commons / Wikipedia image (manual fallback)
    │
    ├─► Phase 2: Markdown Plan (present to user first)
    │       │
    │       └─► Tradition, key works, core ideas, influence chain
    │
    ├─► Phase 3: Content Creation (after user approval)
    │       │
    │       ├─► 11 sections (see Phase 3)
    │       ├─► Key quote callouts
    │       └─► Actionable insights
    │
    ├─► Phase 4: Fact Verification
    │       │
    │       └─► Cross-check against SEP, IEP, primary text editions
    │
    └─► Phase 5: Infographics
            │
            ├─► Lineage / influence map
            └─► Core ideas diagram
```

---

## Phase 1: Initial Research

### Step 1.1: Ask User for Philosopher
Confirm:
- Full name (e.g., "Friedrich Nietzsche" not just "Nietzsche")
- Era / tradition (auto-detect from research)
- Approximate depth: "compact" (default) or "deep dive"

### Step 1.2: Web Research — Source Priority

Use this priority order (academic-first):

1. **Stanford Encyclopedia of Philosophy (SEP)** — `plato.stanford.edu` — gold standard
2. **Internet Encyclopedia of Philosophy (IEP)** — `iep.utm.edu` — peer-reviewed
3. **Wikipedia** — `en.wikipedia.org/wiki/[Philosopher Name]` — for dates, works, basic biography
4. **Project Gutenberg** — primary text excerpts (where available)
5. **Secondary sources** — major university philosophy department pages
6. **YouTube / podcasts** — for context, NOT as primary source

Search patterns:
- `"[philosopher name]" site:plato.stanford.edu`
- `"[philosopher name]" site:iep.utm.edu`
- `"[philosopher name]" site:wikipedia.org`
- `"[philosopher name]" [concept name] explained`
- `"[philosopher name]" famous quotes primary source`

### Step 1.3: Collect Information

Gather:
- **Biography**: Birth/death dates, nationality, era, key life events
- **Tradition/School**: Analytic, Continental, Existentialist, Stoic, etc.
- **Major works**: 3-5 most influential texts with publication dates
- **Core ideas**: 4-6 first-order concepts (with the philosopher's own terminology)
- **Famous arguments**: 1-2 thought experiments or arguments
- **Key quotes**: 4-6 with verifiable primary source attribution
- **Influences**: Who they read / reacted against
- **Influenced**: Who they shaped (down to modern day)
- **Modern academic impact**: Where their ideas appear in current research
- **Modern life impact**: Pop culture, business, politics, self-help
- **Common misconceptions**: What casual readers get wrong
- **Where to start**: 1-2 accessible entry points for further reading

### Step 1.4: Verify Source Credibility

Note which sources are:
- **Primary**: SEP, IEP, philosopher's own texts
- **Secondary**: Wikipedia, university course pages, peer-reviewed papers
- **Tertiary**: Blog posts, social media, YouTube summaries (use only for context)

---

## Phase 1.5: Fetch Philosopher Portrait

### Step 1.5.1: Auto-fetch from Wikimedia Commons
```bash
# Try to fetch from Wikipedia first
python skills/philosophy-research/scripts/fetch_philosopher_portrait.py --name "Friedrich Nietzsche" --slug "nietzsche"
```

### How It Works
1. **Search:** Wikipedia API for the philosopher's main article
2. **Extract lead image** from the infobox (usually a public-domain portrait)
3. **Download** to `philosophers/images/[slug].jpg`
4. **Verify** via SiliconFlow Qwen3-VL vision model — confirm it's a portrait of the named philosopher
5. **Retry:** If verification fails, try alternative image sources (5 total attempts)
6. **Fallback:** If all 5 fail, notify user to manually place the image; HTML still references the expected path

### Output
- Success: `philosophers/images/[slug].jpg` with confidence score
- Failure: Warning message — user must add the image manually

### Note
For ancient philosophers (Socrates, Plato, etc.) — no real portraits exist. We use the most common bust/sculpture. This is normal and should be noted in the page caption.

---

## Phase 2: Create Markdown Plan (PRESENT TO USER FIRST)

### Step 2.1: Draft Research Plan
Create `/philosophers/[slug]/plan.md`:

```markdown
# [Philosopher Name] — Research Plan

## Philosopher Info
- **Full name:**
- **Born / Died:**
- **Nationality:**
- **Tradition / School:**
- **Era:**

## The Elevator Pitch
[2-3 sentences that make the philosopher instantly recognizable]

## Major Works
1. **[Work 1]** ([Year]) — [Brief description]
2. **[Work 2]** ([Year]) — [Brief description]
3. **[Work 3]** ([Year]) — [Brief description]

## Core Ideas (4-6)
1. **[Concept 1]** — [One-line definition in their terminology]
2. **[Concept 2]** — [One-line definition]
3. **[Concept 3]** — [One-line definition]
4. **[Concept 4]** — [One-line definition]
5. **[Concept 5]** — [One-line definition]

## Famous Arguments / Thought Experiments
1. **[Argument 1]** — [Plain language description]
2. **[Argument 2]** — [Plain language description]

## Key Quotes to Verify
- "[Quote 1]" — [Work, section]
- "[Quote 2]" — [Work, section]
- "[Quote 3]" — [Work, section]

## Influence Chain
- **Influenced by:** [X, Y, Z]
- **Influenced:** [A, B, C] (down to modern day)

## Modern Impact
- **Academic:** [Where their ideas show up in current research]
- **Pop culture / life:** [Politics, business, self-help, etc.]

## Common Misconceptions
1. [Misconception 1] — [Reality]
2. [Misconception 2] — [Reality]

## Where to Start Reading
1. [Entry point 1] — [Why accessible]
2. [Entry point 2] — [Why accessible]

## Proposed Infographics
1. **Lineage Map** — Visual showing influence chain
2. **Core Ideas Diagram** — Visual summary of 4-6 main concepts

## Sources to Verify
- [SEP entry URL]
- [IEP entry URL]
- [Primary text reference]

---

Want me to proceed with content creation?
```

### Step 2.2: Present to User
Show the plan and ask:
> "Here's my research plan for [Philosopher]. Key findings: [elevator pitch in one sentence], [N] core ideas, [N] major works. Want me to proceed?"

**Wait for user approval before Phase 3.**

---

## Phase 3: Content Creation

The page has **12 sections** (compact card style):

### 3.1 Header Card
Portrait, name, dates, tradition, era, one-line reputation.

### 3.2 The Elevator Pitch
2-3 sentences that make the philosopher instantly recognizable.

### 3.3 Quotes to Remember (REQUIRED — "chicken soup" style)
5-7 short, memorable, self-contained one-liners that you can drop into conversation. The "tweetable" version of the philosopher's wisdom — no context needed, no full sentences required, no parenthetical explanations. This is the section you quote at a dinner party when someone asks what Marcus Aurelius or Nietzsche is about.

**Format rules:**
- Each quote must stand alone in plain English — no embedded context, no quotes within quotes
- 1-2 sentences max (often just 5-15 words)
- Source the work but not the page/section number (e.g., "Meditations" not "Meditations 4.7")
- Pithy, vivid, memorable — not academic
- The kind of thing someone would put on a sticky note or print on a mug

### 3.4 Core Ideas
4-6 first-order concepts, each with:
- The philosopher's terminology
- Plain-language definition
- Why it matters

### 3.5 Famous Arguments / Thought Experiments
1-2 most influential arguments in plain language.

### 3.6 Key Quotes (full, with context)
4-6 quotes with attribution (work + section) and context. This is the longer, scholarly version — distinct from "Quotes to Remember" (3.3) which is the short version.

### 3.7 Influence Map
- **Influenced by:** Who they read (3-5 names)
- **Influenced:** Who they shaped (3-5 names, including modern)

### 3.8 Impact on Modern Academia
Where their ideas show up in current research. Be specific:
- "Foucault's Nietzsche → postmodernism → critical theory in humanities departments"
- "Rawls's Theory of Justice → political philosophy → public policy design"

### 3.9 Impact on Modern Life
Pop culture, business, self-help, politics. Concrete examples:
- "Marx → labor movements → socialist parties globally"
- "Sartre → existentialist café culture → 1960s counterculture"
- "Peter Singer's animal liberation → modern animal rights movement"

### 3.10 Common Misconceptions
What casual readers get wrong. This is the most dinner-party-useful section.

### 3.11 Where to Start Reading
1-2 accessible entry points (SEP first, then 1 book recommendation).

### 3.12 Sources & Verification
All sources with links, marked primary/secondary/tertiary.

---

## Phase 4: Fact Verification

### Step 4.1: Cross-Check Quotes
For each quote claimed to be from the philosopher:
1. Search for the quote with philosopher name + work
2. Verify exact wording (quotes must be precise)
3. Note source of verification

### Step 4.2: Verify Dates and Works
For each major work and date claimed:
1. Check against Wikipedia / SEP / primary source
2. Note if unverified

### Step 4.3: Flag Unverified Claims
If a claim cannot be verified:
```markdown
⚠️ **Unverified claim:** "[claim]"
- Source: [where you found it]
- Could not verify against primary source
- Use with caution
```

### Step 4.4: Document Verification Status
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
- **Lineage map** (required) — influence chain visualization
- **Core ideas diagram** (required) — visual summary of main concepts

### Step 5.2: Create Prompts
Generate prompts for Replicate:

**Lineage Map:**
```json
{
  "name": "[slug]-lineage-map",
  "prompt": "Clean dark educational infographic on #0d1117 background. Title: [PHILOSOPHER NAME] — INFLUENCE LINEAGE. Horizontal flow showing 5-7 nodes connected by arrows. Left side: 'Influenced by' (predecessors). Center: [Philosopher Name]. Right side: 'Influenced' (successors, including modern figures). Dark background, white and teal text, professional textbook style."
}
```

**Core Ideas Diagram:**
```json
{
  "name": "[slug]-core-ideas",
  "prompt": "Clean dark educational infographic on #0d1117 background. Title: [PHILOSOPHER NAME] — CORE IDEAS. Central hexagonal or radial diagram with [Philosopher Name] at center, branching to [N] core concept cards: 1. [Concept 1], 2. [Concept 2], 3. [Concept 3], 4. [Concept 4], 5. [Concept 5]. Each card has a small icon. White and teal text on dark background. Professional infographic style."
}
```

### Step 5.3: Generate Images
```bash
python scripts/replicate_batch.py --prompts "philosophers/[slug]/infographic-prompts.json" --output-dir "philosophers/[slug]/images"
```

### Step 5.4: Compress Images (MANDATORY)
```bash
python scripts/compress.py --dir "philosophers/[slug]/images"
```

---

## Phase 6: Create HTML Page

### Step 6.1: HTML Structure
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>[Philosopher Name] — Research Summary</title>
  <link rel="stylesheet" href="../../research/research.css">
  <link rel="stylesheet" href="../philosopher.css">
  <style>
    /* Page-specific overrides only */
  </style>
</head>
<body>
  <div class="container">
    <!-- Top nav with back link + EN/中文 toggle -->
    <!-- Header with portrait + name + meta -->
    <!-- The 11 sections (see Phase 3) -->
  </div>
</body>
</html>
```

### Step 6.2: Insert Infographics
```html
<img src="images/[slug]-lineage-map.jpg" alt="[Philosopher] Influence Lineage">
<img src="images/[slug]-core-ideas.jpg" alt="[Philosopher] Core Ideas">
```

---

## Output Structure

```
philosophers/
  index.html                          ← Library landing page (links all philosophers)
  philosopher.css                     ← Shared styles (mirrors books/book.css)
  images/
    [slug].jpg                        ← Auto-fetched portrait (by fetch_philosopher_portrait.py)
  [slug]/
    [slug].html                       ← Main research page (EN)
    [slug]-zh.html                    ← Chinese version
    plan.md                           ← User-reviewed plan
    infographic-prompts.json
    images/
      [slug]-lineage-map.jpg
      [slug]-core-ideas.jpg
```

---

## Phase 7: Bilingual Output

When user requests Chinese version (or by default, since we mirror the book pattern):

### Step 7.1: Create Chinese HTML
- Copy English HTML to `[slug]-zh.html`
- Translate all content while preserving structure
- Load Kaiti font: `src: url('../../fonts/simkai.ttf') format('truetype')`
- Set `<html lang="zh-CN">`
- Update language toggle links between EN/中文 versions
- Translate philosopher name to standard Chinese (e.g., Nietzsche → 尼采)

### Step 7.2: Chinese Translation Standards
- Use established Chinese philosopher name (e.g., 苏格拉底, 柏拉图, 尼采, 康德)
- Keep Greek/Latin/English original terms in parentheses after Chinese translation
  - Example: "Eternal Recurrence (永恒轮回)"
- Keep philosopher name in original Roman alphabet at first mention
- Maintain all infographics (images are language-agnostic)
- Use the chinese-page-audit skill to verify proper Kaiti loading

---

## Autonomous Mode

When user says "work autonomously", "don't wait for input", "complete everything", or similar:

1. **Skip plan approval** — create plan.md for reference but do NOT wait for user approval
2. **Fetch portrait** — run `scripts/fetch_philosopher_portrait.py` to auto-download; up to 5 retries; continues even on failure
3. **Auto-proceed through all phases** — research → portrait → plan → content → verification → infographics → HTML → bilingual
4. **Self-correct** — if a quote can't be verified, flag it and continue; don't halt
5. **Auto-generate infographics** — create prompts, run replicate_batch.py, run compress.py without asking
6. **Auto-build both languages** — build EN + 中文 together
7. **Auto-update library** — append new philosopher card to `/philosophers/index.html`
8. **Push on completion** — commit and push to git without asking (unless user explicitly said not to push)

### Portrait Fetcher Failure Handling
If `fetch_philosopher_portrait.py` fails all 5 attempts:
- The workflow **does not stop**
- HTML pages still reference the expected image path `../images/[slug].jpg`
- A clear warning is printed: "ACTION REQUIRED: Please manually download portrait..."
- Commit and push proceed normally

### .env Location
All API keys load from: `e:\AI CODING\= DAN PROJECTS\kimi-claw\.env`
- `REPLICATE_API_TOKEN` for infographic generation
- `SILICON_FLOW_API_KEY` for portrait verification (Qwen3-VL vision model)

---

## Hard Rules

1. **Always create markdown plan first** — present to user for approval before content creation (unless autonomous mode)
2. **Fetch portrait autonomously** — run `scripts/fetch_philosopher_portrait.py` before creating HTML pages; up to 5 retries, never blocks the workflow
3. **Verify quotes against sources** — never claim something is from the philosopher without verification
4. **Source priority is academic-first** — SEP > IEP > Wikipedia > blogs/YouTube
5. **Use Replicate for infographics** — compress to <100KB before inserting
6. **Bilingual by default** — create both EN and 中文 versions (mirrors book pattern)
7. **Common misconceptions required** — what casual readers get wrong is the dinner-party-useful content
8. **Influence map required** — show where the philosopher sits in the chain (predecessors and successors)
9. **HTML page naming:** Use `[slug].html` not `index.html` inside the philosopher folder
10. **Library landing page:** Update `/philosophers/index.html` to link each new philosopher
11. **Autonomous completion:** When user requests autonomous mode, complete all phases including portrait fetch, commit, and push without stopping for approval
12. **Mirror the book-research workflow** — same structure, same scripts, same conventions
13. **"Quotes to Remember" section is REQUIRED** — every philosopher page must include 5-7 short, memorable, self-contained one-liners (the "chicken soup for the soul" version) in a dedicated section, separate from the longer "Key Quotes" with context. These are the lines you can drop into conversation without explanation.

---

## Differences from Book Research

| Aspect | Book Research | Philosophy Research |
|--------|---------------|---------------------|
| Output depth | Multi-thousand words, chapter-by-chapter | Compact one-pager, 11 sections |
| Primary source | Book text (PDF or web) | SEP, IEP, primary texts |
| Cover/portrait | Book cover from Open Library | Portrait from Wikimedia Commons |
| Quotations | From the book | From the philosopher's works |
| Verification | Cross-check against book excerpts | Cross-check against SEP/IEP/primary text |
| Content scope | What the book argues | What the philosopher believes |
| Audience | "What did I just read?" | "Who is this person and why should I care?" |
| Reading time | 15-20 minutes | 5-7 minutes |

---

## Skills Used

- `replicate-image-generation` — Generate infographics (loads REPLICATE_API_TOKEN from .env)
- `skills/philosophy-research/scripts/fetch_philosopher_portrait.py` — Auto-download and verify philosopher portrait (loads SILICON_FLOW_API_KEY from .env)
- `i18n-localization` — Chinese localization guidance
- `chinese-page-audit` — Verify Chinese page fonts and fallbacks
- `research-debunker` — Fact-check controversial claims about the philosopher
- `book-research` — Reference for parallel workflow patterns
