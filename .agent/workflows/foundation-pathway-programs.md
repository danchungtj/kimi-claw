# Foundation & Pathway Programs Workflow

## Purpose

End-to-end workflow for adding a verified **"Foundation & pathway programs"** section to a country admissions dossier (UK IFP, AU Go8 foundations, Canada pathways, China 2+1/2+2/3+1 domestic transfer). The skill doc is `skills/foundation-pathway-programs/SKILL.md`; the canonical section is AU dossier §4.1–4.5.

## Quick Start Checklist

1. [ ] Read `skills/foundation-pathway-programs/SKILL.md`
2. [ ] Read the canonical section: `research/admissions/au-mainland-admissions.html` §4.1–4.5
3. [ ] Clarify scope (country, variants, EN/ZH, deep-dive schools) with Daniel
4. [ ] Research: WebFetch every candidate URL before citing it (record fetch date)
5. [ ] Build: 4.1 ownership model → 4.2 on/off campus → 4.3 full table → 4.4 callouts → 4.5 TEHS note
6. [ ] Inline-link every claim; add RMB conversions + rate note
7. [ ] Renumber subsequent sections; fix cross-references
8. [ ] GetDiagnostics; update hub card + count on `research/admissions/index.html`
9. [ ] Commit locally; push only on Daniel's explicit "push"

---

## Phase 1: Scope (ask first)

- Which country / set of schools?
- Which variant(s): UK IFP / AU Go8 / Canada pathways / CN 2+1 transfer?
- English only, or ZH mirror too? (ZH mirror = pure Chinese, no pinyin/decoder)
- Which schools get deep-dive tables?

## Phase 2: Research (fetch before you cite)

1. Build candidate list from official university foundation pages + provider pages (Study Group / Navitas / Kaplan / INTO / university-owned colleges).
2. **WebFetch every URL.** Replace dead links; keep flags for slow sites.
3. Pull per program: model (owned/provider/mixed), address (on/off campus), program lengths, IB entry bar, IELTS bar, fees.
4. Cross-check Tier-2 (Chinese portal) claims against official figures; discard or flag.
5. CN variant: verify each program on the MOE platform (crs.jsj.edu.cn) + official brochure; apply the CSCSE four-condition test.

## Phase 3: Build

Insert the section matching AU §4 structure:
- **4.1** Ownership model table (university-owned / third-party / mixed) with named operators
- **4.2** On/off-campus table with exact addresses
- **4.3** Full table: lengths · IB entry bar · IELTS bar · fees (original + ≈¥, rate + date note)
- **4.4** Two callouts: what a foundation buys/doesn't; entry-is-easy-transfer-is-the-gate
- **4.5** TEHS counselling note (IB Diploma → no foundation needed for direct entry)

Inline-link every claim (skill §Core Discipline). Renumber all later sections + fix cross-refs. Update the header section count.

## Phase 4: Verify & Finalize

1. Re-fetch the 2–3 highest-stakes links once more.
2. GetDiagnostics; confirm numbering.
3. Update hub card + count line on `research/admissions/index.html`.
4. Commit locally; **do not push unless Daniel says "push"**.

## Reference Files

- Skill: `skills/foundation-pathway-programs/SKILL.md`
- AU canonical: `research/admissions/au-mainland-admissions.html` §4
- CN transfer variant: `research/admissions/cn-2plus1-programs.html` + `-zh.html`
- UK IFP pattern: `research/admissions/uk-mainland-admissions.html` §7
- Parent skill: `skills/country-admissions-news/SKILL.md`
