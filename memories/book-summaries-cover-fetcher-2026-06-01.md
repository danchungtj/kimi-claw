# Memory Artifact — 2026-06-01

## Book Summaries Created

### 1. "So Good They Can't Ignore You" by Cal Newport
- **Folder:** `books/book-plan/so-good-they-cant-ignore-you/`
- **Pages:** [EN](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/books/book-plan/so-good-they-cant-ignore-you/so-good-they-cant-ignore-you.html) + [中文](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/books/book-plan/so-good-they-cant-ignore-you/so-good-they-cant-ignore-you-zh.html)
- **Infographics:** Career Capital Framework + 4 Rules Flowchart (compressed <100KB)
- **Cover:** User manually placed `books/images/so-good.jpg`
- **Key content:** The 4 Rules (Don't Follow Passion → Be So Good → Turn Down a Promotion → Think Small, Act Big), Passion vs Craftsman Mindset comparison, Career Capital theory, deliberate practice, control traps, little bets

### 2. "MindHub: Personality Profiler" by Snapshot Systems / Y-Photography
- **Folder:** `books/book-plan/mindhub/`
- **Pages:** [EN](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/books/book-plan/mindhub/mindhub.html) + [中文](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/kimi-claw/books/book-plan/mindhub/mindhub-zh.html)
- **Infographics:** MindHub Circle + Drives × Aims Matrix (compressed <100KB)
- **Cover:** User manually placed `books/images/mindhub.jpg`
- **Key content:** 12 drives (Ego, Attachment, Ambition, Resentment, Principles, Security, Revenge, Regret, Greed, Compassion, Boredom, Lust), 9 aims across 3 categories (Relationships, Success, Beliefs), triangle profiling method, Quality/Time/Resources Twist framework
- **Notable:** Rich source material from PowerShow presentation with full table of contents — this book is a 47-page practical profiling system, not a traditional chapter book. Snapshot Systems also has companion systems (Date Runner) and MBTI correlation analyses on Rumble/YouTube.

### Book Library Status
Total books: 6
| # | Book | Folder |
|---|------|--------|
| 1 | Thinking, Fast and Slow (Kahneman) | `books/thinking-fast-and-slow/` |
| 2 | Influence (Cialdini) | `books/book-plan/influence/` |
| 3 | Nudge (Thaler & Sunstein) | `books/book-plan/nudge/` |
| 4 | The Paradox of Choice (Schwartz) | `books/book-plan/paradox-of-choice/` |
| 5 | So Good They Can't Ignore You (Newport) | `books/book-plan/so-good-they-cant-ignore-you/` |
| 6 | MindHub (Snapshot Systems) | `books/book-plan/mindhub/` |

Next in queue: **Stumbling on Happiness** by Daniel Gilbert (line 9 of book-list-todo.md)

## New Infrastructure Built

### `scripts/fetch_book_cover.py` — Autonomous Book Cover Downloader
The biggest infrastructure win today. Previously Dan had to manually find and save cover thumbnails for each book. Now fully automated.

**How it works:**
1. **5-strategy search ladder:** Open Library exact → title-only → author-relaxed → Google Books → ISBN lookup
2. **Download:** Best candidate from Open Library Covers API or Google Books
3. **Verify:** SiliconFlow Qwen3-VL vision model reads title/author from cover image, cross-references with expected values using fuzzy matching
4. **Retry:** On verification failure, tries next strategy. Up to 5 total attempts.
5. **Fallback:** On total failure, prints clear warning but **never blocks the workflow** — pages are still created, committed, and pushed

**Verification rules:**
- Confidence "high" + title match >40% → Accept
- Confidence "medium" + (title match >60% or author match >50%) → Accept
- Confidence "low" → Retry next source
- API unavailable (no key, bad key) → Accept anyway

**Usage:** `python scripts/fetch_book_cover.py --title "Title" --author "Author" --slug "book-slug"`

### SiliconFlow Vision API Integration
- Model: `Qwen/Qwen3-VL-8B-Instruct` (verified working)
- API key in `.env`: `SILICON_FLOW_API_KEY` (updated today — previous key was invalid)
- Test result on "Influence" cover: Vision model read "The Psychology of Influence" by "Robert B. Cialdini, Ph.D." → 55% title match, 88% author match, confidence=high ✅

## Skill Updates

### `skills/book-research/SKILL.md`
- Added **Phase 1.5: Fetch Book Cover** with full documentation
- Updated **Workflow Overview** diagram to include cover fetch step
- Updated **Autonomous Mode** section (8 rules now, includes cover fetch + push on completion)
- Added **Cover Fetcher Failure Handling** section (continues work, warns user)
- Updated **Output Structure** to show `books/images/[slug].jpg`
- Updated **Hard Rules** (11 rules, added cover fetch as rule #2)
- Updated **Skills Used** to include `fetch_book_cover.py`

### `AGENTS.md`
- Added `fetch_book_cover.py` to scripts table
- Added book cover workflow rule: `fetch_book_cover.py → 5 retry strategies → vision verify → save or warn`

## Patterns & Learnings

### Replicate API Flakiness
Replicate SSL timeouts are common from this environment. Pattern: first 1-2 attempts fail with `SSL: UNEXPECTED_EOF_WHILE_READING`, then 3rd or 4th succeeds. Strategy: just retry (not more than 3 times sequentially to avoid loop detection).

### Book Cover Sourcing
- Open Library is the best free source — covers API at `https://covers.openlibrary.org/b/id/{id}-L.jpg`
- Google Books API works without a key for basic metadata but doesn't always return covers
- Open Library ISBN lookups can hang — capped at 3 ISBN lookup attempts with `allow_redirects=True`

### Autonomous Workflow Maturity
The book summary workflow is now fully autonomous from end to end:
```
Research (web) → Fetch Cover → Plan.md → Infographics (Replicate) → Compress → EN + ZH HTML → Update Index → Commit → Push
```
Only remaining manual step is if the cover fetcher fails all 5 tries — then Dan adds the image manually.

### Book Research Depth Varies by Book
- Major books (Kahneman, Cialdini, Newport): Rich web sources available, deep content possible
- Niche/indie books (MindHub): Need to dig harder — found full TOC via PowerShow presentation, companion systems via Rumble/Goodreads
