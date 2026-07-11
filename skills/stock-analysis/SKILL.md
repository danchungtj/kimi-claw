---
name: "stock-analysis"
description: "Analyzes stocks using fundamental and technical frameworks for US, China A-shares, and Hong Kong markets. Invoke when user asks to analyze a stock, ticker, or investment thesis."
---

# Stock Analysis

Structured stock analysis across US, China A-shares, and Hong Kong markets. Produces an investment memo-style report with valuation, profitability, risk, and bull/bear cases.

## When to Invoke

**Trigger:** User asks to "analyze [ticker]", "research [stock]", "valuation of [company]", "bull/bear case for [stock]", or "fundamental analysis of [stock]".

## What This Skill Does

- Fundamental analysis (P/E, P/B, ROE, margins, growth, debt)
- Technical analysis (trend, support/resistance, indicators)
- Peer comparison and industry positioning
- Risk assessment and investment thesis
- Structured report output

## What It Cannot Do

- Access real-time prices or live market data
- Give buy/sell recommendations
- Guarantee future performance
- Access proprietary data

## Required Inputs

1. **Ticker / Stock code** — e.g. `AAPL`, `600519.SH`, `0700.HK`, `TSLA`
2. **Market** — US / China A-shares / Hong Kong
3. **Analysis type** (optional):
   - Quick Analysis (default)
   - Deep Dive
   - Technical Review
   - Peer Comparison
4. **Financial data** — user provides, or assistant researches from public sources

## Analysis Framework

### Valuation Ratios

| Metric | Formula | Interpretation |
|---|---|---|
| P/E | Price / EPS | <15 undervalued, >25 expensive |
| P/B | Price / Book Value | <1 potential value, >3 growth priced in |
| P/S | Price / Revenue | Useful for unprofitable companies |
| EV/EBITDA | Enterprise Value / EBITDA | <10 attractive, >15 expensive |
| PEG | P/E / Growth Rate | <1 undervalued relative to growth |

### Profitability Metrics

| Metric | Formula | Good Benchmark |
|---|---|---|
| Gross Margin | Gross Profit / Revenue | >40% strong pricing power |
| Operating Margin | Operating Income / Revenue | >15% efficient operations |
| Net Margin | Net Income / Revenue | >10% healthy profitability |
| ROE | Net Income / Equity | >15% good capital efficiency |
| ROIC | NOPAT / Invested Capital | > WACC value creation |

### Growth Metrics

| Metric | What to Look For |
|---|---|
| Revenue Growth | >10% YoY indicates strong demand |
| EPS Growth | Should outpace revenue |
| FCF Growth | Sustainable growth driver |

### Financial Health

| Metric | Formula | Safe Range |
|---|---|---|
| Debt/Equity | Total Debt / Equity | <1 for most industries |
| Current Ratio | Current Assets / Current Liabilities | >1.5 healthy liquidity |
| Interest Coverage | EBIT / Interest Expense | >5 comfortable |
| FCF Yield | FCF / Market Cap | >5% attractive |

### Technical Checklist

- **Moving Averages**: 50-day vs 200-day crossovers
- **MACD**: Momentum and trend direction
- **RSI**: Overbought (>70) / Oversold (<30)
- **Support/Resistance**: Key price levels
- **Patterns**: Head and shoulders, double top/bottom, breakouts

## Workflow

```
USER REQUEST
    │
    ├─► Ask for ticker, market, analysis type, horizon
    │
    ├─► Research latest financials (web search or user-provided)
    │
    ├─► Run framework: valuation + profitability + growth + health
    │
    ├─► Technical snapshot (if requested)
    │
    ├─► Build bull/bear cases
    │
    └─► Output formatted report
```

## Output Format

```markdown
# Stock Analysis Report: [TICKER]

**Company**: [Full Name]
**Market**: [Exchange]
**Sector**: [Industry]
**Analysis Date**: [Date]
**Horizon**: [Short-term / Medium-term / Long-term]

---

## Executive Summary

[2-3 sentence overview and thesis]

**Rating**: [Bullish / Neutral / Bearish]
**Risk Level**: [Low / Medium / High]

---

## Key Metrics at a Glance

| Metric | Value | vs Industry | Assessment |
|--------|-------|-------------|------------|
| P/E | XX.X | +/-XX% | [Undervalued/Fair/Expensive] |
| P/B | X.XX | +/-XX% | |
| ROE | XX.X% | +/-XX% | |
| Revenue Growth | XX.X% | +/-XX% | |
| Net Margin | XX.X% | +/-XX% | |
| Debt/Equity | X.XX | +/-XX% | |

---

## Fundamental Analysis

### Business Overview
[Description, revenue streams, competitive advantages]

### Financial Performance
[Revenue, profitability, cash flow trends]

### Valuation Assessment
[Fair value estimate, historical and peer comparison]

---

## Technical Analysis (if requested)

### Price Trend
[Trend, momentum]

### Key Levels
- Support: $XX.XX
- Resistance: $XX.XX
- 52-week Range: $XX.XX - $XX.XX

---

## Risk Factors

1. [Risk 1]
2. [Risk 2]
3. [Risk 3]

---

## Investment Thesis

### Bull Case
[Positive scenario]

### Bear Case
[Negative scenario]

---

## Disclaimer

This analysis is for informational purposes only and does not constitute investment advice. Past performance does not guarantee future results.
```

## Data Sources to Use

- Company investor relations / annual reports
- Yahoo Finance, Google Finance, Bloomberg
- SEC filings (10-K, 10-Q) for US stocks
- HKEXnews.hk for Hong Kong stocks
- East Money / Sina Finance for China A-shares
- Industry reports and peer company filings

## Hard Rules

1. **Never give buy/sell recommendations.** Use rating language only (Bullish/Neutral/Bearish) with reasoning.
2. **Always disclose data source and date.** Financials go stale quickly.
3. **Flag missing data.** If a key metric cannot be found, say so explicitly.
4. **Use peer context.** A 30x P/E means little without industry comparison.
5. **Separate facts from forecasts.** Label assumptions clearly.

## Example User Prompt

> "Analyze Apple (AAPL) stock. Focus on fundamentals and current valuation."

## Example Response Opening

> # Stock Analysis Report: AAPL
> **Company**: Apple Inc.  
> **Market**: NASDAQ  
> **Sector**: Technology / Consumer Electronics  
> **Analysis Date**: [Date]
