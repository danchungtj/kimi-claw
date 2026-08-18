---
name: "country-admissions-news"
description: "Builds a news-and-fact aggregation research page on the latest changes to applying to universities in a specific country or set of schools. Invoke when the user wants to be brought up to date on admission standards, application portals, admissions tests, score requirements, or immigration policies for a country — especially for Chinese mainland passport holders."
---

# Country Admissions News Skill

Builds a "bring me up to speed" dossier page that aggregates the **latest changes** to university admissions for a specific country or set of schools. This is the pattern behind `research/admissions/hk-mainland-admissions.html` (HK dossier) and `research/admissions/uk-mainland-admissions.html` (UK 2027-entry dossier).

**Distinct from `university-admissions-research`**: that skill builds per-student requirement pages (entry requirements for a given profile). This skill tracks *what changed recently* — admission standards, application portals, admissions tests, score requirements, immigration rules, campus moves — plus what real students are posting on social media. They complement each other; invoke the right one.

**Sibling skill — foundation/pathway sections**: when a dossier needs a deep, verified foundation & pathway section (UK IFP, AU Go8 foundations, CN 2+1/2+2/3+1 domestic transfer), invoke `skills/foundation-pathway-programs/SKILL.md` — it holds the ownership-model / on-off-campus research angles, the verified-inline-links discipline, and the pinyin/translation convention. It plugs into this skill's section builder.

## When to Invoke

Triggers (from Daniel, a school counselor for Chinese-passport-holder IB students):
- "Bring me up to speed on the latest changes for applying to [country]"
- "What changed this year in [country / set of schools] admissions?"
- "What's new in [test / portal / visa] for this cycle?"
- "Do a deep dive on [schools] — new policies and locations"
- "What are real Chinese students saying about applying to [country]?"

Output: styled HTML dossier page in `research/admissions/` following the kimi-claw house pattern (hero bottom-line, data tables, callouts, glossary, sources).

## Workflow

### Phase 1: Clarify Scope

Ask before researching if anything is ambiguous:
1. **Country or set of schools** (e.g., UK universities, HK 8 UGC-funded, UAL colleges).
2. **Student profile** — nationality/passport (this skill's baseline: Chinese mainland passport holders), curriculum (IB/A-Level/AP/Gaokao), entry cycle (e.g., 2027 entry).
3. **Deep-dive targets** — which specific schools deserve full sections (e.g., Cambridge, Oxford, UAL).
4. **Emphasis** — policy/test focus vs. real-student-experience focus.
5. **Language** — English first by default; Chinese (`-zh.html` with Kaiti font) only if requested. Do not build both unless told.
6. **Confirmation** — present the research plan (TodoWrite) before building.

### Phase 2: Research — Multi-Tier Source Verification

Research in parallel WebSearch batches, organized by the user's asks. Every claim must trace to a source.

**Tier 1 — Official primary sources (ground truth):**
- Government immigration/visa sites (gov.uk, UKVI, ImmD, etc.)
- National application portals (UCAS, Common App, etc.)
- University official pages (undergraduate.study.cam.ac.uk, ox.ac.uk, arts.ac.uk, etc.)
- Official test bodies (UAT-UK / esat-tmua.ac.uk, College Board, LNAT, UCAT, etc.)

**Tier 2 — Country-specific Chinese-source layer (the mainland angle):**
- Chinese education/agency sites (xdf.cn 新东方, ulec.com.cn, arts.org.cn, BACA, WeChat articles)
- Adds the mainland-specific reality: test-center restrictions, quota/acceptance reporting, gaokao routes, agency strategy trends
- MUST be cross-checked against Tier 1 before use

**Tier 3 — Real-student experience (social media, directional only):**
- 小红书 (Xiaohongshu) offer-holder diaries, 知乎 (Zhihu) course threads, bilibili interview/foundation vlogs, UK student forums
- Attribute individual stories to citable posts; aggregate the rest as sentiment
- **Always warn that much "student experience" content in Chinese search results is agency marketing** (新东方, 金吉列, etc.) — flag it, don't launder it

**Verification discipline (non-negotiable, precedent from real bugs):**
- Fabricated or contradictory claims are **discarded and flagged with a yellow warning callout**, never repeated. Precedents:
  - studyin.hk fabricated a cut to HK's non-local cap (15–18%) contradicting the official 50% rule → discarded + flagged
  - A Chinese agency claimed the UK PhD Graduate Route drops to 2.5 years, contradicting gov.uk's 3 years → discarded + flagged
  - Agency pages describe an "IC Foundation" (Imperial) and an "LSE IFP" that **do not exist as university-run products** — only UCL and KCL run their own IFPs → discarded + flagged
- When official and Chinese sources disagree, **official wins**; say so in the page.
- **Agency progression/acceptance stats are routinely inflated**: Chinese agency pages quoted UCL's UPC at 82–91% vs. UCL's official 62% (to UCL) / 79% (to UCL or Russell Group). Always compare agency-published rates against the university's own published figure before quoting either.

**Coverage checklist (the standard sections):**
- [ ] Application portal changes (new format, deadlines, equal consideration dates)
- [ ] Foundation / pathway programmes when relevant (see "Foundation & pathway programmes" pattern below — used by gaokao-track families when A-level/IB/AP isn't held)
- [ ] Admissions tests (new tests, retired tests, registration windows, restricted dates for China/HK/Macau, one-sitting rules, fees, score benchmarks)
- [ ] Score requirements (published vs. real-world mainland bar — the gap is a known phenomenon)
- [ ] University-specific deep dives (offer rates, interview formats, gaokao tiers, applicant numbers by country)
- [ ] Art-school specifics when relevant (portfolio rules, IELTS validity, campus locations)
- [ ] Immigration changes (visa fees, health surcharge, maintenance funds, post-study work routes, digital visa systems)
- [ ] Real student stories from social media
- [ ] Costs in original currency + RMB (≈¥, with conversion rate + date note)

### Foundation & pathway programmes (the 预科 pattern)

When the country has pre-degree "foundation" routes (UK IFP, INTO/Kaplan/Study Group pathways, AU Go8 foundations, CN 2+1/2+2/3+1 domestic transfer), build a dedicated section that separates fact from marketing. **For the full verified-section playbook (ownership model, on/off-campus tables, inline-link discipline, pinyin convention), invoke `skills/foundation-pathway-programs/SKILL.md`.** Key research angles:

- **Domestic foundation ≠ international foundation.** Prove they're different products with a concrete quote (UK precedent: Bristol's domestic CertHE explicitly states it "cannot consider applications from applicants eligible for international 'overseas' fees"; SOAS runs two separate routes). Agencies blur this line to sell.
- **Three business models, in a table:** (A) university-owned/taught, (B) provider-partnered (INTO/Kaplan/Study Group) taught by provider staff — with exceptions like Bristol where university academics teach, (C) independent multi-partner centres (ONCAMPUS). Columns: campus reality, who teaches, housing eligibility, progression guarantee.
- **Elite-university reality check:** only UCL and KCL run their own IFPs among the most selective UK unis; Oxford/Cambridge/Imperial/LSE have none (Oxford's foundation is UK-domiciled-only). Verify each claimed programme against the university's official page before listing it.
- **Legitimacy investigations:** UK precedent = Sunday Times "Cash for courses" (Jan 2024) → QAA rapid review (found no systemic problem but flagged re-sit discrepancies) + HEPI data (business = 51% of foundation students, 73% at low-tariff institutions). Include the findings, don't repeat the headlines.
- **Chinese social-media sentiment layer:** 知乎/小红书 tone is "necessary but choose carefully"; themes = progression anxiety, 双录取 (dual/package offer) as the safe option, UKVI IELTS (not general IELTS) for the Student visa, mockery of China-based agency "预科" courses as language training.
- **Red-flag checklist callout (red):** inflated progression stats vs. official numbers, "guaranteed admission" claims, commission-steered free advisors, business-pathway overcrowding.
- **Application playbook:** apply via university portal vs. provider portal vs. UCAS (some, e.g. Southampton, have a UCAS code); deadlines table; deposits; tuition in original currency + RMB.
- **TEHS framing:** IB Diploma = direct entry, no IFP needed; IFPs matter only for gaokao-track relatives, contingency planning, and debunking agent proposals.

### Phase 3: Build the HTML Page

**File naming:** `research/admissions/<country>-mainland-admissions.html` (English), `<country>-mainland-admissions-zh.html` (Chinese version, deferred unless requested).

**House style (match `uk-mainland-admissions.html` as the reference):**
- Link `../research.css` as master stylesheet + inline `<style>` overrides for callouts/tables
- Top-nav with back-link to `research/admissions/index.html` and language toggle
- **Hero "Bottom Line"** — gold/amber gradient treatment with the 3–4 headline changes up top
- **Data tables** — dark `#161b22` headers with gold text, `highlight`/`good`/`bad` cell classes
- **Callouts**: teal (key action/insight), yellow (warning / discarded claim), red (risk / urgent date)
- **Flow diagram** (monospace `.flow-diagram`) for timeline visualizations
- **Quote cards** for real student stories with attribution + verification caveat
- **Counselor action list** — numbered table of "what you might have missed"
- **Glossary section** — expand every acronym to full text first, then plain-language definitions grouped by topic (tests / applications / universities / visas). Layman-first.
- **Sources & Methodology** — three tiers listed separately (official / Chinese layer / third-party + social), with dead-source and discarded-claim notes

**Content rules:**
- Every factual claim carries a hyperlink source
- Update the source count in the page header when adding citations
- Privacy-redact student identities (use pseudonyms like "Rain") per house rule
- No buy/sell-style advice; counselor framing ("factor into the UK vs HK vs Canada ROI conversation")

### Phase 4: Verify & Finalize

1. Cross-check every headline date/number against the official source once more (test-registration deadlines and visa rule changes are the highest-risk items)
2. Validate HTML (GetDiagnostics), confirm no broken section numbering
3. Add a **hub card** to `research/admissions/index.html` and update the count line
4. If any images were added: compress to <100KB (scripts/compress.py), reference the `.jpg`, and confirm they are staged (`git status` shows `A`, not `??`)
5. Commit locally; **do not push unless Daniel says "push"**

**Section renumbering discipline (when inserting a new section mid-page):**
- Inserting a section shifts every number after it. After any insert, grep all `<h2>` and `<h3>` headers, all `&sect;N` cross-references, the hero "Bottom Line", the scope/description paragraph, the TOC (if any), and any `id="..."` anchor links.
- Old section-internal subsections (e.g. former "7.1" now living inside "8") must be renumbered too — easy to miss.
- Verify each renumber by re-reading the edited regions; the first grep pass won't always catch everything.

**Editing rule: NEVER run parallel edits on the same HTML file.** Parallel `Edit` calls on one file race and silently revert each other (observed on the UK dossier: a tag edit and a scope-edit clobbered each other, losing one change). Make edits to the same file strictly sequentially, then re-read to confirm.

## Post-Push Checklist

After Daniel authorizes a push (MVP), offer:
1. Memory artifact in `/memories/` documenting the cycle's findings, sources, and Daniel's preferences revealed
2. New skills for recurring patterns (ask first — never create unilaterally)
3. Codify new hard rules into AGENTS.md

## Reference Files

- Reference dossier (UK): `research/admissions/uk-mainland-admissions.html`
- Reference dossier (HK): `research/admissions/hk-mainland-admissions.html`
- Reference dossier (AU — foundation §4 canonical): `research/admissions/au-mainland-admissions.html`
- Reference dossier (CN 2+1/2+2/3+1 transfer): `research/admissions/cn-2plus1-programs.html` (+ `-zh.html`)
- Sibling skill: `skills/foundation-pathway-programs/SKILL.md`
- Related skill: `skills/university-admissions-research/SKILL.md`
- Workflow: `.agent/workflows/foundation-pathway-programs.md`
- Master stylesheet: `research/research.css`
