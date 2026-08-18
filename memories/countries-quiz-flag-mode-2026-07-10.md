# Countries Quiz — Flag Mode MVP

Date: 2026-07-10  
Commit: `ca83f9c0cc008018d2c9ae59dec1d6bd14f9bf2a`

## What was researched

- Mapped 245 quiz countries to ISO 3166-1 alpha-2 codes using the `mledoze/countries` dataset plus manual aliases for common names (`United States` → `us`, `United Kingdom` → `gb`, `Russia` → `ru`, etc.).
- Audited user-provided SVG flag pack: all 245 quiz countries have matching `<code>.svg` files, 0 missing.

## What was created

- `extra/countries/index.html` — added second quiz mode. Users click a country marker, see the country name, then choose the correct flag from SVG options.
- `extra/countries/verify_flags.html` — "Flag Key" study page. Shows all flags grouped by quiz region (North America, Caribbean Islands, East Africa, etc.) with a country-name/region filter. Linked from the quiz top bar; opens in a new tab.
- `extra/countries/country_codes.json` — name-to-ISO mapping consumed by both the quiz and Flag Key.
- `extra/countries/scripts/` — utility scripts moved here:
  - `audit_flags.py` — verify flag coverage
  - `build_country_codes.py` — regenerate `country_codes.json`
  - `countries_to_json.py` — regenerate `countries.js` from source data
- Updated `extra/countries/README.md` and `.gitignore`.

## What was cleaned up

- Removed generated PNG flags.
- Removed obsolete `prepare_flags.py`.
- Removed downloaded source archives and temp folders (`country-flags.zip`, `mledoze-countries.zip`, `temp_flags/`, `temp_countries/`).
- Removed 9 unused subregion SVGs (`bq`, `cw`, `gb-eng`, `gb-nir`, `gb-sct`, `gb-wls`, `ss`, `sx`, `xk`).

## What was learned

- SVG flags are preferable to raster PNGs for this use case: crisp at any size, smaller or comparable file size, and no conversion errors (the first pack had a malformed `gu.svg`).
- The user's own flag pack was already ISO-coded, so visual verification was unnecessary; an audit script was enough.
- Region groupings in `index.html` are hard-coded arrays of `countries.js` indices; any new country must be added both to `countries.js` and to the region arrays in `index.html`.

## Next steps / follow-up angles

- Add scoring persistence or a "streak" counter.
- Allow keyboard shortcuts for the flag choices.
- Consider a "hard mode" with more flag distractors.
