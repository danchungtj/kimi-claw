# Countries of the World Quiz

An interactive map quiz built with vanilla HTML/CSS/JS and [Leaflet](https://leafletjs.com/). All dependencies are loaded from the repository's `/libs` folder — no CDN required.

## Game modes

- **Name** — click a country marker and choose the correct country name from the buttons.
- **Flag** — click a country marker (the name is shown) and choose the correct flag from the choices.

Toggle modes with the **Name | Flag** buttons in the top bar. Switching regions resets the active region so you can pick a new one.

## Flag Key

A **Flag Key** study page is linked from the quiz top bar. It opens in a new tab and shows every flag grouped by the same quiz regions, with a search filter.

## File layout

| File | Purpose |
|------|---------|
| `index.html` | Main quiz app |
| `verify_flags.html` | Flag Key study page |
| `countries.js` | Country coordinates and accepted names |
| `country_codes.json` | Country name → ISO alpha-2 code mapping for flag filenames |
| `world.json` | GeoJSON borders for the map background |
| `flags/*.svg` | SVG flag images (named by ISO alpha-2 code) |
| `scripts/countries_to_json.py` | Regenerates `countries.js` from source data |
| `scripts/build_country_codes.py` | Regenerates `country_codes.json` from `countries.js` and the mledoze dataset |
| `scripts/audit_flags.py` | Checks that every quiz country has a matching SVG flag |

## Running locally

Open `index.html` in a browser. The app fetches `world.json` and `country_codes.json` relative to the page, so serve it from a local web server if you hit CORS issues (for example, `python -m http.server 8000` from this folder).

## How country names are matched

Each entry in `countries.js` has the format `[Latitude, Longitude, Name 1, Name 2, ..., Name n]`. The quiz accepts any of `Name 1` through `Name n` (case-insensitive). Add aliases by appending them to the country entry.

## Flags

Flags are SVG images from an open flag icon set. The app looks up a country by its ISO alpha-2 code in `country_codes.json` and loads `flags/<code>.svg`.
