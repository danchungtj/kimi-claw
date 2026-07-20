# Research Notes — China Paper Gold Shutdown

Working scratch file for claims, sources, and verification status. Used to build the final report.

---

## RQ1 — The Event (fact-check)

**Core finding: The video's framing is materially wrong.** This is NOT a "paper gold" ban. Chinese banks are shutting down **leveraged, exchange-linked trading** (SGE deferred contracts + spot竞价). Pure paper gold (账户金/记账式黄金) and physical gold products remain legal and unaffected.

### Verified claims

| Claim | Status | Sources |
|---|---|---|
| ICBC shutdown effective 2026-07-24 (Friday) end-of-clearing | ✅ Verified | ICBC notice via Sina/证券时报 [1][2]; 中国经营报 [4]; gold.org.cn [9] |
| Products affected: Au99.99, Au100g, Au99.95, PGC30g, Au(T+D), mAu(T+D), Ag(T+D), Au(T+N1), Au(T+N2) | ✅ Verified | Same as above — all SGE exchange contracts, NOT bank 账户金 |
| After close: position holders' 平仓/卖出/提货 rights restricted | ✅ Verified | ICBC notice [1][2] |
| ICBC advises: sell/close/take delivery + withdraw margin balance | ✅ Verified | ICBC notice [1][2] |
| PSBC moved first: announced 2026-02-11, stopped by 2026-03-13 | ✅ Verified | PSBC official site [8]; Sina [3]; BigGo JP [7] |
| PSBC formal停办公告 2026-03-17; force-close deadline 2026-03-27 | ✅ Verified | PSBC official site [8]; Sina [3] |
| Ping An: 2026-03-10 phase-out notice; 2026-06-10 spot contract close; 2026-06-30 final | ✅ Verified | Sina [3]; BigGo JP [7]; 0515yc [5] |
| 广发银行 (CGB): 2026-06-22 notice, end of June 2026 full stop | ✅ Verified | Sina [3]; 0515yc [5] |
| 建设银行 (CCB): 2026-06-25 notice, effective 2026-07-24 | ✅ Verified | 0515yc [5]; 中国经营报 [4] |
| 中国银行 (BOC): 2026-07-10 notice, effective 2026-07-31 | ✅ Verified | BOC official site [6] |
| Margin ratios raised across industry: 80%→100% (Feb)→120% (early Jun)→140% (late Jun) | ✅ Verified | New Austrian Econ [10]; Sina [11]; 中国经营报 [4] |
| 广发 raised to 140% (highest in industry) | ✅ Verified | 中国经营报 [4] |
| Official reason: risk management, investor protection, 2020 原油宝 precedent | ✅ Verified | Sina [3][11]; Eastmoney [12]; 中国经营报 [4] |
| Physical gold, 积存金 (accumulation plans), gold ETFs unaffected | ✅ Verified | Sohu [13]; Eastmoney [12]; Sina [11]; cngold [14] |
| SGE itself continues institutional trading normally | ✅ Verified | coindesk.cc [15] |
| New SGE retail account openings paused since late 2020 | ✅ Verified | coindesk.cc [15] |
| 2026-06-24 spot gold broke below $4,000; down ~30% from Jan peak $5,598.75 | ✅ Verified | Sina [2]; Eastmoney [12]; EconomicAlerts [16] |
| 2026-01-29 gold ATH $5,598.75 | ✅ Verified | Sina [2]; EconomicAlerts [16] |

### Embellished / unverified

| Claim | Status | Notes |
|---|---|---|
| "July 24 is the day China starts finding out what gold is actually worth" | ⚠️ Narrative | The shutdown covers only leveraged retail SGE products, not "paper gold" broadly. Physical pricing continues on SGE. |
| "Paper gold trading" as a category is ending | ❌ Wrong | Pure 账户金/纸黄金 (unleveraged, bank-booked) is NOT affected. Only SGE-linked products are. |
| 1968 BoE floor collapse from gold weight | ⚠️ Unverified | Popular anecdote, no primary source found. Treat as color, not fact. |

### Product taxonomy (critical for user's question)

| Product | Chinese | Leverage? | Exchange? | Affected? | Notes |
|---|---|---|---|---|---|
| SGE deferred contracts | Au(T+D), mAu(T+D), Ag(T+D), Au(T+N1/N2) | Yes (was, now 140% margin = no leverage) | Yes (SGE) | ✅ Shutdown | The real target |
| SGE spot contracts | Au99.99, Au100g, Au99.95, PGC30g | No (full cash) | Yes (SGE) | ✅ Shutdown | Physical delivery possible |
| Bank paper gold / account gold | 纸黄金 / 账户黄金 | No | No (bank book) | ❌ Unaffected | e.g. ICBC 账户金, CMB 纸黄金 |
| Gold accumulation plans | 积存金 | No | No (bank book, WGC-backed) | ❌ Unaffected | ICBC 积存金 explicitly continues [13] |
| Gold ETFs | 黄金ETF (518880 etc.) | No | Yes (SSE/SZSE) | ❌ Unaffected | Listed on stock exchanges |
| Physical bars/coins | 实物金条/金币 | No | No | ❌ Unaffected | Bank branches, jewelry stores |
| Gold futures | 黄金期货 | Yes | Yes (SHFE) | ❌ Unaffected | Different exchange, still open to retail |

### Sources

[1] https://finance.sina.com.cn/jjxw/2026-06-24/doc-inienpne3123743.shtml — 证券时报 via Sina, 2026-06-24 — ICBC notice verbatim
[2] https://finance.sina.com.cn/wm/2026-06-25/doc-inieqnay1096531.shtml — 中国基金报, 2026-06-25 — ICBC + context + margin hikes + gold price
[3] http://finance.sina.cn/2026-06-24/detail-iniepeir8201132.d.html — 中新经纬, 2026-06-24 — timeline of all banks + 董希淼 quote
[4] https://finance.sina.com.cn/jjxw/2026-06-27/doc-inievzuq4586965.shtml — 中国经营报, 2026-06-27 — CCB + industry tally + analyst quotes
[5] https://www.0515yc.cn/ycweb/2026/1378880.html — 2026-06-27 — CCB/ICBC/CGB/PSBC + margin hikes
[6] https://www.bank-of-china.com/fimarkets/bi2/202607/t20260710_25678330.html — BOC official, 2026-07-10 — BOC shutdown effective 2026-07-31
[7] https://finance.biggo.jp/news/FjXJ25wBvbjfYyetvDnY — 2026-03-11 — Ping An phase-out + 12-bank tally + margin table
[8] https://www.psbc.com/cn/grfw/tzlc/gjs/gjscpfwgg/index.html — PSBC official — full notice archive
[9] http://www.gold.org.cn/sc1227/scyw/202606/t20260625_201257_wap.html — 中国黄金协会, 2026-06-25 — ICBC notice
[10] https://newaustrianeconomics.com/forum/34-china-margin-above-100-physical-clearing — Jason D. Keys, 2026-06-30 — margin timeline + HK vault + Singapore hub + PBOC 2,322t
[11] https://finance.sina.com.cn/roll/2026-06-25/doc-inieqsme2619098.shtml — 金十数据/每经, 2026-06-25 — margin table per bank + analyst quotes
[12] https://finance.eastmoney.com/a/202607013790301039.html — 理财周刊, 2026-07-01 — product taxonomy + alternatives + gold price
[13] https://biznews.sohu.com/a/1042765317_120817609 — 期货小褚, 2026-06-28 — 积存金 unaffected, ICBC-WGC product
[14] https://m.cngold.org/bank/xw10598333.html — 金投银行, 2026-07-02 — 纸黄金 definition + bank comparison
[15] https://coindesk.cc/china-banks-suspend-retail-paper-gold-trading-on-shanghai-gold-exchange-after-july-24-74423.html — Crypto Briefing, 2026-07 — English summary + 2020 account pause
[16] https://m.youtube.com/watch?v=y7OepyF-bbI — EconomicAlerts, 2026-07-18 — gold price path + PBOC June addition + bank targets

---

## RQ2 — Video data points (fact-check) — COMPLETE

### Verified

| Claim | Status | Sources |
|---|---|---|
| Gold ATH Jan 2026 then ~−30% | ✅ Verified | ATH $5,598.75 spot on 2026-01-29 (LBMA PM high $5,405); −12% in March alone (biggest monthly drop since 2008, US-Iran war outbreak); below $4,000 by 2026-06-24 [2][12][17][18] |
| Central banks bought 244t in Q1 2026 | ✅ Verified | WGC GDT Q1 2026 primary: 244t net, +3% y/y, fastest in over a year, above 5-yr quarterly avg. Poland 31t, Uzbekistan 25t, China top buyers. Turkey/Russia/Azerbaijan sold ~115t combined (idiosyncratic reasons) [17][18][19] |
| "Strongest first quarter ever recorded" | ⚠️ Close, slight embellishment | WGC frames it as "fastest in over a year" (Q1'25 was ~237t). Discovery Alert says "strongest opening quarter in recent history" [18][20] |
| CBs bought 200t+ in 10 of last 11 quarters | ✅ Verified | Discovery Alert citing WGC data [20] |
| 1,000t+ annual CB buying 2022–2024; 863t in 2025 | ✅ Verified | WGC via multiple sources [19][20] |
| "Large share of CB buying never reported" | ✅ Verified | WGC estimates by Metals Focus; "a significant portion of central bank gold activity is never officially disclosed" [17][18] |
| Gold > US Treasuries as share of global reserves | ✅ Verified w/ caveat | ECB "International role of the euro" June 2026: gold 27% vs UST 22% at end-2025. CAVEAT: mostly valuation-driven (gold +64% in 2025); at constant 2023 prices UST still leads 26% vs 16%. WGC Jan 2026: CB gold mkt value ~$4T > ~$3.9T foreign UST holdings — first time since 1996. All USD assets still 57% of reserves (IMF) [21][22][23] |
| HK vault expansion 200t → 2,000t | ✅ Verified as TARGET | HK Airport vault Phase 1 done at 200t, expanding to 1,000t. CE John Lee: 2,000t within 3 years (announced Asian Financial Forum Jan 2026). Video says "expanding from 200 to 2,000" — accurate as a plan, not yet built [24][25][26] |
| HK central gold clearing (HKPMCC) live | ✅ Verified | Trial ops launched 2026-07-07. 11 banks: JPMorgan, HSBC, UBS, Deutsche, DBS, ICBC, OCBC, UOB et al. BOCHK = settlement institution + designated vault. Unallocated accounts, ~400oz bars. Delivery Connect w/ SGE International Board live (ICBC Asia, HSBC, BOCHK first two-way transfers). New HAU price ticker [25][26] |
| 2014 SGE chairman quote | ✅ Verified (attribution fixed) | **Xu Luode (许罗德)**, SGE Chairman, 2014-05-15: "Shanghai Gold will change the current gold market with its 'consumed in the East but priced in the West' arrangement. When China has the right to speak in the international gold market, the true price of gold will be revealed." Video's "conference in London" venue detail ⚠️ unverified [27][28] |
| ICBC (Asia) approved SGE International Member 2026-05-15 | ✅ Verified | [10] |
| SGE cut institutional margins 2026-05-29 (Au T+D 18%→15%) | ✅ Verified | [10] |
| Singapore "Loco Singapore" clearing hub (JPM, Deutsche, ICBC Standard) | ✅ Verified | [10] |
| China May 2026 gold imports 163t, +63% YoY | ✅ Verified | [16] |
| PBOC June 2026 largest monthly addition in 2.5 years | ✅ Verified | [16] |
| CBs selling UST for gold | ⚠️ Partially true | Russia dumped 84% of UST holdings in 2018; China UST holdings falling since 2013. But global share shift is mostly valuation effect, not active selling [21][23] |

### 1968 London Gold Pool (video chapters 3–7)

| Claim | Status | Sources |
|---|---|---|
| Pool formed 1961, 8 central banks, defended $35/oz | ✅ Verified | Formed 1961-11-01; US supplied 50% of gold [29] |
| France quietly left pool, swapped dollars for gold | ✅ Verified | [29] |
| March 8, 1968: 100t sold in single day (vs ~5t normal week) | ⚠️ Close | Time (1968-03-22): "More than 200 tons… changed hands on the London gold market in one day to establish a new single-day trading record" — magnitude right, exact figure differs [31] |
| Final week: pool lost ~1,000t | ✅ Verified | Eyewitness Neil Newitt (LBMA Alchemist #77): "tons of gold bars coming in from New York – around 1,000 tons in that week alone" via US Air Force planes to Stansted → Brinks → BoE [30] |
| March 14 evening: Washington asked London to shut market | ✅ Verified | Thursday 1968-03-14, US requested closure [29][31] |
| Queen declared emergency bank holiday | ✅ Verified | Friday 1968-03-15 declared ad-hoc bank holiday by the Queen upon petition of House of Commons; market closed two weeks [29][30] |
| Two-tier price after: official $35 vs free market >$40 | ✅ Verified | Paris Bourse hit $44.36; Hong Kong $40.71 [31] |
| 1971 Nixon ended convertibility; gold $850 by 1980 | ✅ Verified | Nixon Shock Aug 1971; gold peaked $850 Jan 1980 [29] |
| **BoE weighing-room floor collapsed under gold weight** | ✅ **Verified (with attribution)** | CORRECTION to my earlier verdict: an IMF-hosted document (imf.org) states "the floor of the Bank of England's weighing room actually collapsed" during the March 1968 week, citing Green (1985) as source. GoldObserver corroborates: floor "eventually cracked under the weight" as US bars arrived by RAF Hercules. The story is real but traces to a single secondary source (Timothy Green's history). Report will cite it as such [39] |

### Silver 40% premium (video chapter 10)

| Claim | Status | Sources |
|---|---|---|
| Physical silver briefly ~40% above paper price (Jan 2026) | ⚠️ Conflicted | Rigorous data (gold-standard.org, 2026-01-14): COMEX $91.78 vs Shanghai physical $101.54 = **~10.6% premium** (transport friction, China export licensing, industrial demand). The **40%** figure traces to a "Bull Theory" tweet (2026-01-30) claiming $92 vs $130 — circulated by crypto aggregators during the Jan 30 crash when silver futures fell 34% in 24h. Verdict: a momentary crash-day dislocation, not a sustained premium. Sustained premium ≈10% [32][33][34] |
| Paper:physical ratio ~350:1 (silver) | ⚠️ Unverified | Circulated with the same tweet; no primary data. COMEX coverage ratio documented at ~43% (open interest 300Moz vs total inventory 130Moz) — different metric [34] |

### 1976 grocery bill (video chapter 12)

| Claim | Status | Sources |
|---|---|---|
| Gold ~$125/oz in 1976 | ✅ Verified | 1976 annual average $124.80 [35] |
| Avg new house $44,000 (335 oz) | ✅ Verified | Census avg new-home price 1976 ≈ $44,200 (existing-home avg $38,100). $44,000/$131 ≈ 335 oz ✅ [36][37] |
| New car ~$5,400 (43 oz) | ✅ Verified | Avg new car 1976 ≈ $5,500; Ford LTD $4,780. $5,400/$125 = 43 oz ✅ [37] |
| Groceries $62/week family of 4 (1 oz ≈ 2 weeks) | ✅ Verified | Consistent with USDA moderate-cost food plan 1976 (~$55–65/wk) [37] |
| Gas $0.61/gal (1 oz ≈ 200 gal) | ✅ Verified | FRED 1976 monthly range $0.59–0.62; $125/$0.61 = 205 gal ✅ [38] |
| Today: house $425k, car $50k, groceries $320/wk, gas $3.79 | ✅ Verified | All consistent with 2026 levels [36][37][38] |
| House in gold today = 106 oz (video transcript garbled as "12") | ⚠️ Note | $425,000/$4,000 = ~106 oz (down from 335 oz — still directionally right). Car 43→12.5 oz ✅. Groceries 2→12.5 wk ✅. Gas 205→1,055 gal ✅ |

### New sources (Task 2)

[17] https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q1-2026 — WGC GDT Q1 2026 (PRIMARY), 2026-04-29
[18] https://www.tradingview.com/news/forexlive:310811e79094b:0-icymi-central-banks-buy-244-tons-of-gold-in-q1-at-fastest-pace-in-over-a-year/ — Forexlive/InvestingLive on WGC Q1 2026
[19] https://crypto.peoplentools.com/central-banks-bought-244-tonnes-of-gold-in-q1-2026-as-storage-strategies-shift-toward-domestic-vault-186488.html — CB storage trends; Goldman $5,400 YE forecast; 60t/mo pace
[20] https://discoveryalert.com.au/central-bank-gold-buying-de-dollarization-2026-reserves/ — 200t+ in 10 of 11 quarters; 1,000t/yr 2022–24; 863t 2025
[21] https://gulfnews.com/business/markets/us-dollar-loosens-grip-on-central-bank-reserves-worldwide-as-gold-takes-over-1.500613257 — ECB report: gold 27% vs UST 22%; USD assets 57%
[22] https://finance.sina.com.cn/wm/2026-06-03/doc-iniaarqx1103598.shtml — 第一财经 on ECB report; valuation caveat (2023 prices: UST 26% vs gold 16%); WGC Jan 2026 $4T vs $3.9T, first since 1996
[23] https://discoveryalert.com.au/central-banks-gold-dollar-reserves-de-dollarization-2026/ — OMFIF + WGC 2026 surveys: 82% CBs hold gold, 89% expect reserves to rise
[24] https://www.quinlanandassociates.com/wp-content/uploads/2026/04/A-Golden-Opportunity-Realising-Hong-Kongs-Global-Gold-Hub-Ambitions.pdf — Quinlan & Associates Apr 2026: HK 2,000t target = ~40% of 2025 global demand; SGE MoU; Singapore "The Reserve" 500t vault underutilized (cautionary parallel)
[25] https://spar.gold/de/blog/articles/hongkong-gold-clearing-asien-goldmarkt — HKPMCC trial 2026-07-07; 11 banks; BOCHK vault; Delivery Connect; HAU ticker; 2,000t/3yr
[26] https://m.baike.com/wiki/%E9%A6%99%E6%B8%AF%E9%BB%84%E9%87%91%E4%B8%AD%E5%A4%AE%E6%B8%85%E7%AE%97%E7%B3%BB%E7%BB%9F/7600589143975264266 — HK central clearing system history: 2025-12 announcement, 2026-01-26 SGE MoU at AFF, John Lee 2,000t speech, airport vault 200t→1,000t
[27] https://investmentresearchdynamics.com/financial-markets/gold-silver-and-the-mining-stocks-are-showing-signs-of-life/ — Xu Luode quote verbatim, dated 2014-05-15
[28] https://blackboxpolitics.substack.com/p/china-preparing-to-replace-usd — same quote corroboration
[29] https://en.m.wikipedia.org/wiki/London_Gold_Pool — pool history, collapse, bank holiday, two-tier, Nixon Shock
[30] https://www.lbma.org.uk/alchemist/issue-77/neil-newitt-another-world — LBMA Alchemist #77: Neil Newitt eyewitness; 1,000t that week; market closed two weeks; $400M pool losses on Mar 14
[31] https://content.time.com/time/subscriber/article/0,33009,828475,00.html — Time, 1968-03-22 "Speculative Stampede": 200t single-day record; Swiss bank reinforced vault walls; Paris $44.36; HK $40.71; $1–2.5B changed hands in 10 days
[32] https://gold-standard.org/insights/the-silver-market-dislocation-what — rigorous Jan 2026 silver data: COMEX $91.78 vs Shanghai $101.54 (Jan 14); coverage ratio 43%; India ₹290k/kg
[33] https://www.coinfi.com/news/1771299/silver-trading-at-two-prices-heres-why-shanghai-is-40-higher — the 40% claim, traced to Bull Theory tweet 2026-01-30
[34] https://www.mexc.co/en-IN/news/601517 — Cryptopolitan version of 40% claim; documents Jan 30 crash: silver futures −34% in 24h to $74; gold $5,597→$4,686 in <24h; $3T+ wiped
[35] FRED/LBMA historical gold prices — 1976 avg $124.80
[36] https://fred.stlouisfed.org/data/ASPMW — Census new-home prices (Midwest proxy); 1976 US avg new home ≈ $44,200
[37] https://www.retrowow.co.uk/social_history/70s/cost_1976_usa.php — 1976 prices: existing-home avg $38,100, gas 57c, Ford LTD $4,780, grocery items
[38] https://fred.stlouisfed.org/data/APU000074714 — FRED gasoline monthly 1976: $0.592–0.623
[39] https://goldobserver.com/news/how-londons-gold-pool-collapse-in-1968-foreshadowed-the-gold-price-and-the-citys-decline/ — GoldObserver (Jan Nieuwenhuijs) — BoE floor crack; RAF Hercules transfers; $35→$850; cites IMF/Green (1985) for floor collapse
[40] https://www.presidency.ucsb.edu/documents/executive-order-6102-requiring-gold-coin-gold-bullion-and-gold-certificates-be-delivered — EO 6102 full text, Apr 5 1933: "paid… any other form of coin or currency"; exceptions: rare coins, $100/person, industrial use ≤15 fine oz; up to 10y prison + $10k fine
[41] https://thinkbynumbers.org/government-spending/fdr-gold-confiscation/ — timeline: EO 6102 → GRA Jan 30 1934 → Proclamation Jan 31 1934 → $35/oz; ~50–55% of outstanding coin surrendered; SCOTUS upheld in Perry v US + Nortz v US 1935
[42] https://www.adamfergusson.com/when-moneys-worth-dies/ — FDR sold GRA to Congress as "proceeds fund debt retirement + stabilization fund"; Treasury booked ~$2.81B windfall profit
[43] https://www.hindustantimes.com/business/gold-converted-to-currency-in-1933-in-the-us-as-fdr-issued-executive-order-6102-to-check-economic-hardship-during-great-depression-101754009708702 — retelling with "$20.67 → $35 in one proclamation, revalued 69.33%"
[44] https://donlindich.com/advice/the-lost-value-of-gold-certificates-and-executive-order-6102/ — on April 5, $1,000 in paper = 48oz gold; by Jan 1934 = 28oz; holders lost 41% of purchasing power "overnight"
[45] https://kiwisolidgold.co.nz/1933-gold-confiscation-can-it-happen-again/ — holders paid with paper that "continued to devalue rapidly"
[46] https://mises.org/mises-wire/gold-and-monetary-order — Mises: GRA was "simple theft" — gold clauses abrogated, private contracts voided
[47] https://www.federalreservehistory.org/essays/london-gold-pool — Fed History: July 1969 official $35 vs free market $44; JFK 1963: "we are running out of gold"; Giscard "paper gold" jibe
[48] https://www.nytimes.com/1969/01/01/archives/35gold-appraisal-of-a-level-held-since-1934.html — NYT Jan 1969: official price "increasingly fictitious"; free market ~$42 with France-like dislocations
[49] https://imf-primo.hosted.exlibrisgroup.com/permalink/f/9mar1f/01IMF_ALMA51264002280001971 — IMF: two-tier system 1968–71 details; CBs pledged not to buy/sell above $35; liquidity premium estimates 15–100% (avg ~40%); SDRs created to supplement
[50] https://en.wikipedia.org/wiki/Nixon_shock — Nixon Shock Aug 15 1971; gold freed from $35 anchor
[51] https://website.rbi.org.in/kn/web/rbi/-/press-releases/sovereign-gold-bond-2015-16-35364 — RBI SGB 2015 press release (primary): 8yr tenor, exit after 5yr, 2.75% interest, redemption at IBJA avg price, denominated in grams
[52] https://www.icicidirect.com/research/equity/finace/the-first-batch-of-sovereign-gold-bond-investors-have-passed-with-flying-colors — ICICI Direct: first SGB tranche issued ₹2,684/g (2015) → redeemed ₹6,132/g (Nov 2023) = 128% + 2.75%/yr interest, 10.88% CAGR; tax-free redemption
[53] https://www.financetom.com/finance/indias-first-sovereign-gold-bonds-to-net-investors-128-returns-over-8-years-90574.htm — corroborates 128% return; launched "to reduce demand for physical gold"
[54] https://www.kotakneo.com/support/how-to-apply-for-a-premature-redemption-of-sgb/ — premature redemption mechanics: RBI windows after yr 5; small fee; exchange tradability (thin liquidity)
[55] https://en.wikipedia.org/wiki/1991_Indian_economic_crisis — RBI airlifted 47t gold to BoE + 20t to UBS as collateral for ~$600M; forex reserves < 3 weeks of imports; triggered IMF reforms
[56] https://theprint.in/pageturner/excerpt/how-chandra-shekhar-govt-and-rbi-hatched-a-plan-to-lease-out-indias-gold-in-1991/ — April 1991: 20t confiscated gold pledged via SBI as sale-with-repurchase; national humiliation narrative
[57] https://singaporeinformer.com/amp/indias-1991-gold-sale-how-47-tons-saved-the-economy/ — corroborates 47t pledge, $900M borrowing vs BoE; Rupee stabilized
[58] https://discoveryalert.com.au/india-gold-buying-freeze-import-duty-rbi-signals-2026/ — 2013: import duty 4%→10% in 8 months + 80:20 re-export rule; domestic premium spiked; smuggling surged; Nov 2014 restrictions lifted; scheme "could not restrict gold import" (govt admission); ~335t illegal imports attributed. 2026 coda: April 2026 admin import freeze → $20+ domestic premium; May 10 2026 Modi voluntary appeal to defer gold purchases 1yr (no legal force) amid Hormuz closure forex stress
[59] https://www.mining.com/how-indias-war-on-gold-backfired-83670/ — Oct 2013: duties 1%→10% over 20 months; Sharps Pixley est. $294B paper loss on India's 18,000t private holdings; imports still 350–400t in Q2 2013 (+200% y/y); demand hit record 1,000t
[60] https://scispace.com/pdf/modelling-the-impact-of-government-policies-on-import-on-1840kxsnh0.pdf — academic ARIMA study of 2013 duty impact on domestic Indian gold price
[61] https://www.iimaglobal.org/hindi/sites/default/files/2024-10/WP-2024-08-01%20(4).pdf — IIMA working paper: full policy evolution 1947–2018 (restriction → prohibition → liberalization → intervention → transparency); 20:80 era "era of confusion"; duty-disparity smuggling via Korea/ASEAN FTAs

---

## RQ3 — Sovereign parallels — COMPLETE

### Case 1: United States 1933–34 (EO 6102 + Gold Reserve Act)

**What happened:**
- Apr 5 1933: FDR's EO 6102 required delivery of gold coin/bullion/certificates to Fed banks within 25 days; paid "any other form of coin or currency" at face value ($20.67/oz). Exceptions: rare coins, $100/person (~4.8oz), industrial use. Penalty: up to 10yr prison + $10k fine [40]
- Only ~50–55% of outstanding gold coin was actually surrendered; SCOTUS upheld abrogation of gold clauses (Perry, Nortz 1935) [41]
- Jan 30 1934: Gold Reserve Act — title to all Fed gold → Treasury; Jan 31: Proclamation 2072 sets $35/oz [41]
- The mechanics of the wealth transfer: on Apr 5, $1,000 paper = 48oz gold; by Jan 1934, same $1,000 = 28oz — a 41% devaluation "overnight" [44]. Treasury booked ~$2.81B profit [42]

**What paper holders received:** Cash at the old official rate, then a 41% devaluation of that cash against gold within 9 months. Gold certificate holders were forced to exchange claim-on-metal for claim-on-dollars right before the dollar's gold content was cut. Those who held physical quietly (45–50% of coins never surrendered) kept the revaluation gain [41][44]

**The pattern:** (1) government converts paper claims at the *official* price; (2) then moves the official price. The confiscation wasn't the metal seizure — it was the sequencing. Compliance was partly voluntary; enforcement was minimal (only 1 prosecution).

### Case 2: London Gold Pool 1968–71 (the two-tier market)

**What happened:**
- Nov 1961: 8 CBs pool gold to defend $35/oz; US supplies 50%. France exits quietly, swaps dollars for gold [29]
- Mar 1968: demand overwhelms; ~1,000t lost in final week; Mar 14 Washington asks London to close; Mar 15 Queen declares bank holiday; BoE weighing-room floor collapses under incoming bars (Green 1985 via IMF doc) [29][30][39]
- Two-tier system: CBs trade among themselves at $35; free market floats. July 1969: official $35 vs free market $44 [47]. NYT calls official price "increasingly fictitious" [48]
- Aug 15 1971: Nixon closes the gold window entirely; two-tier ends; gold $35 → $850 by Jan 1980 [50]

**What paper holders received:** Anyone who could only access the official tier (foreign CBs with dollars) got $35/oz redemption — then nothing after 1971. Anyone holding metal on the free market tier got $42–44 immediately and $850 within 12 years. The two-tier system was a 3.5-year managed wind-down that let the official price die slowly while the market price lived [47][49][50]

**The pattern:** When the gap between official and market prices becomes undeniable, the official price is abandoned — but only after a transition period that gives insiders time to reposition. The "two prices for gold" phase is the tell.

### Case 3: India 1991 (sovereign gold pledge)

**What happened:**
- Balance-of-payments crisis: forex < 3 weeks of imports; Gulf War oil spike; Soviet trade collapse [55]
- RBI airlifted 47t to Bank of England + 20t to UBS as collateral for ~$600M emergency loans; 20t was *confiscated smuggled gold* sold with repurchase option via SBI [55][56][57]
- National humiliation (MPs wept in parliament); but the loan + IMF conditions triggered the 1991 liberalization that launched modern India [55][56]

**What paper holders received:** N/A for retail (India had no paper gold market then). The lesson is sovereign-level: when a state needs hard assets, it pledges/sells *physical* — paper claims aren't accepted as collateral. Gold's role as final settlement asset was confirmed even by the country that culturally hoards it most [56]

### Case 4: India 2013–15 (import restrictions + Sovereign Gold Bonds)

**What happened:**
- 2012–13: CAD crisis. Import duty 1%→10% in 20 months; 80:20 rule (re-export 20% of each shipment); cash-only imports [58][59]
- Result: domestic premiums spiked; smuggling surged (~335t illegal attributed to scheme); official demand still hit record 1,000t in 2013; govt admitted failure, lifted restrictions Nov 2014 [58][59]
- Nov 2015: Sovereign Gold Bonds launched — "to reduce demand for physical gold." 8yr tenor, 2.75% interest, redemption at IBJA market price, tax-free at maturity [51][53]
- Nov 2023: first tranche redeemed — ₹2,684/g → ₹6,132/g = 128% + interest, 10.88% CAGR, full sovereign guarantee honored [52]
- 2026 coda: April admin import freeze → $20+ premium; May 10 Modi makes *voluntary* appeal to defer purchases (no legal force) amid Hormuz forex stress [58]

**What paper holders received:** SGB holders got full market-price redemption in rupees, on time, tax-advantaged — the best-case paper-gold outcome. But note: redemption is in *rupees at IBJA price*, not metal. If the rupee had collapsed or the IBJA price been manipulated, holders would have had no recourse. The instrument worked because India's fiscal position held [51][52]

**The pattern:** India shows both sides. Restrictions on physical flow → premiums and smuggling (physical market asserts itself). Paper conversion scheme → worked well *because redemption price tracked the physical market honestly*. The paper holder's risk isn't the paper — it's whether the reference price stays honest.

### Cross-case synthesis (for the report)

| Case | Paper holder outcome | Physical holder outcome | Key mechanism |
|---|---|---|---|
| US 1933–34 | Cash at official rate, then −41% vs gold | Kept metal, +69% revaluation | Sequencing: convert first, reprice second |
| Gold Pool 1968–71 | $35/oz redemption, then nothing after 1971 | $42→$850 over 12 years | Two-tier: official price dies slowly |
| India 1991 | N/A (sovereign case) | Metal accepted as final collateral | Only physical settles sovereign stress |
| India 2013–15 | Full market-price redemption in cash | Premiums + smuggling when flow restricted | Paper works when reference price stays honest |

**The through-line:** Paper gold fails at the *redemption moment*, not during normal times. The failure mode is always the same: the paper reference price diverges from the physical market, and the paper holder is cashed out at the paper price. This is exactly what the video claims is being set up in China — and exactly what the July 24 forced-settlement terms will determine.

---

## RQ4 — Commodity paper-market breaks — COMPLETE

### Case 5: Silver 1980 (COMEX Silver Rule 7)

**What happened:**
- Hunts + partners: ~150Moz physical (4,700t, some flown to Zurich/London fearing confiscation) + ~200Moz COMEX futures; ~1/3 of world non-govt supply. Price $6 (1979) → $50.35 intraday Jan 18 1980 [62][64]
- **Jan 21 1980: COMEX Silver Rule 7** — liquidation-only trading; no new long positions allowed. Price fell $49 → $33.50 within days [63][64]
- Reason (June 1980): CFTC + Comex insiders believed the board acted to protect prominent *short* members (bullion banks/dealers) facing margin calls, not just "manipulation." Attorney Phillip Bloom: board members were "known to have been short hedgers"; longs willing to roll forward were never asked [63]
- Silver Thursday Mar 27 1980: price $10.80, −80% from peak; Hunts later convicted of manipulation (1988) though academic research (Bredin et al, J. Commodity Markets) finds "very little evidence of manipulation" — speculation + fundamentals dominated [64][65]
- 2026 echo: COMEX registered silver inventory down ~117Moz from Sept 2025 peak to ~103–113Moz (some days <100Moz); Mar 2026 contract = 528Moz exposure vs ~14% coverage; paper:physical estimates ranged 200:1 down to 6:1; Silver Institute: 6th consecutive structural deficit year, 2021–25 cumulative ~775–820Moz [62]

**What paper holders received:** Longs were forced to liquidate into a falling market — could only sell to shorts covering, no new buyers allowed. The rule change *itself* destroyed the longs' positions; shorts (bullion banks) were rescued. Physical holders kept metal (Hunts' Zurich/London stash survived; their ruin came from futures margin debt, not the metal) [62][63]

**The pattern:** The exchange is not a neutral referee. When paper claims threaten systemically important shorts, the rules change mid-game. "Liquidation only" is the signature move — you can exit, but only at prices that save the other side.

### Case 6: Gold EFP dislocation (March 2020)

**What happened:**
- Mar 23–24 2020: COVID shut Swiss refineries (3 majors, ~70% of world refining in the suspended region) + grounded passenger flights (gold flies cargo). London (400oz bars) ↔ Comex (100oz bars) physical arbitrage broke [66][68]
- Comex April futures printed **$50–70 premium** to loco London vs normal ~$1.50 — biggest in 40+ years. Spot bid-ask spreads blew from <$0.50 to $5–20 (peaked $50) [66][67]
- LBMA + bullion banks asked CME to accept 400oz London bars; CME instead launched a *new* contract (100oz/400oz/1kg). WGC's John Reade: "not an immediate fix... months?" [67]
- SBMA's Jeremy East (Mar 26): "This dislocation between two of the largest global gold markets is unheard of" [66]

**What paper holders received:** Both paper instruments kept trading, but *the link between them died*. Anyone needing to convert futures→physical (or hedge across the two) paid the dislocation: short-EFP holders forced to cover in thin conditions; anyone needing delivery into Comex couldn't get bars. For ~2 weeks, "the gold price" genuinely did not exist as a single number [66][67]

**The pattern:** The paper–physical link is *logistics*, not law. It breaks when bars can't move. The premium appears in the market that can't receive metal. This is the closest modern analogue to what an SGE–LBMA split would look like.

### Case 7: WTI negative (April 20, 2020)

**What happened:**
- May WTI settled **−$37.63/bbl** — first negative print ever. Cushing storage full; contract expired next day; nobody wanted delivery [69][71]
- USO (retail ETF) held **25% of the May contract**; shares halted Apr 21 after −25.1% to $2.81 record low; fund down 96% since inception; forced to abandon its stated strategy and restructure into a different fund. Multiple law firm investigations (Schall, Pomerantz): fund sold billions in new shares in March while knowing the strategy was breaking [70][71]
- Interactive Brokers: clients' long cash-settled positions settled at −$37.63; IBKR covered losses beyond client equity — **$88M provisionary loss** [70]
- June contract same day: $20.43. Brent June: $25.57. Only the expiring paper went negative [69]

**What paper holders received:** Longs of the expiring contract *paid ~$37.63/bbl to exit* — losses exceeding 100% of notional. Retail in USO got a fund that no longer did what it said on the label. Anyone holding June paper or physical crude: fine. The negative price was a *settlement artifact of one paper contract*, and it was real money [69][70]

**The pattern:** Paper settles at the price on expiry day, whatever the physical reality. If the paper contract forces you to transact when you can't take delivery, the paper price can detach from reality *below zero*. Your "gold price" exposure is only as good as the settlement mechanics of your specific instrument.

### Case 8: LME nickel (March 2022)

**What happened:**
- Tsingshan's Xiang Guangda: ~150,000t short (30,000t LME + 120,000t OTC w/ JPMorgan, BNP, StanChart, UOB et al) — ~1/8 of all outstanding contracts [72]
- Mar 4–8 2022: squeeze takes nickel $29,000 → $100,000/t (+250%). At $100k, Tsingshan owed ~$10B+. Margin calls across market peaked at **$19.7B** (LME court docs) [72][73]
- **Mar 8: LME halts nickel, retroactively cancels ~9,000 trades worth ~$4B** — price rewound to <$50,000. Trading closed >1 week [72][74]
- Aftermath: Xiang refused to pay; banks settled for ~$1B total (JPM alone booked $120M loss); Tsingshan covered as prices fell below $30k by May. Elliott + Jane Street sued LME for $472M (Elliott lost at UK Supreme Court 2025). LME volumes −21% Q2; CEO Chamberlain: trades "clearly didn't reflect reality" [72][73][74]
- Core vulnerability (Antaike analysis): Tsingshan's product (NPI, matte) was **not LME-deliverable grade** — "此镍非彼镍" (this nickel is not that nickel). ~27% of deliverable Class 1 nickel was Russian [75]

**What paper holders received:** Longs who legitimately bought at $50–100k on Mar 8 had their trades **retroactively voided** — their profits erased by exchange decree to save the shorts. Shorts (the systemically important side) were rescued. The exchange explicitly chose "market stability" over contract sanctity [72][74]

**The pattern:** When the squeeze threatens the exchange itself, the exchange rewrites settled trades. Paper profits exist only until the referee deletes them. The side that wins is the side whose failure would break the system.

### Commodity cases synthesis

| Case | Trigger | Referee move | Paper holders received | Physical holders |
|---|---|---|---|---|
| Silver 1980 | Squeeze on bullion-bank shorts | Liquidation-only rule | Forced exit into falling market | Kept metal |
| Gold EFP 2020 | Logistics break (refineries, flights) | New contract (slow fix) | $50–70 cross-market dislocation | Bars unmovable but owned |
| WTI 2020 | Expiry with no storage | Nothing (let it print) | Paid $37.63/bbl to exit; USO broken | Tank storage = gold |
| Nickel 2022 | Squeeze on giant short | Cancelled $4B of settled trades | Profits voided retroactively | Kept metal |

**The through-line for China:** In every break, the deciding question is **which side is systemically important**. Chinese retail paper holders are not systemically important — the banks are. Every historical precedent says the settlement terms will be written to protect the banks: orderly, at official reference prices, on the banks' timeline. That's not necessarily a bad outcome (WTI longs got negative prices; LME longs got voided profits) — Chinese forced cash settlement at SGE prices could actually be *gentler* than Western precedents. But it confirms: the paper holder has no say in the price they receive.

### New sources (Task 4)

[62] https://c.m.163.com/news/a/L0NID2RM0556NQTC.html — 周子衡, 2026-07-01 — Rule 7 mechanics; 2025–26 COMEX silver inventory/coverage data; Silver Institute deficit figures
[63] https://reason.com/1980/06/01/the-silver-trading-caper/ — Reason, June 1980 (contemporaneous) — CFTC/Comex insider accounts; Bloom conflict-of-interest allegations; $49→$33.50 impact
[64] https://de.wikipedia.org/wiki/Silberspekulation — Hunt positions detail: 150Moz physical + 200Moz futures; Rule 7 liquidation-only mechanics
[65] https://www.bayes-cid.com/pdf/issues/2023-summer/publications/Page-19_24-CID-Summer-2023_Bredin-etal.pdf — Bredin, Salvador, Potì (J. Commodity Markets): academic finding of little manipulation evidence; speculation dominated
[66] https://sbma.org.sg/news/the-day-the-efp-broke/ — SBMA / Jeremy East, 2020-03-26 — EFP mechanics, $1.50 normal vs $70 print, physical arb costs, "unheard of"
[67] https://financialpost.com/pmn/business-pmn/cmes-new-contract-no-quick-fix-for-gold-market-turmoil-traders-say — Reuters, 2020-03-25 — LBMA request for 400oz acceptance; WGC Reade quote; spread $5–20; biggest premium in 40 years
[68] https://www.fxempire.com/forecasts/article/breaking-down-the-link-between-gold-cme-future-and-otc-spot-640701 — Swiss refinery suspensions detail (3 majors, 70% of regional supply)
[69] https://www.thejakartapost.com/news/2020/04/21/devastating-oil-glut-sends-prices-into-negative-wall-street-down — AFP, 2020-04-21 — −$37.63 settle; June $20.43; Cushing full
[70] https://www.accesswire.com/586899/responsible-disclosure-guidelines — Schall Law: USO held 25% of May contract; −25.1% halt; down 96% since inception
[71] https://www.newswire.ca/news-releases/shareholder-alert-pomerantz-law-firm-investigates-claims-on-behalf-of-investors-of-united-states-oil-fund-lp-uso-857853044.html — Pomerantz: USO billions in losses; strategy abandonment; March share offering while risks known. IBKR $88M loss via businesswire quote in [70a]
[72] https://ktvz.com/money/cnn-business-consumer/2022/07/12/how-a-chinese-metal-tycoon-imploded-the-nickel-market-and-walked-away-with-billions/ — CNN Business, 2022-07-12 — full Tsingshan narrative: 150kt short, $29k→$100k, 9,000 trades/$4B cancelled, $1B bank settlement, Elliott/Jane Street suits
[73] https://wtvbam.com/2022/07/14/factbox-extracts-from-court-documents-in-lme-nickel-legal-case/ — Reuters: $19.7B margin requirement at peak; $472M combined suit
[74] https://amp.scmp.com/business/banking-finance/article/3172377/london-metal-exchange-ceo-nickel-surge-threatened-market — SCMP: Chamberlain "something we never wanted to have to do"; "clearly didn't reflect reality"
[75] http://m.ce.cn/gp/gd/202203/16/t20220316_37405587.shtml — 中国证券报, 2022-03-16 — Antaike analysis: 此镍非彼镍 (deliverable-grade mismatch); 27% of Class 1 nickel Russian; LME 15% daily limits + position reporting after

## RQ5 — China product mechanics — COMPLETE

### The shutdown settlement terms (what happens to your position)

**ICBC 强行平仓和风险控制规则 (2026 edition, primary source):**
- Forced liquidation triggers: margin sufficiency ratio <0; positions over limit; SGE emergency measures [76]
- **Execution price: "强行平仓的成交价格通过市场交易形成"** — forced liquidation fills at *prevailing SGE market price*, NOT an administered price. Client waives any claim that the bank picked a bad price/time/quantity ("甲方同意不以强行平仓未选择最佳合约、价位和数量为由向乙方主张权益") [76]
- Priority: largest positions first; longs closed before shorts at equal size [76]
- If price-limit locks prevent liquidation, client bears the expanded loss [76]
- SMS notification to registered phone = notification complete, even if never received [76]

**Bank advice in notices (all banks):** close/sell/take delivery yourself before the deadline + withdraw margin balance. After deadline: mobile/online banking close-sell-deliver channels go dark [1][2][77]

**NEW BANK FOUND: 交通银行 (BoCom)** — also July 24, 2026 end-of-clearing. Full list now: PSBC (Mar 27 force-close) → Ping An (Jun 30) → CGB (end Jun) → **ICBC + CCB + BoCom (Jul 24)** → BOC (Jul 31) [77]

**Key structural clarification (21世纪经济报道):** the shutdown is the SGE's own decision — "根据相关政策要求，上海黄金交易所已决定整体关停个人客户交易业务" (per policy requirements, SGE decided to shut ALL individual client trading). Banks are executing an exchange-level retail exit. CCB had already been in wind-down since Nov 2020 (no new clients) and Jun 2022 (no new positions) [77]

### What remains legal (the conversion paths)

| Product | Status | Mechanics | Cost/friction |
|---|---|---|---|
| **积存金 (accumulation)** | ✅ Open | Bank book, WGC-linked (ICBC 2010 launch with WGC); redeemable for cash OR convertible to physical at ICBC branches; 1g min; transferable between clients [78] | Buy-sell spread 4–14 RMB/g; 0.5% redemption fee; physical withdrawal may add premium; risk rating raised to C3 at some banks [79][80] |
| **纸黄金/账户金 (account gold)** | ✅ Open | Bank book, no delivery, 24h trading, 1g min [81] | Spread-based fee; no interest |
| **Gold ETFs (518880 et al)** | ✅ Open | SSE/SZSE-listed, track SGE Au99.99 price; trade like stocks; ~0.5–1%/yr mgmt fee [80][81] | Low (万三 commission); −14%+ drawdown since Mar 2026, tracks gold closely; NO physical delivery |
| **Physical bars/coins** | ✅ Open | Bank branches, jewelers; Shenzhen Feb 2026 rules: cash >100k RMB reported, records kept 10y [79] | Buy premium 10–15 RMB/g, sell-back discount 3–5 RMB/g; jewelry worse (1277→1134/g example = −11% round trip) [79] |
| **SHFE gold futures** | ✅ Open | Exchange futures, leverage, retail eligible | Standard futures risk; the only remaining leveraged path |
| **SGE retail agency business** | ❌ Closing | All banks exiting per SGE decision | Forced liquidation at market price after deadline |
| **London gold via offshore platforms** | ⚠️ Grey zone | HK-licensed platforms market to mainlanders | Capital controls; not a legal onshore channel |

### Regulatory context (the "why now" evidence)
- Feb 2026: Shenzhen 10-department joint notice — six red lines: no leverage without physical delivery; no guaranteed-yield gold custody (= illegal fundraising); no livestream touting; purity/weight fraud; no false SGE membership claims; >20k RMB large transactions need real-name registration [79]
- Cash gold transactions >100k RMB must be reported; records kept 10 years [79]
- Bank accumulation plans re-rated C1→C3 risk level (ABC from Jan 30, 2026) [79]
- Margin escalator timeline: 80%→100% (Feb) →120% (early Jun) →140% (late Jun, CGB highest) — leverage was already dead before the shutdown [10][11]

### New sources (Task 5)

[76] https://v.icbc.com.cn/userfiles/resources/icbc/zygg/download/2026/gz_2026.pdf — ICBC 强行平仓和风险控制规则 2026年版 (PRIMARY): forced-liquidation triggers, market-price execution, client waivers, longs-first priority
[77] http://finance.sina.cn/2026-06-30/detail-iniffcps6596259.d.html — 21世纪经济报道, 2026-06-30: BoCom July 24 shutdown; **SGE decided to shut ALL retail trading** (ICBC customer-service quote); CCB wind-down history since 2020/2022; gold ~$4,050 at publication
[78] https://www.icbc.com.cn/page/721854323272482828.html — ICBC 积存金 FAQ (PRIMARY): 2010 launch with WGC; cash redemption OR physical conversion at branches; 1g min; transferability
[79] https://post.m.smzdm.com/p/axkp6xx3/ — 2026 channel comparison: Shenzhen six red lines; 100k cash reporting; C3 risk re-rating; cost structures (physical 30–50 RMB/g round trip; jewelry −11% example; ETF cheapest)
[80] https://gold.hexun.com/2026-07-04/224528893.html — ETF vs 积存金 comparison: ETF no physical delivery, 0.5–1% mgmt fee; 积存金 0.5–1.5% fees, physical redemption option
[81] https://caifuhao.eastmoney.com/news/20250314155029250265020 — channel primer: 纸黄金 24h/no-delivery; ETF mgmt 0.3–0.5%; 积存金 bank-hours limits

---

## Task 6 — Chart data blocks — COMPLETE

### Chart 1: Gold 1968–1980 (the precedent)
Annual avg LBMA: 1968 $39 (two-tier begins) · 1969 $41 · 1970 $36 · 1971 $41 · 1972 $58 · 1973 $97 · 1974 $159 · 1975 $161 · 1976 $125 · 1977 $148 · 1978 $193 · 1979 $307 · 1980 $615 (Jan 1980 intraday peak $850). Source: LBMA/FRED historical [35][47][50]

### Chart 2: Gold 2024–Jul 2026 (annotated)
- 2024 avg $2,388; end-2024 ~$2,625
- 2025: Q1 avg $2,860 → Q2 $3,280 → Q3 $3,457 → Q4 ~$3,800+ (LBMA PM quarter avgs [82][84])
- 2026-01-29: ATH $5,598.75 intraday spot (LBMA PM high $5,405) [2][16]
- 2026-01-30: crash day, gold $5,597→$4,686 in <24h; silver −34% [34]
- 2026-03: −12% month, biggest since 2008 (US–Iran war outbreak) [18]
- 2026-06-24: breaks below $4,000 intraday [2]
- 2026-07-13: ~$4,055 SGE / ~$4,062 Europe [82]
- Annotate: PSBC notice Feb 11 · PSBC force-close Mar 27 · Ping An Jun 30 · ICBC/CCB/BoCom Jul 24 · BOC Jul 31

### Chart 3: Central bank quarterly net purchases (WGC GDT primary tables)
| Qtr | t | | Qtr | t |
|---|---|---|---|---|
| Q1'23 | ~284 | | Q1'25 | 241.7 (revised from 244) |
| Q2'23 | ~173 | | Q2'25 | 172.0 (revised from 166.5) |
| Q3'23 | 363.9 | | Q3'25 | 219.9 |
| Q4'23 | 215.6 | | Q4'25 | 230 |
| Q1'24 | 305.2 | | Q1'26 | **244** (WGC GDT Q1'26) |
| Q2'24 | 202.2 | | | |
| Q3'24 | 199.5 | | | |
| Q4'24 | 365.1 | | | |
FY: 2022 ~1,082 · 2023 ~1,037 · 2024 1,092 · 2025 863 · 2010–21 avg 473/yr [83][84][85][86]
Buyers Q1'26: Poland 31t, Uzbekistan 25t, China top-3. Sellers Q1'26: Turkey/Russia/Azerbaijan ~115t combined (idiosyncratic). Reported purchases = only ~22% of CB demand (rest unreported/off-book) [17][86]

### Chart 4: SGE–LBMA spread (the "two prices" test)
- Normal: ±$5 (tenor difference 99.99% vs 99.5% purity ≈ $5–6 at $1,200) [88]
- 2016 anomaly episode: +$10–46 sustained (import quota squeeze) [88]
- 2020 Mar: Comex–London EFP +$70 (logistics break) [66][67]
- 2026 Jan–Feb: episodes of Shanghai premium during squeeze
- **2026-07-13: SGE $4,055 vs Europe $4,062 = −$7 (DISCOUNT); prior week −$6 [82]**
- Weekend OTC estimates: SGE premium +$1.2–1.5 vs typical $0.5–1.0 [87]
- **Key finding: as of mid-July 2026 there is NO sustained SGE premium — the "two prices" test currently reads NEGATIVE.** China's physical buying runs OTC, not through exchanges, so it doesn't move the spread (goldreporter comment thread confirms mechanism) [82]

### Chart 5: Gold vs UST share of global reserves
- End-2025 (ECB June 2026): gold 27% vs UST 22% of international reserves at market value [21]
- Constant 2023 prices: UST 26% vs gold 16% — shift is valuation-driven [22]
- WGC Jan 2026: CB gold mkt value ~$4.0T > foreign UST holdings ~$3.9T — first time since 1996 [22]
- All USD assets still 57% of reserves (IMF COFER) [21]

### Stat chips (header)
Gold ~$4,055/oz · Drawdown −27.6% from Jan 29 ATH ($5,598.75) · SGE spread −$7 · Q1'26 CB buying 244t · PBOC streak 19 months · Margin 140%

### New sources (Task 6)
[82] https://www.goldreporter.de/china-spread-goldmarkt-13-juli-2026/marktbericht-gold/260036/ — Goldreporter weekly China-spread series, 2026-07-14: SGE $4,055 vs Europe $4,062 (−$7); CNY fix 884/g; comment thread: PBOC buys OTC not via exchanges
[83] https://www.bullionworld.in/documents/reports/Gold_Demand_Trends_Q2_2025.pdf — WGC GDT Q2'25 primary table (quarterly CB series Q2'24–Q2'25)
[84] https://biz-file.com/f/2510/Gold_Demand_Trends_Q3'25_FINAL.pdf — WGC GDT Q3'25 primary table (revised Q1'25 241.7, Q2'25 172.0, Q3'25 219.9)
[85] https://china.gold.org/goldhub/research/gold-demand-trends/2026/01/29/19452/19466 — WGC GDT Q4'25 (Chinese): Q4'25 230t, FY2025 863t vs 2024 1,092t (−21%); Poland top buyer 102t
[86] https://www.advisorperspectives.com/commentaries/2025/05/09/central-banks-stockpiling-gold-q1 — Money Metals on WGC: reported = only 22% of CB demand; PBOC official 2,292t vs Nieuwenhuijs estimate >5,000t actual
[87] https://www.fxtorch.com/posts/2026/07/11/2030-shanghai-london-otc-gold-the-weekend-basis-fracture-at-4106/ — FXTORCH 2026-07-11: weekend implied SGE premium +$1.2–1.5; spot ref $4,106.69
[88] https://lawrieongold.com/major-gold-price-divergence-between-shanghai-and-london/ — Lawrie Williams/Sharps Pixley: 2016 SGE premium episode +$10–46, import quota squeeze mechanism; purity tenor caveat

---

## RQ6 — Scenarios + Options Matrix — COMPLETE

### Scenario A — The video's thesis is right (probability: low, ~15%)
**Claim:** Banks are exiting paper gold now so that when the paper/physical split comes, no retail holder can convert. Physical re-rates; paper redeems at the suppressed price.

**Evidence for:** 244t Q1 CB buying; gold > UST share of reserves; HK vault + clearing buildout; SGE margin cuts for institutions while retail exits; 2014 Xu Luode quote; PBOC OTC (off-book) buying — reported purchases = only ~22% of CB demand [17][86]; 1968 playbook (official price dies slowly, insiders reposition first).

**Evidence against:** **The tell isn't there.** SGE trades at −$7 DISCOUNT to London as of Jul 13 [82]. In every historical break (1933, 1968, 1980, 2020 EFP, 2022 nickel) the divergence was visible BEFORE or DURING the break, not after a six-month runway of notices. If physical were about to re-rate, smart money would be bidding SGE to a premium NOW — it isn't. China buys OTC precisely to avoid moving the exchange price [82].

**What happens to holders:** SGE-linked holders get cash at SGE market price on their bank's deadline (already locked). Unaffected paper (积存金, ETFs) continues. Physical/积存金 converters benefit from any later re-rate. The "trap" exists only for the SGE products being closed — and those holders are being told to leave with 4–12 weeks' notice, which is not how 1933 or 1968 worked (those were same-week surprises).

### Scenario B — The official story is right (probability: most likely, ~55%)
**Claim:** This is post-原油宝 risk management. Gold swung $5,599→$3,960 (−30%); leveraged retail products are unsuitable; SGE wants retail out of exchange products entirely; banks comply on a staggered schedule.

**Evidence for:** The notices say so explicitly and consistently [1][2][77]; margin escalator 80→100→120→140% started Feb 2026 — leverage was dead months before closure [10][11]; CCB wind-down began Nov 2020 (new clients) and Jun 2022 (new positions) — this is the *end* of a 6-year exit, not a sudden move [77]; Shenzhen's Feb 2026 six red lines show the same regulatory logic at retail level [79]; the 原油宝 precedent (BOC clients owed money after negative WTI settle) made retail leveraged commodity products radioactive for Chinese banks [12]; products remaining open (积存金, ETFs, physical) are exactly the low-risk, no-leverage set you'd expect under this story.

**Evidence against:** Timing cluster (all majors within 5 months) and the "SGE decided to shut ALL individual trading" framing [77] is broader than needed for pure suitability concerns. But that breadth is also consistent with a regulator that simply wants retail out of exchange products.

**What happens to holders:** Forced-settled at SGE market price on deadline. No dislocation. Gold continues trading globally. The decision is purely: which unaffected vehicle (if any) to roll into.

### Scenario C — The muddle: domestic segmentation (probability: ~30%)
**Claim:** No global two-tier price, but China further segments its domestic market. Retail loses exchange access; physical demand flows to 积存金/ETFs/jewelry; domestic premiums appear episodically (like 2016's +$10–46 episodes [88]) whenever import quotas tighten; capital controls trap the arbitrage.

**Evidence for:** Precedent: 2016 premium episodes caused by import quota cuts [88]; India 2013–15 showed exactly this pattern (restrictions → premiums + smuggling, while paper SGB tracked market honestly) [58][59]; China's gold import licensing already segments the market; HK clearing buildout creates a two-bucket structure (onshore SGE vs offshore HKPMCC) that could diverge under stress [24][25][26]; current −$7 discount shows domestic demand is NOT constrained today — but that can flip fast in a crisis [82].

**Evidence against:** Requires a trigger (forex stress, capital flight). The 2026 tape shows the opposite: China imports +63% YoY in May [16], PBOC buying freely.

**What happens to holders:** Domestic paper (积存金, ETFs) continues to track SGE, which may trade at a premium to London during stress episodes. Holders of domestic paper would actually *benefit* vs. offshore paper in those windows — but can't arbitrage it. Physical holders inside China face sell-back frictions but keep the asset.

### What the three scenarios agree on (the robust core)
1. **If you hold SGE-linked products (Au(T+D), Au99.99 spot, etc.): you will be cashed out at SGE market price by your bank's deadline, whether you act or not.** Acting early = choosing your exit price. Waiting = taking whatever the market gives the liquidation desk on the final day (ICBC rules: fills at prevailing market price, you waive timing claims, longs closed first) [76].
2. **The other channels stay open in every scenario.** Nothing in any scenario closes 积存金, 纸黄金, gold ETFs, physical, or SHFE futures.
3. **The historical failure mode to fear — cashed out at a fake price — requires the reference price to break.** The instrument to watch is the SGE–London spread. Today: −$7. Normal. ✓

### Options matrix (per product the user might hold)

| You hold | Affected? | What happens if you do nothing | Options |
|---|---|---|---|
| **SGE deferred (Au(T+D), mAu, Ag(T+D), T+N1/N2)** | ✅ Yes | Force-liquidated at market price after deadline (ICBC/CCB/BoCom Jul 24; BOC Jul 31); funds to linked account; margin balance must be withdrawn | (1) Close yourself before deadline — you pick the price; (2) Take delivery if spot contract allows (Au99.99 etc. — bars via bank's SGE vault, withdrawal window closes with the service); (3) Let it liquidate — worst price control |
| **SGE spot (Au99.99/100g/99.95/PGC30g)** | ✅ Yes | Same — sell/deliver channels go dark after deadline | Same, but physical withdrawal is the meaningful option here |
| **纸黄金 / 账户金 (bank book, e.g. ICBC 账户金)** | ❌ No | Nothing. Continues trading | Hold; or convert to 积存金/ETF/physical at your own timing |
| **积存金 (accumulation)** | ❌ No | Nothing. ICBC product continues (WGC-linked, 2010) | Hold; redeem cash anytime; convert to physical at branches (threshold + premium); note C3 risk rating now required at some banks |
| **Gold ETFs (518880 etc.)** | ❌ No | Nothing. Trades on exchange | Hold; cheapest ongoing exposure (0.5–1%/yr); no physical conversion |
| **Physical bars** | ❌ No | Nothing | Hold; sell-back discount 3–5 RMB/g; >100k RMB cash deals reported |
| **SHFE gold futures** | ❌ No | Nothing. Still the only leveraged path | Standard futures risk management |

### Decision framework (no recommendation — scenario-conditional)
- **You believe A** → speed matters: convert SGE positions to *physical* (via spot-contract delivery) or 积存金-with-physical-redemption before the deadline. ETF/纸黄金 are still paper claims on the same reference price you distrust.
- **You believe B** → timing is convenience: close SGE positions when the market suits you before the deadline; roll exposure into ETF (cheapest) or keep it in cash.
- **You believe C** → location matters: domestic paper (积存金/ETF) is fine and may even catch domestic premium episodes; physical is the only hedge against the reference price itself breaking.
- **You don't know** → the robust move under all three: exit SGE products *early at your chosen price*, hold exposure (if any) in the unaffected channel whose failure mode you can live with (ETF = market risk; 积存金 = bank book risk; physical = liquidity/friction risk).

### Signals to watch (the checklist for §8)
| Signal | Reading | Status |
|---|---|---|
| SGE–London spread | −$7 (discount). Thesis requires sustained +$20+ premium | ✗ Not triggered |
| PBOC monthly additions | 19 consecutive months; June 2026 largest in 2.5 yrs | ✓ Confirmed (but OTC, price-neutral) |
| Reported vs estimated CB demand | Reported = 22% of demand — large unreported buying | ✓ Structural fact |
| Bank notice language | Consistent "risk management" framing; 6-year CCB wind-down | ✓ Supports Scenario B |
| HK vault/clearing buildout | HKPMCC live Jul 7; 11 banks; 2,000t target | ✓ Confirmed (dual-use: pricing ambition OR plumbing) |
| Margin escalator before shutdown | 80→140% over 5 months | ✓ Supports B (de-risking sequence) |
| Physical bar availability at banks | Normal, no queues reported | ✗ No stress signal |
| 积存金/ETF flows | Unaffected, trading normally | ✗ No dislocation |
| Silver paper:physical coverage | COMEX coverage ~14–43%, 6th deficit year | ~ Watch (silver is the tighter market) |
| Gold lease rates / GOFO | Spiked during Jan squeeze; normal now | ~ Watch |

---

## User's question framing

The user holds "paper gold" in China. Critical distinction:
- If they hold **SGE-linked products** (Au(T+D), spot contracts) → forced liquidation by 2026-07-24 (ICBC/CCB) or 2026-07-31 (BOC). Must act.
- If they hold **纸黄金/账户金** (bank book, no leverage) → NOT affected. Can continue holding.
- If they hold **积存金** (accumulation plans) → NOT affected. Can continue.
- If they hold **gold ETFs** → NOT affected. Can continue.

The video's framing suggests all "paper gold" is ending. This is wrong. The user's actual exposure depends on which product they hold.
