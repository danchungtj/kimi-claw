# Country Admissions Dossiers — Malaysia, NZ, HK, UK (2026-07-31)

## What Was Created

- **`research/admissions/malaysia-mainland-admissions.html`** (+ `-zh.html`) — Comprehensive Malaysia dossier for mainland passport holders. Survey overview → how it applies to TEHS → best-school requirements → visa → housing → cost analysis. Includes §5.5 intake/application-window calendar (added 2026-07-31).
- **`research/admissions/nz-mainland-admissions.html`** (+ `-zh.html`) — Full NZ dossier (12 sections, EN + ZH). §5.5 intakes & the NZ academic year added 2026-07-31.
- **`research/admissions/hk-mainland-admissions-zh.html`** — Chinese version of the HK dossier (8 sections: quota landscape, early-visa pattern, deposits, housing, 降con negotiation, 2025–26 policy changes, glossary, sources).
- **`research/admissions/uk-mainland-admissions-zh.html`** — Chinese version of the UK dossier (12 sections mirroring the EN page, incl. UAT-UK, Cambridge/Oxford deep dives, UAL, UCAS, visa, 预科 foundation, social media, counselor action list, 3-question personal statement, glossary A–F, sources).
- **`research/admissions/index.html`** — All four dossiers linked (HK · UK · Malaysia · NZ); count line updated to "7 bilingual guides · 2 past-paper archives · 4 dossiers". Fixed a pre-existing bug: UK card's `onclick` pointed at the HK page.
- **UK EN page** — §10 added: UCAS 3-question personal statement (placed above glossary, per Dan's request).
- **`skills/country-admissions-news/SKILL.md`** — Codified lessons from the UK/Malaysia builds (parallel-edit clobbering, RMB conversion, verification discipline).

## Key Facts Captured (per country)

### Malaysia
- Twin academic calendar: UM intakes March & October; Monash Oct 2026 hard dates (applications 14 Aug, visa file 21 Aug); private universities (Taylor's, Sunway, UCSI) run 3 intakes/yr.
- EMGS visa process: 4–8 week lead; 3–4-month rule for applying.

### New Zealand
- Feb–Nov academic year. Sem 1 (main) starts 1 Mar 2027 — apply May–Nov 2026 (Otago window 1 May–15 Nov, VUW close 8 Dec, Massey 31 Oct, UoA 1 Mar 2027). Sem 2 (July start) applies Apr–Jun 2027.
- Otago scholarship deadline 15 Aug; Otago colleges 30 Sep.
- Visa is the real deadline — course-level early closes exist.

### Hong Kong
- Quota arc: 20% → 40% → 50% of non-local places; demand (35K→65K applications) outrunning the cap.
- Early-conditional-visa pattern across HKU/CUHK/HKUST/PolyU — visas issued only after conditions met.
- HKU non-refundable deposit HKD 30,000. No first-year housing guarantee (~20–40% chances).
- Discarded source: studyin.hk (fabricated quota reduction claims).

### UK (2027 entry)
- UAT-UK (Imperial–Cambridge JV) runs TMUA/TARA/ESAT at Pearson VUE. Oxford retired MAT/PAT/TSA/CAT/MLAT/PhilAT/BMSAT/AHCAAT.
- China/HK/Macau fixed October window: booking closes 28 Sep 2026, tests 12–16 Oct, ONE sitting, no retakes. TMUA China 90th pct 8.4 / median 5.4.
- Graduate Route cut to 18 months for applications on/after 1 Jan 2027 (PhD stays 3 years). Student visa £558, IHS £776/yr, eVisa replaced BRP 25 Feb 2026, 10–15% mainland apps randomly document-checked (48-hr deadline).
- Foundation (预科): only UCL/KCL run their own IFPs; QAA July 2024 review found "no systemic problem"; progression UCL 62%, Leeds 94%.
- UAL 2027: LCC PDF-only 20-page portfolios, CSM process pages 30%+, IELTS 2-yr validity, LCF at East Bank Stratford.
- UCAS personal statement = 3 questions, 4,000 chars total (incl. spaces), ≥350 per answer.

## Key Decisions & Learnings

### Verification discipline ("official source wins")
- **UK zh draft-1 contained fabricated facts** — UAT-UK mischaracterized as a medical test, Graduate Route said 2 years, wrong UAL/UCAS/Cambridge IB bars (I wrote 40–42; EN says 42–43). Caught via self-verification Grep loop against the EN source; the file was rebuilt from scratch from verified EN text rather than patched.
- Same discipline as prior dossiers: discarded-source warnings inline (younioffer's PhD-2.5-year claim contradicted by gov.uk; studyin.hk HK quota fabrication; "IC Foundation"/"LSE IFP" don't exist as university-run products).
- Social-media "student experience" content is mostly agency marketing (新东方, 金吉列) — treat anecdotes as directional, never gospel.

### Build mechanics
- **Write truncates at ~5,000 chars** → construct large zh files as Write-head+hero, then sequential Edit-appends per section group.
- **Never parallel-edit the same file** — edits race and clobber (codified into SKILL.md).
- PowerShell 5: no `&&` chaining — split commands.
- HK zh and UK zh pages: KaiTi font via `@font-face` (../../fonts/simkai.ttf), 18px body, lang-toggle with 中文 active, footer attribution to Dan Chung.

### RMB conversion (shown inline per AGENTS.md rule)
- ≈¥9.4/£ (July 2026) for UK; ≈¥0.92/HKD for HK; date-stamped note included on each page.

## Dan's Preferences Demonstrated
- "Survey and lots of detail" — survey overview first, then TEHS-specific application, then per-school breakdown.
- Show all non-CNY prices in RMB inline.
- Chinese pages must mirror EN content section-for-section; entirely separate -zh.html files (no toggle).
- "Create the Chinese version. Then link ... to index and then push" — the standard ZH workflow.
- For countries with no fixed application deadlines (MY/NZ), he explicitly asked WHEN to apply — calendar/semester systems are essential context.

## Next Steps
- Other countries on Dan's list (SG partially done in Oscar guide; US/Canada/Australia if requested).
- Note: `country-admissions-news` skill references HK/UK as reference pages — MY/NZ now exist as additional reference implementations.
- If deeper UK work continues: monitor whether UAT-UK 2027 percentile data gets officially published (currently community-circulated 8.4/5.4).
