---
name: "stock-analysis"
description: "Builds correlation-driven stock research with actionable signals. Invoke when user asks to analyze a stock, ticker, or investment thesis for any market."
---

# Stock Analysis (v2)

Build the report **correlations-first, signals-last**. The reader should walk away knowing (1) what moves the stock, (2) what the debate is, (3) what to watch next. Skip boilerplate.

## When to Invoke

User says: "analyze [ticker]", "research [stock]", "valuation of [company]", "bull/bear case for [stock]", "fundamental analysis of [stock]", "build me a memo on [company]".

## Core Principle — Lead With What Moves The Stock

Every equity has 2–3 **macro/asset/peer correlations** that explain >70% of price variance. Surface them first, not the income statement. The income statement is what management controls; the correlations are what the market controls.

**Discover correlations before writing a single line of analysis.** Ask:
- What *physical* thing does this company sell? (luxury goods, oil, semis, real estate, beer)
- What *human behavior* drives demand? (gifting, commuting, housing wealth, partying)
- What *macro variable* proxies for that behavior? (consumer confidence, oil price, US10Y, USDCNH, housing index)

Examples from real analyses:
- **Kweichow Moutai (600519)** → 飞天批发价 (pricing-power signal) · USDCNH (foreign flows) · 百城二手住宅 (luxury proxy)
- **AAPL** → 全球智能手机出货量 (demand) · US10Y (long-duration equity) · 美元指数 (translation)
- **TSLA** → 全球EV销量 (TAM) · 标普500成长/价值比 (factor rotation) · WTI原油 (consumer spending power)
- **NKE** → 中国社零 (geographic exposure) · 美元DXY (translation) · 棉花/海运指数 (input cost)

## Page Structure (use this order)

```
1. Header + at-a-glance stats (price, drawdown, PE, yield, ROE)
2. Executive Summary — bullets, not prose
3. Correlations (2–3 macro charts, each with plain-English explainer)
4. The Story — the secular/structural thesis
5. Bull vs Bear — two side-by-side cards, max 5 bullets each
6. Signals to Watch — checklist table with status
7. Bottom Line — hero card (gold/amber), 2 paragraphs
8. Appendix — fundamentals, governance, history, peer comp
9. Price History — long-term chart + event timeline (move to end)
10. Sources
```

Don't change the order unless the user asks. Bottom Line before Appendix, Price History last.

## Visual Patterns

These are hard-won patterns. Use them.

### 1. Spread-as-a-series (most important pattern)
When the story is "the gap between two prices", chart the gap as its own bar series, not the two lines independently.
- Moutai example: 飞天批发价 − 出厂价 (¥/瓶), 2006→2025. Peak ~¥2,000 in 2020–21, today ~¥330. The story is the *spread compression*, not the lines.
- Other candidates: AAPL services gross margin − hardware gross margin, two-year/ten-year Treasury spread, ChinaA−ChinaH premium for dual-listed names.

Implementation: Chart.js mixed `bar` + `line` with two Y-axes. Bar is the spread, lines are the two prices.

### 2. Dual Y-axis for cross-unit comparison
When the two correlated variables have different units (price in ¥ vs index =100, or stock price vs yield %), use dual Y-axes with matching colors.
- Moutai: stock price on left in teal, 100-city housing index on right in purple. Color-code axes to match datasets.
- Each axis gets a title stating the unit.
- Use index normalization (2019=100) when raw magnitudes are incomparable.

### 3. Index normalization
For long-term charts, rebase everything to a common base year (e.g., 2019=100). Drop raw magnitudes. Lets the reader compare slopes, not absolute levels.

### 4. Hero Bottom Line card
The Bottom Line is the report's punchline. Make it visually distinct:
- Different background (e.g., dark amber gradient `#1f1410 → #3a2a0a`)
- Thick colored left border (gold `#fbbf24`)
- Label above the heading (`★ THE BOTTOM LINE` or `★ 核心结论`)
- Heading in accent color, body in warm cream
- 2 paragraphs. No more.

### 5. Signal-watch checklist
A 2-column table: signal / status. Status is ✓ (met), ✗ (not met), or ~ (mixed/early). This is the most actionable element in the report — readers screenshot it. Use it.

### 6. Bull vs Bear as cards
Two side-by-side `<div>`s with `.success` (teal) and `.danger` (red) classes. Max 5 bullets each. No hedging inside either card.

### 7. At-a-glance stat chips
4–5 small stat chips under the header. Price, drawdown from peak, PE, yield, ROE. Color the drawdown red.

### 8. Image charts for annotated history
For 10-year annotated price history, generate a JPG infographic externally and embed as `<figure><img></figure>`. Don't try to do annotations in Chart.js — it gets messy.

## Plain-English Macro Explaners

Every macro chart in the report should have a **3-sentence explainer next to it**: (1) what is this thing, (2) what drives it, (3) why does the stock care. **Adjacent to the chart, not in a glossary at the end.**

Example — for a USDCNH chart:
> **What is USDCNH?** US dollars per Chinese yuan. Rising = RMB weakening.
> **What drives it?** US rates · China growth · trade war/tariffs · global risk-off.
> **Why does Moutai care?** Foreigners are the marginal buyer of A-shares. They sell both at once.

Don't make the reader flip pages to learn what USDCNH is.

## Section Numbers (current convention)

For stock reports, use:
- 1. Correlations
- 2. The Story (secular thesis)
- 3. Bull vs Bear
- 4. Signals to Watch
- 5. Bottom Line
- 6. Appendix (fundamentals, governance, valuation, peers)
- 7. Price History (moved to the end)

Keep numbers tight. Sub-sections 6.1, 6.1.1 only when needed.

## Hard Rules

1. **Lead with correlations, not with the company.** Don't open with "Apple is a leading technology company." Open with "what moves the stock."
2. **Chart the spread, not the two lines.** The gap is the story.
3. **Dual Y-axis when units differ.** Color-code axes to datasets.
4. **Hero treatment for the Bottom Line.** Make it visually impossible to miss.
5. **Actionable = signal checklist with status.** Not a "what to watch" essay.
6. **Plain-English next to chart.** Define technical terms where they appear.
7. **No buy/sell recommendations.** Use rating language (Bullish/Neutral/Bearish) with reasoning, but do **not** add a disclaimer paragraph or "no investment advice" footer in the report. The user has explicitly removed this boilerplate.
8. **No "Research by [name]" or dated author footer.** Strip before publishing.
9. **Bull/Bear = 2 cards, max 5 bullets each.**
10. **Sources are mandatory.** Every factual claim gets a footnote. Aim for 30+ citations per deep-dive.
11. **Bilingual (zh) page is a separate file**, e.g. `ticker-zh.html`. Load Kaiti font from `../fonts/simkai.ttf`. Index page only links the English version; the English page has a `中文版` link in top-nav.

## Skip

- Long opening paragraphs explaining what the company does
- Separate "Glossary" section
- "Disclaimer" / "No investment advice" boilerplate
- Author/research-by footer
- Buy/sell call ("we recommend a Buy")
- Verbose Conclusion restating the report
- "What you'll learn in this report" tease

## Output (HTML, single file)

Use the existing `research/research.css` master stylesheet. Charts via `../../libs/chart.min.js`. Generate annotated images via `scripts/replicate_generate.py` and compress to <100KB via `scripts/compress.py` before embedding.

Page skeleton: `header → executive-summary → sections 1–7 → sources → footer`. Keep `lang-link` for cross-language switch.

## Example Opening (use this style)

> **Header**: `贵州茅台 (600519.SS)` with 5 stat chips below (price, drawdown, PE, yield, ROE).
> **Executive Summary**: 1 paragraph setup + 5 bullets + a bottom-line read box.
> **Section 1.1**: Two-line "what is this metric" explainer, then the chart, then a one-sentence "key insight" callout.

Don't write essays. Each section: 1–2 sentences of context, the visual, the callout. Move on.

## Data Sources

- US: SEC EDGAR (10-K/10-Q), Yahoo Finance, FRED (macro)
- A-shares: 上交所/巨潮资讯 (annual reports), 东方财富 (flows), 国家统计局 (macro), 雪球 (price)
- Hong Kong: HKEXnews.hk
- Cross-asset: Macrotrends, Investing.com, TradingView
- Always prefer primary sources (regulator filings, company IR) over aggregators
