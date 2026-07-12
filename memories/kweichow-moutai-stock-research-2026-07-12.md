# Kweichow Moutai (600519.SS) Stock Research — 2026-07-12

## What Was Created

- **`research/economics-finance/kweichow-moutai-600519.html`** — Full deep-dive stock analysis of Kweichow Moutai (600519.SS). 7 sections, 58 sources, July 2026 audit. Bilingual landing via top-nav.
- **`research/economics-finance/kweichow-moutai-600519-zh.html`** — Full Chinese translation as a *separate* page (not a toggle on the same page). Kaiti font from `../fonts/simkai.ttf`. 58 citations preserved.
- **`research/economics-finance/index.html`** — Added `中文版` lang-link to the Moutai card meta line. Source count updated 32 → 58.
- **`skills/stock-analysis/SKILL.md`** — Rewritten (216 → 155 lines) to incorporate lessons from this build. Correlation-first framework, spread-as-series pattern, hero bottom-line card, signal checklist.

## Key Architectural Decisions

### Page structure (final)
1. Header + at-a-glance stats (5 stat chips)
2. Executive Summary — bullets, not prose
3. **Section 1: Price Correlations** (1.1 飞天批发价, 1.2 USDCNH, 1.3 房地产+消费)
4. Section 2: The Real Story — Young Chinese
5. Section 3: Bull vs Bear
6. Section 4: Signals to Watch (status-checked checklist)
7. **Section 5: Bottom Line** (hero card, gold/amber gradient)
8. Section 6: Appendix (6.1 fundamentals, 6.1.1 valuation history, 6.2 governance, 6.3 anti-corruption, 6.4 insider, 6.5 gold, 6.6 peers)
9. **Section 7: Price History** (moved to end — main chart + 7.1 ten-year annotated + 7.2 event drivers)
10. Sources

Bottom Line comes BEFORE the Appendix. Price History goes at the end so correlations stay top-level.

### Visual patterns that worked

- **Spread-as-a-series chart** (the signature pattern) — `飞天批发价 − 出厂价` charted as teal bars over 2006→2025, with both price lines overlaid. The gap (¥2,000 peak → ¥330 today) is the entire story of the company's pricing power. Don't chart the two lines independently — chart the gap.
- **Dual Y-axis on the real estate chart** — Moutai price on left in teal, 百城二手住宅 (2019=100) on right in purple, axes color-coded to match datasets. Without dual Y-axis, the real estate line looked flat.
- **Hero Bottom Line card** — `.bottom-line` class with dark amber gradient (`#1f1410 → #3a2a0a`), thick gold left border (`#fbbf24`), `★ THE BOTTOM LINE` label above heading, gold heading color, warm cream body. Visually pops from teal/red/yellow callouts elsewhere.
- **Signal-watch checklist** — 8-row table with `✓ / ✗ / ~` status indicators. Most actionable element on the page; readers screenshot it.
- **Bull vs Bear as 2 cards** — `.success` and `.danger` classes, max 5 bullets each, no hedging.

## What Was Removed (Dan's explicit feedback)

- **`"No buy/sell recommendation. This is a framework..."`** — Stripped from Bottom Line. Don't add this boilerplate to research reports.
- **`"Research by Kimi Claw · July 2026"`** footer line — Stripped. No author byline on research pages.
- Author/credit footers in general — Don't add them.

## Bilingual Page Pattern (codified)

- **Separate file**, not a toggle on the same page (Dan's explicit instruction).
- English page links to `中文版` in top-nav (right-aligned).
- Chinese page links to `English` in top-nav (right-aligned).
- Index cards only link the English version; users discover Chinese from inside the English page.
- Chinese page font: `@font-face { font-family: 'Kaiti'; src: url('../fonts/simkai.ttf') format('truetype'); ... }` with PingFang SC / Microsoft YaHei web fallbacks. Same pattern as `gold-price-outlook-zh.html` and `esat-china-guide-alina-2027-zh.html`.

## Plain-English Macro Explaners

Every macro chart gets a 3-sentence explainer adjacent to it: (1) what is this thing, (2) what drives it, (3) why does the stock care. Don't put in a separate glossary.

For the USDCNH chart:
- **What is USDCNH?** US dollars per Chinese yuan. Rising = RMB weakening.
- **What drives it?** US rates · China growth · trade war/tariffs · global risk-off.
- **Why does Moutai care?** Foreigners are the marginal buyer of A-shares. They sell both at once.

For the 飞天批发价 chart:
- Define 出厂价 / 批发价 / 零售指导价 in 3 bullets.
- Explain *why* the spread matters: when批发价 ≫ 出厂价, distributors make money, so do you. When it converges, pricing power is gone.

## Charts in This Report (full list)

| ID | Chart | Pattern |
|---|---|---|
| `spreadChart` | Mixed bar+line: 出厂价 line (blue) + 批发价 line (red) + 价差 bar (teal) | Spread-as-series, dual Y-axis |
| `propertyChart` | Dual Y-axis line: Moutai (teal) + 百城二手住宅 (purple) | Cross-unit comparison, index-normalized 2019=100 |
| `macroChart` | Grouped bar: 社零增速 + GDP增速 | Side-by-side growth comparison |
| `priceChart` | Line: monthly Moutai close 2019-2026 | Standard price chart |
| `goldChart` | Line: gold (USD/oz) + Moutai, both indexed 2019=100 | Diverging-correlate comparison |

Chart heights standardized at 504px (30% reduction from 720px baseline, per AGENTS.md hard rule for Chart.js).

## Push Sequence

| Commit | Files | Description |
|---|---|---|
| `26062bb` | English page | Style: gold bottom-line hero; exec summary as bullets |
| `44c3879` | English page | Reorganize: price history → §7, Bottom Line → §5, dual Y-axis on real estate |
| `a5b57cd` | English + Chinese + index | Add separate Chinese page; drop disclaimer & author footer |
| `f5cbb05` | Skill | Rewrite stock-analysis skill: correlation-first, spread-as-series, hero bottom line, signal checklist |

All commits local; only the final `a5b57cd` was pushed to `origin main` on 2026-07-12 (`8d27b7e..a5b57cd`). Skill update `f5cbb05` is held for explicit push.

## Pattern for Future Stock Research (codified into `skills/stock-analysis/SKILL.md`)

1. **Discover correlations before writing anything.** Ask: what does the company sell, what human behavior drives demand, what macro variable proxies for that behavior?
2. **Lead with the correlations**, not the income statement.
3. **Chart the spread**, not the two lines. The gap is the story.
4. **Dual Y-axis** when units differ. Color-code axes to datasets.
5. **Hero treatment for Bottom Line.** Make it visually impossible to miss.
6. **Signal-watch checklist** = actionable. Use ✓/✗/~ status indicators.
7. **Plain-English explainers adjacent to charts.** Not in a separate glossary.
8. **Bull/Bear = 2 cards, max 5 bullets each.**
9. **No buy/sell recs, no disclaimer, no author footer** in the report.
10. **Bilingual as separate file**, not a toggle. English page links to it via `中文版` in top-nav.
11. **Price History at the end** of the page, not at the top.

## Open Threads / Next Steps

- Could add a quarterly tracker HTML page that pulls the wholesale price + CNH + property index automatically and re-evaluates the signal-watch checklist.
- Real estate 1.3.1 macro chart could be expanded to include 70-city new-home index (currently just retail sales + GDP).
- The "young Chinese" product table could be expanded with sales numbers per SKU if Reuters/Bloomberg data becomes available.
- The same patterns (correlations-first, spread-as-series, hero bottom line) should be applied when the user requests the next stock (AAPL, NVDA, BYD, etc.).
