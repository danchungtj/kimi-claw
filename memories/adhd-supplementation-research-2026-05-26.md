# ADHD Supplementation Research — 2026-05-26

## What Was Researched

Comprehensive research on nutritional supplementation for pediatric ADHD (8-year-old focus):

**Key Nutrients Studied:**
- **Magnesium** — Strongest evidence. Glycinate form (80% absorption) vs Oxide (4%). RCTs show improvement in conduct, anxiety, emotional regulation.
- **Vitamin D** — Moderate-strong evidence as adjunctive therapy. Best combined with magnesium.
- **Omega-3 EPA/DHA** — Requires 3-4 months for effect. Triglyceride form preferred. 50%+ products are oxidized.
- **Iron & Zinc** — Only supplement if blood tests confirm deficiency.
- **B Vitamins** — Limited ADHD-specific evidence.

**Safety Warnings Documented:**
- Iron overdose = leading cause of fatal poisoning in children under 6
- Vitamin D toxicity (fat-soluble accumulation)
- Magnesium oxide trap — pharmacy-grade = poor absorption + laxative effect
- Rancid fish oil — harmful compounds form from oxidation

**Brand Recommendations (European/Australian preferred):**
- Thorne, Pure Encapsulations, Solgar (magnesium)
- BioCeuticals, Swisse (Australian TGA certified)
- Minami Nutrition (European, pharmaceutical-grade)
- Nordic Naturals (Norwegian, NSF certified)

## What Was Created

**Research Documents:**
- `adhd-supplementation-research.md` — Full markdown (~15,000 words, 35+ sources)
- `adhd-supplementation.html` — English TLDR web version
- `adhd-supplementation-zh.html` — Chinese bilingual version

**Visual Assets:**
- `research/images/adhd-supplementation/adhd-main-protocol.png` — 3-column protocol infographic
- `research/images/adhd-supplementation/magnesium-comparison.png` — Glycinate vs Oxide
- `research/images/adhd-supplementation/omega3-quality-guide.png` — Fresh vs Rancid
- `research/images/adhd-supplementation/nutrient-evidence-chart.png` — Evidence strength bars

**Prompts File:**
- `research/images/adhd-supplementation/prompts.json` — Source prompts for image generation

## What Was Learned

**Dan's Preferences (this session):**
- **Bilingual pages**: Separate files with language toggle in nav (not single-page i18n)
- **Brand preference**: European and Australian over US (stricter TGA/EMA regulation)
- **Executive summary**: Prominent, styled box with stat chips — like Genesis Mission
- **Chinese font**: KaiTi from fonts folder, 18px+ for mobile readability
- **Quality certifications**: NSF Certified for Sport > TGA > USP > cGMP
- **Infographics**: Educational flat-vector style, generated via Nano Banana Pro

**Key Technical Insight:**
- Replicate batch_generate.py works well for infographics
- `--dry-run` first, then actual generation
- Chinese HTML needs `@font-face { font-family: KaiTi; src: url('../fonts/simkai.ttf'); }`

## Next Steps

- Add ADHD research to `research/index.html` when ready
- Consider generating Chinese versions of the infographics
- Track if supplementation protocol shows measurable improvement

## Sources Used

35+ peer-reviewed studies including:
- Effatpanah et al. (2019) — Magnesium meta-analysis
- Hemamy et al. (2020/2021) — Mg+Zn RCT
- Dean et al. (2024) — Vitamin D meta-analysis (JAMA Pediatrics)
- Chang et al. (2017) — Omega-3 meta-analysis
- Liu et al. (2023) — Omega-3 duration analysis
- Multiple European/Australian brand quality certification sites