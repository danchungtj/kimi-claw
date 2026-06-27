# Oscar UK & Singapore Maths Admissions Research — 2026-06-26

## What Was Created

- **`research/uk-maths-admissions-ib.html`** — Dual-country admissions guide for Oscar (Chinese IB student, 2027 entry). Covers 11 UK universities + 4 Singapore universities (NUS, NTU, SMU, SUTD). 19 sections including TMUA guide, MAT→TMUA switch, visa/Student Pass, dual-track strategy, and a combined UK+SG application timeline.
- **`research/uk-maths-admissions-ib-zh.html`** — Full Chinese translation with simkai font and language toggle.
- **`research/tmua-past-papers.html`** — Chinese-language download page for all 47 TMUA PDFs (2016-2023), organized by year with worked answers, answer keys, specimen papers, and prep notes. Linked from both admissions pages via a prominent callout box.
- **`research/tmua-past-papers/`** — 47 PDFs removed from .gitignore and pushed to GitHub so students can download directly from the live site.
- **`skills/university-admissions-research/SKILL.md`** — Reusable skill for building verified admissions research pages for any country/curriculum/student profile. Mandates `research-debunker` audit after page creation.
- **`research/letter.md`** — Humanized a Chinese principal's recommendation letter for Wang Zihuan using the Text Humanizer skill (kept natural repetition, removed AI-isms).
- **3 timeline infographics** in `research/images/oscar-timeline/` generated via Replicate Nano Banana Pro, compressed to <100KB.

## Key Decisions & Learnings

### Content
- Cambridge Mathematics now requires TMUA (October sitting) + STEP 2 and 3 (1,1) for conditional offers. The first version of the page incorrectly said Cambridge doesn't use TMUA.
- Oxford switched from MAT to TMUA for 2027 entry. This was confirmed and explained in detail.
- Warwick requires 7 in Math AA HL (not just "666 at HL").
- English B HL at grade 6 is NOT accepted everywhere — Cambridge, LSE, Bristol, KCL, and UCL higher-level programmes typically require grade 7.
- UK visa fee is £558 (not £490), maintenance is £13,761 London / £10,539 outside London.
- UCAS opens 12 May 2026, equal consideration deadline is 13 Jan 2027.
- TMUA January registration closes 21 Dec 2026.
- Singapore: no admissions tests required, actual IB results drive admission (not predicted), 30-50% cheaper than UK, IB English B accepted by all 4 universities, S$5,000 security bond for Chinese nationals.

### Process
- **PDF pushing requires batching** — 47 PDFs at ~19MB total failed in one push over the VPN. Splitting into 5 batches of ~10 PDFs each worked. Each batch ~3-5MB.
- Text Humanizer skill: Chinese principals repeat themselves — don't strip repetition, that's a human trait. Focus on removing -ing analyses, promotional language, formulaic transitions, and generic conclusions.
- The `research-debunker` skill is not installed as a Trae skill. Audit was done manually by cross-checking official sources via WebSearch.

## Dan's Preferences Demonstrated
- Page should speak directly to the student ("you"/"your") not in third person ("Oscar/he").
- No post-date on research pages.
- Chinese page must match English page content exactly.
- TMUA downloads link should be a prominent callout box, not inline text.
- Batched pushes for large binary files over shaky VPN connections.

## Next Steps
- Add QS rankings section (requested but deferred).
- Fix remaining 64 PMT TMUA paper download failures in `scripts/download_tmua_papers.py`.
- Research other countries for Oscar (requested: "other countries after UK").
