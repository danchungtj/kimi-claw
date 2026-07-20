# China Paper Gold Shutdown — Research Plan

## Goal

Build `research/economics-finance/china-paper-gold-shutdown.html` — a single deep-research page answering: **"What do I do with my paper gold holdings in China?"** It fact-checks every claim in the video (`plans/The Day China Reveals Gold's Real Price.md`), documents what happened historically when paper vs. physical markets broke (sovereign + commodity cases), and delivers a scenario-based decision framework for a China-based holder. English only. Full citations per deep-research skill; visuals per stock-analysis skill.

Context: ICBC paper gold shutdown effective **2026-07-24** (5 days out). User holds affected products; exact fund names come later → fund-specific appendix is a follow-up phase.

## Research Questions (decomposition)

- **RQ1 — The event (fact-check):** Which banks (ICBC, PSBC, Ping An, others?), which exact products (账户金/account gold, accumulation plans?), exact dates, and what the official notices actually say. Is "July 24" real and what settles on that date?
- **RQ2 — Video data points (fact-check):** Gold ATH Jan 2026 then −30%; physical silver 40% premium in January; CBs bought 244t Q1 (strongest ever), 200t+ in 10 of 11 quarters; gold > US Treasuries in global reserves; HK vault expansion 200t→2,000t; 2014 SGE chairman quote; 1968 BoE floor-collapse anecdote (likely embellished — verify).
- **RQ3 — Sovereign parallels:** 1933 EO 6102 (forced conversion then revaluation); 1968 London Gold Pool collapse → two-tier price → 1971 Nixon → $850 by 1980; India gold import controls/monetization. **What happened to holders of the paper/restricted instrument each time?**
- **RQ4 — Commodity paper-market breaks:** 1980 silver (COMEX Silver Rule 7, liquidation-only); Mar 2020 gold EFP/spot-futures dislocation; Apr 2020 WTI negative (paper settled below zero); Mar 2022 LME nickel suspension + cancelled trades. Same question: what did paper holders actually receive?
- **RQ5 — China product mechanics:** Types (银行纸黄金/账户金, gold ETFs e.g. 518880, Au(T+D), accumulation plans), shutdown settlement terms (which price, which deadline), and which conversion paths remain legal (physical bars, SGE products, ETFs).
- **RQ6 — Scenario synthesis:** A) thesis correct → paper/physical gap, paper cashes out at suppressed price; B) official story → mundane risk-off, no dislocation; C) muddle → SGE premium emerges but capital controls trap arbitrage.

## Page Structure (stock-analysis skeleton, adapted)

Header + stat chips (gold price, drawdown from Jan peak, SGE premium, Q1 CB tonnes) → Executive summary (bullets) → 1. The Event (fact-checked timeline) → 2. The 1968 Parallel (hero history) → 3. When Paper Breaks: 4 cases (what holders got) → 4. The Mechanism (10 claims per ounce; diagram) → 5. The Two Tests (verified data) → 6. Scenarios A/B/C → 7. Your Options in China (decision matrix — scenario-conditional, no buy/sell recommendation, no disclaimer footer) → 8. Signals to Watch (✓/✗/~ checklist) → 9. Bottom Line (gold hero card) → 10. Appendix: fund-specific analysis (placeholder) → Sources (30+ footnotes).

**Charts (Chart.js, ~500px, `../../libs/chart.min.js`):**
1. Gold 1968–1980 — the precedent (two-tier → $850)
2. Gold 2024–Jul 2026 annotated (Jan ATH, −30% trough, bank notice dates, Jul 24 line)
3. Central bank quarterly net purchases (WGC data)
4. SGE–LBMA premium spread (the "two prices" test)
5. Gold vs. UST share of global reserves

## Tasks

- [ ] 1. Fact-check RQ1 (banks, products, dates, notice terms) → claims table, ≥2 sources each or `[unverified]`
- [ ] 2. Fact-check RQ2 (8 video data points) → extend claims table; flag embellishments (BoE floor)
- [ ] 3. Research RQ3 sovereign parallels → per-case "what holders got" + citations
- [ ] 4. Research RQ4 commodity breaks → per-case "what holders got" + citations
- [ ] 5. Research RQ5 China mechanics → settlement terms + legal conversion paths per product
- [ ] 6. Collect + verify chart data (WGC, LBMA/SGE, macro) → data blocks for the 5 charts
- [ ] 7. Draft RQ6 scenarios + options matrix → review against user's situation (China-based, paper products)
- [ ] 8. Build `china-paper-gold-shutdown.html` → renders clean; all 10 sections; 5 charts; inline footnotes
- [ ] 9. Cross-link: add card to `research/economics-finance/index.html`, link from `gold-price-outlook.html` → verify navigation
- [ ] 10. Final QA vs both skill checklists (citations, callouts, hero, no boilerplate) → checklist pass

## Done When

- [ ] Every video claim marked verified / conflicted / unverified with footnotes
- [ ] 4+ historical cases each answer "what did paper holders receive"
- [ ] Options matrix maps each scenario to concrete paths available in China
- [ ] Page passes deep-research checklist (≥5 sources/query, 30+ citations) + stock-analysis hard rules
- [ ] Committed locally; **not pushed** (per standing rule)

## Follow-up Phase (after delivery)

- User shares exact fund names → fund-specific appendix: per-product shutdown terms, deadline calendar, conversion steps.

## Notes

- Tone: clinical, skeptical — the video is a thesis, not gospel; present evidence both ways.
- The 1968 "floor collapse" is a popular anecdote — treat as color, verify before stating as fact.
- Existing `gold-price-outlook.html` covers H2 2026 bank targets — link, don't duplicate.
