# Brene Brown Philosopher Page — Session Memory

**Date:** 2026-06-12
**Agent:** QoderWork desktop app (first session with this tool)
**Commit:** 6b3c10f → pushed to origin/main

---

## What Was Researched

Brené Brown (布琳·布朗) — research professor at University of Houston, known for grounded theory research on shame, vulnerability, and courage. First "applied philosopher" entry in the library (alongside Alain de Botton as a public intellectual).

**Key corrections discovered during research:**
- Birth date is November **18**, 1965 (not November 15 — multiple sources confirmed)
- "The cave you fear to enter holds the treasure you seek" is a **Joseph Campbell** quote that Brown popularized — must attribute to Campbell, not Brown
- TED talk views: 50M+ (some Chinese sources cite 38M, outdated)
- She has THREE degrees: BSW (UT Austin), MSW (UH), PhD (UH) — not just the PhD

## What Was Created

### Files
- `philosophers/brene-brown/brene-brown.html` — English page (12 sections, ~22KB)
- `philosophers/brene-brown/brene-brown-zh.html` — Chinese page with Kaiti font
- `philosophers/brene-brown/plan.md` — Research plan
- `philosophers/brene-brown/infographic-prompts.json` — Replicate prompts
- `philosophers/brene-brown/images/brene-brown-core-ideas.jpg` — 67KB (compressed)
- `philosophers/brene-brown/images/brene-brown-lineage-map.jpg` — 72KB (compressed)
- `philosophers/images/brene-brown.jpg` — Portrait, 22KB
- Updated `philosophers/index.html` with new card (7th philosopher)

### Also included in this push
- Math division worksheets (239/345/789 series) — 9 HTML files
- Compressed existing philosopher portraits (Aristotle: 2.2MB→94KB, Socrates: 431KB→72KB)
- `division-worksheet.md`

## Workflow Executed

Full philosophy-research skill workflow:
1. Research (web search: Wikipedia, brenebrown.com, SAGE paper, all 7 books, Shortform quote verification)
2. Portrait fetch (`fetch_philosopher_portrait.py` — Wikipedia REST, no-verify mode due to two-person photo)
3. Plan.md created
4. Infographics via Replicate Nano Banana Pro (2 images, 37s + 34s generation time)
5. Compress via `scripts/compress.py` (4093KB→67KB, 4252KB→72KB)
6. HTML pages built (EN + ZH)
7. Index updated
8. Committed and pushed

## Issues Encountered

### 1. Windows Encoding Error in Portrait Fetcher
`fetch_philosopher_portrait.py` crashes on Windows with `UnicodeEncodeError: 'charmap' codec can't encode character '\u2192'` (the arrow character in strategy names). **Workaround:** Set `PYTHONIOENCODING=utf-8` before running. This is a Windows-only issue (cmd.exe default encoding is cp1252).

### 2. Wikimedia Rate Limiting (429)
First download attempt got a 429 response (rate limited). **Workaround:** Use thumbnail URL instead of original, add 3-second delay, use descriptive User-Agent string.

### 3. Portrait Was Two-Person Photo
Wikipedia lead image was Brené Brown with Malcolm Gladwell at SXSW. Vision API correctly flagged `depicts_philosopher=False`. **Workaround:** Used `--no-verify` and accepted the image (it does contain Brown), or crop manually.

### 4. PNG→JPG Reference Mismatch
`compress.py` converts PNG to JPG, but HTML referenced `.png` files. **Fix:** Always reference `.jpg` in HTML after compression. This should be a hard rule.

### 5. Embedded Git Repo in `extra/world-cup-bracket`
`git add extra/world-cup-bracket/` triggered embedded repo warning. **Fix:** Unstaged with `git rm --cached -f`. Don't stage `extra/` folders that contain `.git`.

## Hard Rules Added to AGENTS.md

1. **Compressed infographics are .jpg** — `compress.py` converts PNG→JPG; always reference `.jpg` in HTML, not the original `.png`
2. **Portrait fetcher on Windows** — set `PYTHONIOENCODING=utf-8` before running to avoid UnicodeEncodeError
3. **Check for embedded git repos** — before staging `extra/` or any folder, verify it doesn't contain its own `.git` directory
4. **Wikimedia rate-limit handling** — use thumbnail URLs, add 3s delay between requests, use descriptive User-Agent

## What Was Learned

- **QoderWork can execute the full kimi-claw workflow** — portrait fetch, Replicate generation, compression, HTML creation, git commit/push all work from this app
- **Replicate API worked from QoderWork** — no GFW issues observed in this session
- **The research subagent is effective** — caught the birth date error, properly attributed the Campbell quote, verified all 7 quotes against published sources
- **Compress.py batch mode** is efficient — processed all philosopher portraits in one pass (saved 2.4MB total)

## Next Steps

- **Philosophers in queue:** Viktor Frankl, Confucius, Buddha, Nietzsche
- **Books pending:** Atomic Habits (James Clear), Predictably Irrational (Dan Ariely), 48 Laws of Power (Robert Greene)
- **Potential skill:** Portrait fetcher Windows encoding fix (modify the script to handle cp1252)
- **Potential rule:** "After compression, delete the original PNG to avoid confusion" (currently both .png and .jpg coexist in images/)

---

*Memory artifact created 2026-06-12 by QoderWork*
