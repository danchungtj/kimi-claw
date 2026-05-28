# Wuhan Changjin Photonics Research - 2026-05-28

## What was researched

**IPO Prospectus fact-checking** for 武汉长进光子技术 (688635):
- Verified Huawei's "Special rights terminated" (March 2023)
- Confirmed defense/military revenue status: "尚未形成有效支撑" (not yet formed effective support)
- Identified US Entity List risk for Raycus (锐科激光) and Customer B (military)

**Key finding**: Research page needed direct prospectus quotes to substantiate claims.

## What was created

### Files Modified
1. `research/wuhan-changjin-photonics-hold.html` (English)
   - Added Huawei "Special rights terminated" quote
   - Added defense revenue status quote
   - Added US Entity List risk warning

2. `research/wuhan-changjin-photonics-hold-zh.html` (Chinese)
   - Same updates with Chinese translations
   - Fixed Kaiti font loading (simkai.ttf from /fonts/)

### Scripts Organized
Canonical `/scripts/` folder established:
| Script | Purpose |
|--------|---------|
| `compress.py` | Compress images to <100KB |
| `replicate_generate.py` | Single image via Replicate |
| `replicate_batch.py` | Batch images via Replicate |
| `translate.py` | Chunked translation with resume |

Deleted duplicates from root and skill subfolders.

### AGENTS.md Updates
- Added `/scripts/` section with canonical location rules
- Added hard rule: "All scripts must be in `/scripts/`"
- Added hard rule: "Chinese research pages must use Kaiti font"

## What was learned

1. **Prospectus quotes strengthen research credibility** - Direct quotes from IPO prospectus are better than paraphrased claims

2. **Chinese fonts need explicit @font-face declaration** - Cannot rely on system fonts; must load simkai.ttf from /fonts/

3. **Script sprawl is a problem** - Multiple copies of similar scripts (replicate, wavespeed, compress) scattered across root and skill folders causes confusion. Canonical /scripts/ folder is the solution.

4. **AGENTS.md is the single source of truth** - Hard rules go there, not just in skill documentation

## Recurring patterns identified

1. **Prospectus fact-checking** → Could use a skill for this
2. **Bilingual research page updates** → Both EN/ZH versions need parallel updates
3. **Font verification for Chinese pages** → Ensure simkai.ttf is loaded

## Git History
- `dd94e14` - Add prospectus quotes (English + Chinese)
- `aa9bc35` - Organize scripts in /scripts/ folder
