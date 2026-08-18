---
name: "foundation-pathway-programs"
description: "Builds verified 'Foundation & pathway programs' sections inside country admissions dossiers. Invoke when adding pre-degree foundation/pathway routes (UK IFP, Australia Go8 foundations, Canada pathway colleges, China 2+1/2+2/3+1 domestic transfer programs) to a country page — gives verified links, inline-link discipline, on/off-campus reality, and which contract provider runs each program."
---

# Foundation & Pathway Programs Skill

Adds a bullet-proof **"Foundation & pathway programs"** section to a country admissions dossier page. Canonical implementations: `research/admissions/au-mainland-admissions.html` §4 (the AU Go8 foundation table — the richest example) and the China transfer-programs page `research/admissions/cn-2plus1-programs.html` (the 计划外 domestic-transfer variant).

**Sibling skills (link them):**
- `skills/country-admissions-news/SKILL.md` — the parent dossier pattern. This skill is the "foundation & pathway" section-builder you plug into that pattern (and into `university-admissions-research` pages when the profile calls for it).
- `skills/university-admissions-research/SKILL.md` — per-student requirement pages; uses this skill when a student profile is considering a foundation/pathway route.

## When to Invoke

Triggers (from Daniel, TEHS counselor for Chinese-passport IB students):
- "Add foundation programs to the [country] page"
- "Find the 3rd-party providers for [country] foundations — are they on campus or off campus?"
- "What are the foundation routes into the top unis in [country]?"
- "Deep-dive the China 2+1/2+2/3+1 domestic transfer programs" (→ this skill's CN variant)
- "I need verified links, inline links, and the contract company for each foundation"

## The Three Variants

| Variant | What it is | Canonical page | Key research angle |
|---------|-----------|----------------|---------------------|
| **UK IFP** (international foundation) | Pre-degree 1-year course → undergraduate; only UCL & KCL run their own among elite; INTO/Kaplan/Study Group provider layer | UK dossier §7 | Domestic ≠ international foundation; prove with a quote |
| **AU Go8 foundations** | College-owned or provider-run prep → Yr-1 of the partner university | AU dossier §4 (richest) | Ownership model + on/off-campus reality + entry bars |
| **CN 2+1/2+2/3+1** (China first, then abroad) | Study at a Chinese partner university → transfer to a foreign university for final years; no gaokao variant = 计划外 | CN 2+1 page §5 | 计划内 vs 计划外 split; S11 wall; CSCSE four-condition test |
| **CA pathways** (gold tier) | Canada has no UK-style foundation system — only a handful of real pathway programs: UBC Vantage One (university-owned), UAlberta Bridging Program + new Kaplan-run Year One Foundation Program, UVic Pathway, FIC→SFU, ICM→U Manitoba (Navitas on-campus) | CA dossier §5.4 | Ownership (university vs Navitas vs Kaplan); on-campus reality; **discontinued list** (UCalgary IFP suspended per its own archived calendar); no sanctioned pathway into U of T / McGill |

## The Core Discipline: Verified Inline Links (non-negotiable)

Every factual claim — partner name, entry bar, fee, model, provider — carries an **inline hyperlink** to the exact official page that proves it. This is the difference between a marketing summary and a bullet-proof dossier.

1. **Fetch the URL before you cite it** (WebFetch). If it 404s, times out, or redirects to something else, find the live official URL. Do not cite from memory or from a Tier-2 page's paraphrase.
2. **Inline-link every claim** — "verified in the [2026 brochure](URL)" on fees/entry; "per the [official table](URL)" on partner bars; "the school states it ['quote'](URL)" on anti-agency/anti-marketing statements.
3. **Official wins; say so.** When an agency page and the university's own page disagree, list the official figure and flag the agency claim.
4. **Mark Tier-2 sources** — Chinese portals (eol.cn, ieduonline, guojixuexiao) are directional only; label them "(Tier-2)" inline and resolve any contested figure against Tier-1.
5. **Time-stamp the verification** — the AU §4 and CN §5 deep dives were all verified live on 2026-08-02; note "verified live YYYY-MM-DD" on the section's start-here line so the reader knows the confidence window.
6. **Flag slow/unverifiable sites** — if a real official site times out (JULC did twice), keep the link but add "(site slow from outside China — re-verify before counselling)".

## Section Structure (match the AU §4 reference)

### 4.1 The ownership model matters more than the brochure

A table with the three business models and named examples:

| Model | Operator | Named examples | Honest caveat |
|-------|----------|----------------|---------------|
| **University-owned** | The university's own college (not-for-profit) | UNSW College, Trinity (Melbourne), Monash College, UQ College | Highest quality control, deepest integration, but fee premiums and fixed intake dates |
| **Third-party partner** | Study Group, Navitas, Kaplan, INTO | Taylors (Sydney), ANU College (Study Group), Eynesbury Adelaide (Navitas), KIC Adelaide (Kaplan), UWA College (INTO) | Broader network, more intakes/scholarships; experience varies by provider — check progression stats, not ads |
| **Mixed** | University brand + operator logistics | UWA College (UWA × INTO) | University branding with operator-run application and marketing |

**Research question to answer per program: WHO runs it?** The contract provider (Study Group / Navitas / Kaplan / INTO) is often invisible in marketing; it determines teaching quality, intake dates, and progression support.

### 4.2 On campus or off campus — the question parents actually care about

A table of every foundation with ON/OFF verdict + exact location:

| University | Foundation | Campus reality |
|-----------|-----------|----------------|
| Melbourne | Trinity College | **ON** campus (Parkville) — daily university immersion from day one |
| UQ | UQ College | **ON** campus (St Lucia) |
| ANU | ANU College | **ON** campus (Acton, Canberra) |
| UWA | UWA College | **ON** campus (Crawley) |
| Sydney | Taylors College | **OFF** main campus — 965 Bourke St, Waterloo, ~1.5 km from Camperdown |
| Monash | Monash College | **OFF** main campus — 750 Collins St, Docklands CBD (not Clayton) |
| Adelaide (merged 2026) | Eynesbury (Navitas) / KIC Adelaide (Kaplan) | **OFF** main campus — city centre |

**Research question:** is the address on the partner campus or an office block downtown? Parents care deeply; agencies blur it.

### 4.3 The full table — entry, English, fees

Columns: university + foundation · program lengths · **IB entry bar** (incl. "Year 1 of IB" acceptance where offered) · IELTS bar (with minimum-skills breakdown) · **fees in original currency + RMB** (RMB anchor + date note). Every cell hyperlinked to the official foundation page.

**AU Go8 IB entry specifics worth capturing** (verified in AU §4):
- Trinity: Yr-1 IB Standard 20 / Comprehensive 23 / Fast Track 26; IELTS 6.0 (5.5) Standard
- Taylors: Yr-1 IB 2×G4 + 2×G5 (=18) or final IB 20
- Monash: Standard Yr-11/12 equiv (IB MYP 32); Extended IB 24
- UQ: Standard Yr-11 top-4 subjects; IELTS 5.5 (5.0); 20% merit scholarship
- UWA: Yr-1 IB aggregate 23; IELTS 6.0 (5.5) Standard
- ANU College: equivalent to Yr 11–12; IELTS 5.5 (5.0); 575+ scholarships

### 4.4 Two callouts (mandatory)

1. **Teal "what a foundation buys / doesn't"** — buys a structured bridge, guaranteed progression *if* bars are met, visa pathway; doesn't buy the partner university's degree unconditionally (progression is conditional on the bar).
2. **Yellow/red reality-check** — "entry is easy; the transfer/end-of-year bar is the gate." Foundation progression rates are routinely inflated by agencies; compare against the university's own published progression stat (UK precedent: UCL 62% to UCL vs agency 82–91%).

### 4.5 TEHS counselling note

IB Diploma holders do **not** need foundations for direct entry — the section exists for (a) DP1-exit contingency, (b) students with weaker IB profiles who want the structured route, (c) debunking agency proposals, and (d) gaokao-track relatives. State this explicitly.

## CN 2+1/2+2/3+1 Variant — Extra Research Angles

When the section covers domestic-transfer programs (China first, abroad after):

1. **The frame: 计划内 (in-plan / gaokao, dual degrees) vs 计划外 (out-of-plan / self-recruitment, foreign degree only).** Students without gaokao (TEHS: IB or Chinese high-school diploma) fit ONLY 计划外. Lead with this.
2. **The S11 wall** — Sino-foreign universities (NYU Shanghai, Duke Kunshan, XJTLU, CUHK-Shenzhen…) admit mainland passports **only via gaokao** (verified via CUHK-SZ's official FAQ). Flag any agency claiming "IB direct to 港中深" as false.
3. **CSCSE four-condition test** for recognition: (1) registered 留学培训基地/MOE-备案, (2) named ranked foreign partner, (3) genuine overseas duration (≥180 days; 落户 thresholds ~360+), (4) partner's own degree certificate. Put this up front — it kills 90% of the market.
4. **Gold-tier list** (verified 2026-08-02): SISU 上外海外合作学院 (first CSCSE base, 2007; ANU/Monash/UQ), BFSU 北外出国留学培训基地 (Birmingham/Nottingham/Bath + Monash/UQ/UWA), SILC IUP 上大悉尼工商 (accepts foreign HS cert or equivalent — exact TEHS fit; UTS QS #88), UIBE 贸大联合培养 2+2 (¥98K/128K), SUFE 上财国际教育学院 (IELTS+math route; ANU QS32/Monash QS36/UQ QS42), CAU ICB / Jilin Lambton (Canada band).
5. **Transfer bar truth:** "Entry is easy; transfer is the gate" — each partner requires domestic GPA 70–85% + IELTS 6.0–6.5 at transfer. Callout it.
6. **Cost math in RMB:** a 2+2 UK route ≈ ¥60万–85万 total vs ¥150万+ direct abroad — saving ¥40万–70万. Show the saving, not the discount marketing.

## Pinyin / Translation Convention (for EN pages read by a non-Chinese-speaking counselor)

When Chinese program names appear on an EN page: **English name first, official Chinese in parentheses, pinyin in a pronunciation-guide table** after the hero. See the CN 2+1 page's "How to say the names — English · pinyin · 中文" table (23 rows). The ZH mirror page must be pure Chinese — **no pinyin, no decoder, no English glosses**.

## Workflow

### Phase 1: Scope
Ask: which country/school set? Which foundation variants (UK IFP / AU Go8 / CN transfer)? EN-only or ZH mirror? Which schools are deep-dive targets?

### Phase 2: Research — fetch before you cite
1. Build the candidate list from official university foundation pages + provider pages (Study Group / Navitas / Kaplan / INTO / university colleges).
2. **WebFetch every URL.** Record the fetch date. Replace dead links with live equivalents.
3. Pull from each official page: model (owned/provider/mixed), address (on/off campus), program lengths, IB entry bar, IELTS bar, fees.
4. Cross-check agency/Tier-2 claims against official numbers; discard or flag contradictions.
5. For CN variant: verify each program against the MOE platform (crs.jsj.edu.cn) + official brochure.

### Phase 3: Build
1. Insert the section (4.1 ownership → 4.2 on/off campus → 4.3 full table → 4.4 callouts → 4.5 TEHS note). Match the AU §4 structure.
2. Inline-link every claim (see Core Discipline).
3. RMB: add ≈¥ for every foreign-currency figure + the conversion rate and date note (house rule).
4. Renumber all subsequent sections + fix cross-references (see country-admissions-news skill's renumbering discipline).
5. Update the page header section count if present.

### Phase 4: Verify & finalize
1. Re-fetch the 2–3 highest-stakes links (entry bars, fees) once more.
2. GetDiagnostics; confirm section numbering intact.
3. Add/update the hub card on `research/admissions/index.html` + count line.
4. Commit locally; **do not push unless Daniel says "push"**.

## Reference Files

- **AU §4 (canonical):** `research/admissions/au-mainland-admissions.html` §4.1–4.5
- **CN 2+1 (transfer variant):** `research/admissions/cn-2plus1-programs.html` (§5 gold-tier + deep dives) and `-zh.html` (pure-Chinese mirror)
- **CA pathways (gold tier):** `research/admissions/ca-mainland-admissions.html` §5.4 (UBC Vantage One / UAlberta Bridging + Year One Foundation (Kaplan) / UVic Pathway / FIC→SFU / ICM→U Manitoba; UCalgary IFP discontinued; verified 2026-08-02)
- **UK IFP pattern:** `research/admissions/uk-mainland-admissions.html` §7
- **Parent skill:** `skills/country-admissions-news/SKILL.md`
- **Per-student skill:** `skills/university-admissions-research/SKILL.md`
- **Workflow:** `.agent/workflows/foundation-pathway-programs.md`
