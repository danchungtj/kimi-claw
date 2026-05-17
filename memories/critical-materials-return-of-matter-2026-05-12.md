# Memory: Critical Materials — The Return of Matter

**Date:** 2026-05-12
**Session Duration:** Afternoon/Evening

---

## What Was Researched

### Critical Materials Article — Fact Verification & Analysis
- Analyzed a comprehensive research document on China's midstream processing monopoly across 17 critical minerals
- Verified all major claims (processing percentages, export controls, mineral deficits) against independent sources:
  - **China's rare earth refining: 91%** (IEA confirmed)
  - **Gallium: ~98% processing** (USGS confirmed)
  - **Antimony price surge:** $14K → $55K/ton after China export controls (confirmed by multiple sources)
  - **Graphite anodes: >90%** (Stanford Energy confirmed)
  - **Copper deficit: >400,000 tonnes in 2025** (multiple analyst sources)
  - **Silver structural deficit:** 5 consecutive years, ~800M oz (confirmed)
- Source quality: strong. Processing percentages consistent across IEA, USGS, Stanford, industry analysts.

### US Counterpoint Research
- **High-Purity Quartz:** Spruce Pine NC produces 70-90% of global HPQ (Kenan Institute/UNC confirmed)
- **Helium:** US #1 producer at 42-43% global, 8.5B m³ reserves (Industry Research/The Oregon Group confirmed)
- **Beryllium:** US 54-56% global share, DoD 42% consumer (InvestorNews/IndexBox confirmed)
- **EDA Software:** Synopsys+Cadence+Siemens = ~75% global market. Chinese EDA <2% (MatrixBCG confirmed)
- **Hemlock Semiconductor:** Only US-headquartered polysilicon producer, 10N-11N purity tier (Wikipedia confirmed)
- **Boron:** 25-30% borate production, Rio Tinto Borax (360 Research Reports confirmed)
- **Soda Ash/Trona:** Wyoming >90% recoverable reserves, 83% natural trona, 120B tons (USGS confirmed)

### Chart.js Implementation Patterns
- First use of Chart.js in this repository
- Implemented: bar charts (horizontal for long labels), line charts (price tracking), dual-dataset bar charts (supply vs demand)
- Dark theme integration with repo's `#0d1117` background
- Issue: siliconflow.cn FLUX.1-schnell and SD3.5 were both disabled — image generation currently blocked
- **Key learning:** Charts should be landscape format (shorter height), not tall. Use heights of 200-250px by default, 350-400px max for complex charts.

---

## What Was Created

1. **research/critical-materials-return-of-matter.html** — Full research post with:
   - 25 sourced citations
   - 6 Chart.js visualizations
   - Executive summary with stat chips
   - 14 collapsible sections
   - US counterpoint section with "What the West Still Controls" chart

2. **research/index.html** — Updated with new entry

3. **Skills merged:** All 28 skills now in single `/skills/` directory

---

## What Was Learned (Dan's Preferences)

### Content Standards
- **Debunked claims first:** Always verify before citing (e.g., China social credit claim in Genesis Mission)
- **Truth as guiding light:** Present both sides. Added full US counterpoint section to balance China narrative
- **Specific attribution:** Name the actual actors, not vague narratives
- **Sources mandatory:** Every factual claim needs citation

### Chart Preferences
- **Landscape format:** Charts should be shorter (200-250px height), not tall
- **Max chart height:** 350-400px only for complex multi-series charts
- **Dark theme alignment:** Match repo's `#0d1117` background

### Workflow
- Question before diving into research
- Verify claims against independent sources before writing
- Add counterpoints/balance even when primary source has a clear narrative

---

## Next Steps

- [ ] Image generation was blocked (siliconflow.cn models disabled) — need alternative image gen path
- [ ] Potential follow-up: MP Materials Mountain Pass rare earth mine — what's the realistic timeline for US magnet independence?
- [ ] Potential follow-up: The Iran war helium disruption — monitor developments
- [ ] Potential follow-up: ASML lithography dependency on China-sourced gases/optics materials — verify the mutual hostage claim

---

## Source Archive (Key URLs Verified)
- IEA Global Critical Minerals Outlook 2024
- USGS Mineral Commodity Summaries 2025/2026
- Stanford Energy — Graphite supply chain
- Kenan Institute / UNC — NC quartz report
- The Oregon Group — Helium crisis analysis
- Z2Data — Spruce Pine quartz disruption
- MatrixBCG — Synopsys/Cadence EDA market share
- IndexBox — US Beryllium market analysis
