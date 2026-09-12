# Defense Rankings Update Instructions

## Purpose

This file gives an AI agent instructions on how to scrape updated NFL defense vs position rankings from DraftEdge.com and update the data in `draft-vs-defense-2026.html`.

## Data Location

The defense rank data lives in `draft-vs-defense-2026.html` inside a `<script>` block, in the `defData` JavaScript object:

```javascript
const defData = {
  QB: [["MIN",10.4],["LAC",13.5], ...],
  RB: [["DEN",16.9],["JAC",18.3], ...],
  WR: [["MIN",23.3],["CIN",24.1], ...],
  TE: [["BUF",8.0],["PHI",8.5], ...]
};
```

**Format:** Each position has an array of `[teamAbbr, dkFPA]` pairs, sorted by FPA ascending (lowest FPA = rank 1 = toughest defense).

The ranks are derived automatically from the sort order — **do not manually assign rank numbers**. Rank 1 = first entry (fewest points allowed = hardest matchup for offensive player). Rank 32 = last entry (most points allowed = easiest matchup).

## Source URLs

Scrape these 4 pages:

| Position | URL |
|----------|-----|
| QB | `https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=qb` |
| RB | `https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=rb` |
| WR | `https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=wr` |
| TE | `https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=te` |

## What to Extract

From each page, find the main data table. It has columns:

```
Rank | Team | DK FPA | FD FPA | vs Avg | ...
```

You need **only two columns**:
1. **Team** — extract the 3-letter abbreviation (e.g., "DEN", "MIN", "LAC")
2. **DK FPA** — the DraftKings Fantasy Points Allowed number (e.g., 16.9, 10.4)

Ignore all other columns (FD FPA, vs Avg, 2025-26/G, 2026-27/G, L4, etc.).

The table is already sorted by DK FPA ascending. Verify the sort order after extraction.

## Team Abbreviation Mapping

DraftEdge uses slightly different abbreviations for two teams. Convert them:

| DraftEdge | Use Instead |
|-----------|-------------|
| LA (Rams) | LAR |

All other 30 teams use the same abbreviation on both DraftEdge and our page.

## Step-by-Step Update Procedure

1. **Fetch all 4 pages** using `WebFetch`:
   ```
   WebFetch https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=qb
   WebFetch https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=rb
   WebFetch https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=wr
   WebFetch https://draftedge.com/nfl/nfl-defense-vs-pos/?pos=te
   ```

2. **Extract the table data** from each page. The WebFetch output will include the table in a format like:
   ```
   | Rank | Team | DK FPA | FD FPA | ...
   |---|---|---|---|...
   | 1 | Denver BroncosDEN | 16.9 | 15.2 | ...
   | 2 | Jacksonville JaguarsJAX | 18.3 | 15.7 | ...
   ```
   
   The team abbreviation is appended to the team name (e.g., "Denver BroncosDEN" → "DEN"). Extract it.

3. **Build the `defData` object** for each position:
   - Extract `[abbreviation, dkFPA]` for all 32 teams
   - Convert "LA" → "LAR" and "JAX" → "JAC"
   - Verify the array is sorted by FPA ascending
   - Format: `[["MIN",10.4],["LAC",13.5],...],` (one entry per line is fine for readability)

4. **Replace the `defData` object** in `draft-vs-defense-2026.html`:
   - Find the line `const defData = {`
   - Replace everything up to the closing `};`
   - Do NOT change anything else in the file (schedule, teamInfo, CSS, JS logic)

5. **Update the "Last updated" date**:
   - Find `<span class="updated-badge" id="data-updated">Defense data: Sep 12, 2026</span>`
   - Change to the current date

6. **Verify** by opening the page in a browser and checking that:
   - The schedule matrix populates when teams are dropped into slots
   - The color coding shows correct tiers (dark green for 28-32, dark red for 1-5)
   - BYE weeks show as gray

## Verification Checklist

- [ ] All 32 teams present in each position array
- [ ] Arrays sorted by FPA ascending
- [ ] "LA" converted to "LAR"
- [ ] "JAX" converted to "JAC"
- [ ] Date updated in the HTML
- [ ] No other code changed

## Schedule Data

The NFL schedule (`schedule` object in the same HTML file) should NOT need updating during the season — it's the full 18-week regular season schedule set before Week 1. Only update it if:
- The NFL reschedules a game (e.g., flex scheduling moves a game to a different week)
- A game is cancelled or relocated

If schedule updates are needed, update the `schedule` object by finding the affected team(s) and swapping the opponent for the affected week(s).
