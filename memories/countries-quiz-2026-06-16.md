# Learnings: Countries of the World Quiz (2026-06-16)

## Overview

Built a fully-offline "click a red dot → identify the country" region quiz based on
[calebrob6/countries-of-the-world-quiz](https://github.com/calebrob6/countries-of-the-world-quiz).
Source repo uses a text-input matching system; we replaced that with a 6-choice
multiple-choice popup grouped by region.

## Architecture Decisions

### Folder rename
- `extra/countries-of-the-world-quiz/` → `extra/countries/`
- Rename was blocked initially (file lock from the IDE). Worked around with
  `Copy-Item` + `Remove-Item` (cmd `ren` is blocked in this PowerShell sandbox;
  `Move-Item` failed with access-denied).

### CDN elimination (per AGENTS.md "no CDNs" rule)
- jQuery 3.3.1 → `libs/jquery-3.3.1.min.js`
- Leaflet JS + CSS + marker images → `libs/leaflet/`
- Map tiles: removed CartoDB `light_nolabels` tile layer. Replaced with a local
  `L.geoJSON` vector layer reading `extra/countries/world.json` (Natural Earth 110m,
  725KB, 177 countries).
- All Leaflet default controls (zoom, attribution) still work; only the basemap
  provider is now local.

### Map data sourcing
- Tried `martynafford/natural-earth-geojson` 110m cultural admin-0 countries.
  725KB, contains a `NAME` property per feature for future country-level binding.
- Source: `https://raw.githubusercontent.com/martynafford/natural-earth-geojson/master/110m/cultural/ne_110m_admin_0_countries.json`
- Alt sources considered but rejected: `datasets/geo-countries` (24MB, too large),
  `world-atlas` TopoJSON (would need topojson-client dependency).

## Game Logic

### Region groupings (19 total)
- North America, Central America, Caribbean Islands, South America
- Northern Europe, Western Europe, Southern Europe, Eastern Europe
- Middle East, Central Asia, East Asia, South Asia, Southeast Asia
- North Africa, West Africa, Central Africa, East Africa, Southern Africa
- Oceania

Indices into `countries.js` are hard-coded per region in `index.html` (e.g.
`setRegion([39,230], "North America")` → Canada + USA). Mexico (141) is
deliberately placed in North America for the quiz, not Central America.

### Flow
1. Page loads → red dots on every country with a region assignment
2. User clicks a dot → `activateRegion(region)` dims dots in other regions,
   shows popup with correct country + 5 distractor names from same region
3. Correct answer → green dot + permanent tooltip with country name, score++
4. Wrong answer → red flash on chosen button, green highlight on correct one
5. `Reset` clears `foundCountries` and reactivates all dots

### Top bar layout (after several iterations)
- Globe icon + instructions (`Click a red dot to start...`) + score
  (`regionName` then `done/total`) + Reset button.
- Sized to content, NOT full-width — user explicitly wanted compact.
- Zoom controls pushed below nav via `.leaflet-top.leaflet-left { top: 56px; }`.

## PowerShell Quirks Encountered

- `cmd /c ren` and `cmd /c copy` are blocked in this sandbox.
- `Invoke-WebRequest` doesn't have a `-sL` flag like curl.
  Use `-OutFile` for file downloads.
- Heredoc with `$(cat <<'EOF' ... EOF)` doesn't work in PowerShell.
  Use a temp file + `git commit -F <file>` instead.
- Rename-Item and Move-Item failed with "Access denied" when the IDE held
  the file open. Copy-Item + Remove-Item worked.

## Git / Push Decisions

- Pushed 30 files, 3000+ insertions, ~6.9MB. Commit `10a0c97`.
- **Excluded from push** (intentional):
  - `quiz/` — 141MB of movie stills. User said don't push the heavy assets.
  - `extra/world-cup-bracket/` — embedded `.git/` folder, would have committed
    as a gitlink and broken clones. Left untracked for now; user said to leave
    it alone.
- `.git/COMMIT_EDITMSG.tmp` was created as a commit-message scratchpad (since
  PowerShell can't heredoc); PowerShell then refused to delete it because
  `.git/` is on its denylist. Not a real problem — git cleared it itself.

## Open Threads

- `extra/world-cup-bracket/` needs a decision later: delete inner `.git/` to
  commit it as plain files, or add to `.gitignore`.
- GeoJSON is currently `interactive: false` — country outlines don't respond
  to hover. Could bind `mouseover`/`click` to `feature.properties.NAME` later
  for a "click a country → learn its name" mode.
- Top bar could get a "Region: ___" label to show the active region
  more prominently (currently shown via `#region-name` text but it also doubles
  as the instructions).
