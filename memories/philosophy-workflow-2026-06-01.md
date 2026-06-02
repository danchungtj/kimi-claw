# Memory Artifact — 2026-06-01 (philosophy workflow + Marcus Aurelius)

## What was created this session

### New project: `/philosophers/` (philosopher summaries library)
- **Workflow:** mirrors `book-research` skill — 7 phases (Research → Portrait → Plan → Content → Verify → Infographics → Bilingual)
- **Page format:** compact one-pager with 11 sections (vs. books' multi-chapter deep dive)
- **Source priority:** SEP > IEP > Wikipedia > blogs (academic-first for philosophy)

### New skill: `skills/philosophy-research/SKILL.md`
- 7-phase workflow, 11 page sections defined
- Autonomous mode rules (skip plan approval, auto-fetch portrait, auto-build both languages, auto-push)
- Hard rules: source priority academic-first, common misconceptions required, influence map required
- Reuses existing scripts: `replicate_batch.py`, `compress.py`
- New script: `skills/philosophy-research/scripts/fetch_philosopher_portrait.py` (now tracked in skill folder per .gitignore policy)

### First philosopher: Marcus Aurelius
- **Folder:** `philosophers/marcus-aurelius/`
- **Pages:** [EN](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/philosophers/marcus-aurelius/marcus-aurelius.html) + [中文](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/philosophers/marcus-aurelius/marcus-aurelius-zh.html)
- **Portrait:** Auto-fetched on attempt 1/5 via Wikipedia REST API, Qwen3-VL verified as Marcus Aurelius bust (high confidence)
- **2 infographics:** [Stoic lineage map](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/philosophers/marcus-aurelius/images/marcus-aurelius-lineage-map.jpg) + [5 core ideas diagram](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/philosophers/marcus-aurelius/images/marcus-aurelius-core-ideas.jpg) (both compressed <100KB)
- **Content:** 5 core ideas (Dichotomy of Control, Logos, Memento Mori, Amor Fati, Obstacle Is the Way), 2 famous arguments (View from Above, Mind as Citadel), 7 verified quotes from Hays translation, 5 common misconceptions, influence chain Zeno → modern revival
- **Key insight:** Marcus Aurelius bust (Roman marble) is the canonical "portrait" — verification prompt accepts busts/sculptures for ancient figures (this is the right historical record, not a problem to flag)

### Shared assets
- `philosophers/index.html` — landing page with first card
- `philosophers/philosopher.css` — 422 lines: lineage map, idea cards, misconception boxes, reading lists, impact grids
- `philosophers/philosopher-list-todo.md` — 40+ candidates pre-organized by era (Greek/Roman → Medieval → Modern → 20th C → Eastern)

## Patterns & Learnings

### Script organization: tracked vs local
- **Root `/scripts/`** is gitignored by design — local-only working scripts
- **`skills/*/scripts/`** is tracked — shareable, version-controlled skill scripts
- **Pattern:** When creating a new shared tool, place it in the relevant skill folder, not the root

### Wikipedia REST API for portraits
- Endpoint: `https://en.wikipedia.org/api/rest_v1/page/summary/{Title}` returns lead image in `originalimage.source` or `thumbnail.source`
- Free, no key, very fast (~200ms)
- Falls back gracefully: REST → API pageimages → opensearch → alternative names → Commons search
- For ancient philosophers, lead image is usually a bust or sculpture (correct, not a bug)

### Replicate flakiness persistence
- `replicate_batch.py` hit SSL error on second image (Replicate API known issue)
- Pattern: just retry the failed image individually via `replicate_generate.py` — works on first retry
- Memory from previous session confirms: 1-3 SSL failures are normal before success

### `replicate_generate.py` quirk
- When using `--filename` arg, output may be saved without extension if filename is provided without one
- Workaround: rename to `.png` after download, then run `compress.py`

## What was pushed (commits)
- `3c88fd6` — Add Marcus Aurelius philosopher summary + philosophy-research workflow
- `6a17115` — Move fetch_philosopher_portrait.py to skill scripts folder (tracked)

## Library Status
- **Books:** 7 (Thinking Fast and Slow, Influence, Nudge, Paradox of Choice, So Good, MindHub, Stumbling on Happiness)
- **Philosophers:** 1 (Marcus Aurelius)

## Next in queue
- **Philosopher:** Jean-Paul Sartre (1905–1980) — French existentialist
- **Then:** Nietzsche, Plato, Kant, Socrates, Confucius, Marx, Foucault
- **Books still pending:** Atomic Habits (James Clear), 48 Laws of Power, Meditations (Marcus Aurelius), Predictably Irrational (Dan Ariely)

## Open questions / preferences
- Portrait policy for ancient philosophers: busts/sculptures are correct and expected
- "Dinner-party" depth (5-7 min read) is the right calibration for one-page philosopher summaries
- "Common misconceptions" section is the most-used part of the page — should always be included
