# World Cup 2026 Bracket Predictor — Mobile UX Iteration

**Date:** 2026-06-27
**Project:** `extra/world-cup-bracket/index.html`
**Context:** TEHS/Tianjin Animal Shelter fundraiser. Single-file static HTML/CSS/JS knockout bracket predictor for the FIFA World Cup 2026.

---

## What Was Done

Iterative mobile-first polish of the bracket UI based on phone testing.

### 1. Mobile layout: scrollable groups of four
- Converted each Round-of-32 → R16 → QF chain into horizontally scrollable `.bracket-block-big` blocks.
- Increased font sizes, team pill heights, and tap targets so finger selection is easier.
- Added a visible, lighter scrollbar (`scrollbar-color: #7d7d7d #222`) so users know they can swipe.

### 2. Scroll hint
- Started as a centered absolute overlay → moved to static pill above the bracket block so it doesn't cover match cards.
- Text changed to white for readability.
- Font size increased for older eyes / small screens.

### 3. Tiebreaker
- Changed from "total shots of losing team" to a free-form score prediction.
- Example `e.g. 3-2` moved into the label; input left blank.
- Input made wider/larger for easier typing.
- Font size of tiebreaker instructions increased.

### 4. SF1 navigation aid
- Added a one-time auto-focus when the R1-side QF (M98) is filled but SF1 (M101) is still unpicked.
- SF1 card blinks gold and scrolls into center view once.
- Added an all-caps hint below the SF1 card: "FILL IN BRACKET R1 BELOW FIRST" with a down arrow, visible until R1 QF is decided.

### 5. Validation
- Create Image now checks if all 31 matches are picked and shows a toast: "Select winners for all the matches!" if not.

### 6. Header polish
- Increased the yellow header title font size.
- Added `<br>` in Round-of-32 group headers so the match-mapping text wraps on phones.

### 7. Hard rule added to AGENTS.md
- Do not delete temporary scripts or JSON files during active development; only clean up when creating memories or after final MVP. This avoids IDE confirmation prompts that block iterative phone testing.

---

## Key Code Patterns

- `winners` object keyed by match id stores `slot0`, `slot1`, and `winner`.
- `clearDownstream(matchId)` recursively invalidates dependent picks.
- `buildBlock(r32Ids, r16Ids, qfIds, bigFirst)` renders each group-of-four block.
- `sf1Nudged` boolean ensures the SF1 auto-scroll/focus happens only once.
- `countPicks()` checks completeness before image export.

---

## What Was Learned

- Phone testing exposes tap-target and readability issues that desktop preview misses.
- Absolute overlays for hints can obscure interactive content; static placement is safer.
- Iterative push/test cycles are essential for mobile UX; temporary helper files should stay until the task is complete.
- VPN matters for Git pushes from this environment; need to retry after switching.

---

## Files Changed

- `extra/world-cup-bracket/index.html` (primary app)
- `AGENTS.md` (new cleanup rule)

---

## Next Steps

- Replace placeholder teams with final FIFA 2026 R32 qualifiers once draw is complete.
- Re-enable inline SVG flags when real team list is locked.
- Test image export on actual phones to verify save/share instructions render clearly.
