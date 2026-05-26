# Session Memory: May 19, 2026 — Research, Skills, and API Credit Crisis

## What We Did

### 1. Matt Lee Family Roots Research
Created a comprehensive research guide at `research/matt-lee-family-research.html` for tracing ~1920s Dongguan emigration. Fact-checked all original links, corrected wrong URLs (ql.dg.gov.cn, dag.dg.cn), added novel angles (CAR Facebook Group, Xiaohongshu, DNA platforms), bilingual outreach templates, and an AI-generated escalation ladder infographic. Added to research index as post #11. Compressed the infographic from 4.3MB to 526KB. Added robots.txt and noindex meta tag to keep the page off search engines.

### 2. Replicate API Credit Crisis
Attempted to generate two flowchart infographics using `google/nano-banana-pro` via Replicate API. The first session's images were lost due to a terminal reset. During regeneration, hit rate limits (429) repeatedly. Investigation revealed ~5,000 predictions had been made on the account that day, consuming significant credits. Root cause: unclear — possibly a pagination bug in the audit script, a background process, or the API's `num_samples` parameter creating multiple predictions per call. Dan started with ~$20, added $50, and was left with ~$34. Key lesson: always use `--dry-run` first, never write ad-hoc Python for API calls, and always check the skill's canonical scripts before generating.

### 3. Skills Infrastructure Overhaul
- Created `skills/replicate-image-generation/scripts/` with `generate_image.py` and `batch_generate.py`
- Both scripts enforce hard caps: MAX 10 images per batch, 10-minute total time cap per batch, `--dry-run` preview mode
- Updated SKILL.md with correct script paths, safety guards table, and prompt writing tips
- Updated `ai-image-generator` SKILL.md to note: "Do NOT use Silicon Flow for educational infographics"
- Updated AGENTS.md with new hard rules: no ad-hoc scripts, max 10 images, no Silicon Flow for infographics, always dry-run first
- Fixed `.gitignore`: changed `scripts/` to `/scripts/` so skill scripts are tracked while root-level ad-hoc scripts are ignored
- Added `replicate-image-generation` and `deep-research` to AGENTS.md skill registry

### 4. Serialized Teen Fiction Skill
Created `skills/serialized-teen-fiction/SKILL.md` — a complete guide for writing addictive 10-post story arcs for Chinese teenage girls. Based on research into Chinese web fiction (网文), micro-dramas (duanju), and platform trends (Qidian, Zhihu Yanyan). Includes: 10-post TV-season structure, voice/style rules, genre mix tables, chapter ending templates, quality checklist, 7 arc premise examples, and student workflow. Created a sample beat sheet for "The Ghost Dorm Monitor" arc demonstrating every post.

### 5. Teen Voice Style Skill
Created `skills/teen-voice-style/SKILL.md` — a prose voice guide fusing Maggie Stiefvater (Raven Cycle) and Suzanne Collins (Hunger Games). Researched both authors' techniques online, analyzed their sentence structures, humor patterns, and emotional delivery. The fusion: close-third present tense, physicality over abstraction, one perfect detail per scene, dry wit in dark moments, short sentences with occasional lyrical flourish, and unspoken tension. Includes before/after examples and Chinese adaptation notes.

## Key Decisions

- No Silicon Flow for infographics — FLUX produces garbled text. Use Replicate (Nano Banana Pro) for educational content with readable labels.
- All API generation must use canonical skill scripts, never ad-hoc Python.
- `--dry-run` is mandatory before any real generation.
- Skills should be tracked in git; ad-hoc scripts should not.
- Research pages with sensitive content get robots.txt + noindex.

## Mistakes & Lessons

- **API credit blowout:** Generated too many predictions without understanding the cost structure. Fix: hard caps in scripts, dry-run first, use canonical scripts only.
- **Scripts not tracked:** Initially put scripts in gitignored locations. Fix: `/scripts/` in .gitignore (root only), skill scripts tracked.
- **Session reset lost images:** First generation completed but files disappeared. Fix: commit images immediately after generation.

## Next Steps (Unresolved)

- Monitor Replicate credit usage and understand actual cost per prediction
- Consider creating a shared student workspace separate from kimi-claw for the fiction skills
- Test the serialized-teen-fiction skill with a real arc generation

## Files Created/Modified

- `research/matt-lee-family-research.html`
- `research/index.html`
- `research/images/matt-lee-family/`
- `skills/replicate-image-generation/SKILL.md`
- `skills/replicate-image-generation/scripts/generate_image.py`
- `skills/replicate-image-generation/scripts/batch_generate.py`
- `skills/replicate-image-generation/scripts/heartbeat_batch_generate.py`
- `skills/ai-image-generator/SKILL.md`
- `skills/serialized-teen-fiction/SKILL.md`
- `skills/serialized-teen-fiction/examples/sample-arc-beat-sheet.md`
- `skills/teen-voice-style/SKILL.md`
- `AGENTS.md`
- `.gitignore`
- `robots.txt`
