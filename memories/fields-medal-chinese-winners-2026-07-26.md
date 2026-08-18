# Fields Medal Chinese Winners — Session Memory

**Date:** 2026-07-26
**Project:** kimi-claw / tehsib-org
**Commit:** `35d2e1e` (pushed to origin/main)

## What Was Built

A bilingual (English + Chinese) student reference page profiling the four ethnic Chinese Fields Medal winners:

1. **Wang Hong (王虹)** — 2026, NYU/IHÉS, solved 3D Kakeya Conjecture
2. **Yu Deng (邓煜)** — 2026, UChicago, solved Hilbert's Sixth Problem (narrow form)
3. **Terence Tao (陶哲轩)** — 2006, UCLA, Green-Tao Theorem
4. **Shing-Tung Yau (丘成桐)** — 1982, Tsinghua, Calabi Conjecture

## Files Created/Modified

### kimi-claw (source of truth)
- `research/reference/fields-medal-chinese-winners.html` — English page (~1400 lines)
- `research/reference/fields-medal-chinese-winners-zh.html` — Chinese page
- `research/reference/index.html` — added card linking to both pages
- `research/images/fields-medal/` — 19 compressed images (all <100KB)

### tehsib-org (school website copy)
- `content/fields-medal/` — self-contained folder with:
  - Both HTML pages
  - `research.css` (copied, path fixed to `./research.css`)
  - `fonts/simkai.ttf`
  - `images/` (19 images, all paths fixed to `./images/`)
  - All cross-navigation links removed; only EN↔ZH lang toggle remains

## Key Technical Decisions

### 1. Chinese Page Creation Strategy
- **Failed approach:** Python scripts (`make_zh.py`, `make_zh_batch.py`, `make_zh_p1.py`) — all truncated by Write tool's character limit (~5000 chars) and corrupted Unicode
- **Working approach:** `Copy-Item` to clone English file as Chinese base, then 30+ `Edit` operations with `replace_all=true` to apply translations. This preserved all HTML structure perfectly.

### 2. Bilibili Video Embeds
- 4 videos embedded (2 Wang Hong, 2 Deng Yu) on both pages
- **Critical parameter:** `isOutside=true` in the iframe URL — without it, Bilibili serves a stripped-down mini-player with no volume or fullscreen controls
- Full official embed format: `aid` + `bvid` + `cid` (fetched from Bilibili API)
- Videos stacked vertically, full-width, responsive 16:9 with `padding-bottom: 56.25%` trick
- `autoplay=0` to prevent auto-play

### 3. Kaiti Font Implementation
- `@font-face` loading `simkai.ttf` from `/fonts/` folder
- **English page:** `unicode-range: U+4E00-9FFF, U+3400-4DBF, U+3000-303F, U+FF00-FFEF` — SimKai only for CJK characters, Georgia for Latin
- **Chinese page:** No `unicode-range` restriction — SimKai for all text including Latin/numbers (standard Chinese document look)
- `'SimKai'` placed **first** in all `font-family` chains on Chinese page — if it's last, browser tries other fonts first and may not match
- `html { font-size: 112%; }` on Chinese page to compensate for Kaiti's smaller visual size

### 4. Lightbox Image Viewer
- Replaced `window.open` new-tab behavior with in-page modal overlay
- Fixed-position dark overlay, Esc to close, backdrop click to close, X button
- Body scroll lock via `document.body.style.overflow = 'hidden'`

### 5. Layout Fixes
- **Padding issue:** `research.css` line 482 has `img { margin: 1.5rem 0; }` — global rule. Override: `.portrait img, .story-photo img, .inline-photo img { margin: 0; }`
- **Float clearing:** Added `clear: both` to `.mini-timeline`, `.research-box`, `.student-msg` to prevent floated images from leaving empty space
- **Last Tao image:** Moved before the final paragraph so text wraps around it properly

## Fact-Checking Done

**Wang Hong burn story — VERIFIED TRUE:**
- 2007 article by 平乐县委宣传部 reporter 陶彩忠 (visited her family)
- Confirms: age 4, right arm, boiling water at hotel, skin graft in 3rd grade
- Parents brought textbooks to hospital bed, skipped two grades
- Entered Peking University at 16
- 2026 环球网 follow-up by same reporter confirms same facts

## Content Fixes Applied
- Removed "first Chinese citizen" claims (page is about Chinese ethnicity, not citizenship)
- Removed "(in plain English)" from all 4 research section headers
- Fixed Yau repetition (two consecutive paragraphs about father's death)
- All Yau image captions corrected and files renamed to match content

## Lessons Learned

1. **Write tool has a ~5000 char limit** — for large file creation, use Copy+Edit approach, not direct Write
2. **Bilibili `isOutside=true` is mandatory** for full player controls in iframe embeds
3. **Font-family order matters** — SimKai must be first in the chain for Chinese pages, not last
4. **`unicode-range` is page-specific** — use it on English pages (CJK only), omit it on Chinese pages (all text)
5. **Kaiti renders smaller than Georgia** — compensate with `html { font-size: 112%; }`
6. **research.css global `img { margin: 1.5rem 0; }`** affects all images — always override at page level for photo cards
7. **Self-contained folder export** — fix all `../` paths to `./` paths, copy only referenced images, remove cross-navigation links

## Image Inventory (19 files, all <100KB)

| Person | Files |
|--------|-------|
| Wang Hong | wang-hong-2025.jpg, wang-crm-portrait-2026.jpg, wang-nyu-icm-2026.jpg, wang-hong-2007-family.jpg |
| Deng Yu | deng-yu-uchicago.jpg, deng-icm-2026.jpg, deng-with-feng.jpg, deng-manuscript-1.jpg, deng-manuscript-2.jpg |
| Tao | tao-terence-child-erdos.jpg, tao-terence-icm2006.jpg, tao-2026-fireside.jpg, tao-teaching-2025.jpg, tao-with-students.jpg |
| Yau | yau-chalkboard-lecture.jpg, yau-1969-graduation.jpg, yau-chern-book.jpg, yau-america-award.jpg, yau-tsinghua-students.jpg |

## Bilibili Video IDs

| Person | BVID | AID | CID |
|--------|------|-----|-----|
| Wang Hong 1 | BV1Sbgt6pEYX | 116970548629912 | 40236155679 |
| Wang Hong 2 | BV1dTgx6fEQj | 116969944647983 | 40233206449 |
| Deng Yu 1 | BV1yvgx66ErM | 116969709768743 | 40233799430 |
| Deng Yu 2 | BV1xgg462EmK | 116969592325637 | 40250770183 |

## Next Steps
- Deploy `content/fields-medal/` folder to tehsib-org school website
- Consider creating a skill for "self-contained folder export" pattern (reusable for other pages)
- Temp folders (`deng-tao-temp`, `wang-temp`, `yau-temp`) still exist in kimi-claw source but were NOT committed
