# China Paper Gold Shutdown Research — 2026-07-22

## What Was Researched

Fact-checked claims about Chinese banks closing retail Shanghai Gold Exchange (SGE) accounts by July 24–31, 2026. Investigated historical parallels (1933 EO 6102, 1968 London Gold Pool, 1980 Silver Rule 7, 2020 EFP, 2020 WTI, 2022 LME nickel), central bank gold buying trends, Hong Kong's new clearing infrastructure, and the physical delivery premium vs paper benchmark distinction.

**Key analytical finding:** The "split" between paper and physical gold is real but happening in the physical delivery premium channel (+¥6.1–7.0/g, 400–500% above normal), NOT in the SGE fix (which was at a normal −¥5/g discount to London). This distinction was uncovered by the research-debunker skill and caused a major thesis revision.

## What Was Created

- **`research/economics-finance/china-paper-gold-shutdown.html`** — ~792-line English research report with 97 sources, 5 Chart.js charts, 11 sections covering: Event timeline, 1968 parallel, 8 historical case studies, mechanism analysis, fact-check table, price direction analysis, 3 scenarios, product options matrix, user's specific product (浙商积存金) analysis, signals to watch, appendix with glossary + product specs
- **`research/economics-finance/china-paper-gold-shutdown-zh.html`** — Full Chinese translation with Kaiti font, all charts/tables/callouts translated, nav cross-linking to English version
- **`plans/china-paper-gold-research-notes.md`** — Research notes with 97 source entries, verified/embellished/wrong claim tables, all 8 historical cases, product taxonomy, scenario analysis, chart data blocks
- Index card added to `research/economics-finance/index.html`
- Cross-links added from `gold-price-outlook.html` nav

## Dan's Product (Analyzed in Report)

- **Product:** 浙商银行积存金 (China Zheshang Bank Gold Accumulation Plan) via Alipay
- **Position:** 31.2563g at ¥927.81/g avg cost, ¥876.17/g current (−5.57%)
- **Key finding:** UNAFFECTED by July 24 shutdown (it's a bank-book product, not an SGE exchange contract)
- **Risk discovered:** CZB raised physical conversion fees in June 2026 without notifying existing customers (黑猫投诉 #17399005772) — "bank discretion risk"

## Key Decisions Made

1. **RMB per gram as the universal unit** — Dan explicitly said "We think in RMB only" and "Gold is traded by the gram in China." All USD/oz conversions replaced with ¥/g (÷31.1, ×6.8 CNY/USD).
2. **No "buy/sell recommendations"** — report is a decision framework, not advice
3. **"The video" framing removed** — focus on the event itself, not the source that prompted the research
4. **Acronyms expanded** — SGE → Shanghai Gold Exchange, CB → central bank, ICBC → Industrial and Commercial Bank of China, etc. throughout
5. **Plain language for layman** — "Two Prices of Gold" definition box added, "leverage" → "uses borrowed money", "margin escalation" → "made it harder to trade with borrowed money"
6. **Gold hero box for Bottom Line** —Dan's preferred visual treatment (dark gradient, gold/amber border) for the key conclusion

## Lessons Learned

- **Read tool offset parameter is mandatory** — repeatedly forgot to set `offset` when reading past line 350 of a file. The tool silently returns the first N lines if offset is omitted.
- **Parallel Edit calls can race** — when multiple Edit calls target the same file in one response block, later edits can silently revert earlier ones. For critical translations, do edits sequentially or verify after parallel batches.
- **Copy-then-edit strategy for large translations** — copying the English file to the `-zh.html` path first, then doing strategic Edit replacements section-by-section, was faster than writing the whole file from scratch.
- **debunker skill changes the thesis** — the fact-check audit uncovered that the fix (paper benchmark) and physical delivery premium are different metrics, shifting Scenario A probability from 15% to 35%.
- **Kaiti font via @font-face** — Chinese pages must load `simkai.ttf` from `/fonts/` folder, not rely on system fonts. Pattern: `@font-face { font-family: 'Kaiti'; src: url('../fonts/simkai.ttf') format('truetype'); font-display: swap; }`

## Files Modified

- `research/economics-finance/china-paper-gold-shutdown.html` (created + ~20 commits of refinement)
- `research/economics-finance/china-paper-gold-shutdown-zh.html` (created as copy, then fully translated)
- `research/economics-finance/index.html` (card added)
- `research/economics-finance/gold-price-outlook.html` (related link added)
- `plans/china-paper-gold-research-notes.md` (research notes)

## Unresolved Threads

- Live monitoring of physical delivery premium (weekly screenshots recommended)
- CZB's next fee adjustment (watch for 《商业银行服务价格管理办法》Article 23 compliance)
- Whether the July 24 shutdown produces visible price dislocation in the fix or only in physical
- Gold price direction post-July-24 — the report predicts "gold should rise medium-term if this is 1968-style"
