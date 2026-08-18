# Admissions Dossiers — Chinese Translation Pass + Push (2026-08-03)

## What was done

### Chinese translations created (6 new `-zh.html` pages)
Full Chinese translations of previously EN-only admissions dossiers, following the house zh pattern (see below):

1. **hotel-management-mainland-admissions-zh.html** — 14 sections, 24 sources (Switzerland + Hong Kong hotel management)
2. **ai-engineering-mainland-admissions-zh.html** — 15 sections, 23 sources (AI engineering & data centers)
3. **art-programs-mainland-admissions-zh.html** — 11 sections, 46 sources (animation/illustration, 5 regions, per-country campus blocks)
4. **nl-mainland-admissions-zh.html** — 15 sections (Netherlands)
5. **tw-mainland-admissions-zh.html** — 15 sections (Taiwan)
6. **oxbridge-admissions-zh.html** — 10 sections + interview appendix (Oxbridge)

### Live language toggles
- Added `.lang-toggle` CSS + live EN/中文 toggle markup to all 6 EN pages.
- Fixed stale "中文版 (pending)" toggle on `ca-mainland-admissions.html` (its zh file already existed).
- Updated `index.html` cards: all 7 pending cards now link live to their `-zh.html` files.
- **master-calendar: NOT translated** (Dan explicitly said "I don't need the calendar to be translated"). Removed its dead `master-calendar-zh.html` link from both the calendar page and the index card — it now shows English-only toggle.

### Push
Dan said "Okay push to git." — 8 commits pushed (`6c76ef5..85a44bd`):
- 5 prior commits (hotel dossier, inline-link audit, Japan removal from AI page, AI dossier, etc.)
- `d95a966` — 6 Chinese translations + live toggles
- `85a44bd` — 7 previously-untracked country dossiers (AU, KR, MO, SG, Music/Piano, cn-2plus1, International competitions) — committed because the index referenced them (broken links on live site otherwise). Dan approved via AskUserQuestion.

## Key decisions & Dan preferences revealed

1. **Calendar stays EN-only** — Dan explicitly opted out of translating the master calendar. Don't propose translating it again.
2. **Ask before pushing with dangling index links** — when index.html references untracked files, surface it and ask rather than pushing broken links or silently committing unrelated work.
3. **Translation house pattern** (the established convention, verified from hk-zh.html):
   - `lang="zh-CN"`, `@font-face` KaiTi from `../../fonts/simkai.ttf`, body `KaiTi,-apple-system,...,sans-serif; font-size:18px; line-height:1.9`
   - `.lang-toggle` CSS block; EN page: `English (active) + 中文`; ZH page: `English + 中文 (active)`
   - Hero 核心结论 (gold/amber hero), callout-teal/yellow/red classes, quote-cards, directional flags
   - All official links, citation numbers, FX anchors, directional flags preserved exactly from EN source
   - RMB conversions inline: `¥` amounts with anchor note
4. **Chunked build pattern works**: Write (head→§1 with `<!-- @@SECTIONx@@ -->` marker) then sequential single Edits replacing each marker — avoids parallel-edit races that drop changes. Verify with Grep for leftover `@@` markers + GetDiagnostics.

## Files created
- 6 new zh pages (listed above)
- Modified: 6 EN pages (toggle), ca-mainland-admissions.html (toggle fix), index.html (7 cards), master-calendar.html (removed zh link)

## FX anchors used (2026-08-03, 新华社中间价)
US$1=¥6.79 · HK$1=¥0.87 · S$1=¥5.28 · £1=¥9.12 · 1 CHF=¥8.3815 · €1≈¥7.85 · 日币¥100=¥4.29

## Next steps / open threads
- Memory files in `/memories/` follow this naming convention: `descriptive-topic-YYYY-MM-DD.md`
- The `credential-manager-core` git warning appeared on push but did not block — monitor if it recurs.
- `memories/country-admissions-dossiers-malaysia-nz-hk-uk-2026-07-31.md` exists from the prior dossier-building session (untracked, not committed).
