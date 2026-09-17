# Defense Rankings Update Instructions

## Purpose

This file gives an AI agent instructions on how to scrape updated NFL defense vs position rankings from DraftEdge.com and update the data in `draft-vs-defense-2026.html`.

## Data Location

The defense rank data lives in `draft-vs-defense-2026.html` inside a `<script>` block, in the `defData` JavaScript object:

```javascript
const defData = {
  QB: [["MIN",10.4],["LAC",13.5], ...],
  RB: [["DEN",16.9],["JAX",18.3], ...],
  WR: [["MIN",23.3],["CIN",24.1], ...],
  TE: [["BUF",8.0],["PHI",8.5], ...],
  DEF: [["DEN",1],["GB",2], ...]
};
```

**Format:** Each position has an array of `[teamAbbr, dkFPA]` pairs, sorted by FPA ascending (lowest FPA = rank 1 = toughest defense).

The ranks are derived automatically from the sort order — **do not manually assign rank numbers**. Rank 1 = first entry (fewest points allowed = hardest matchup for offensive player). Rank 32 = last entry (most points allowed = easiest matchup).

**DEF is different:** The DEF entry uses an inverted rank (1-32) instead of FPA values. See the DEF section below.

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

All other 30 teams use the same abbreviation on both DraftEdge and our page. Jacksonville is "JAX" everywhere.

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
   - Convert "LA" → "LAR"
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

- [ ] All 32 teams present in each position array (QB, RB, WR, TE, DEF)
- [ ] QB/RB/WR/TE arrays sorted by FPA ascending
- [ ] DEF array sorted by inverted rank ascending (1-32)
- [ ] "LA" converted to "LAR"
- [ ] DEF ranks inverted from Athlon (Athlon 1 → our 32, Athlon 32 → our 1)
- [ ] Date updated in the HTML
- [ ] No other code changed

---

## DEF Position — Updating DST Rankings (Athlon Sports)

The DEF position uses a **different source** than QB/RB/WR/TE. DraftEdge does not have a DST vs position page, so we use Athlon Sports instead.

### Source URL

```
https://athlonsports.com/fantasy/2026-fantasy-football-strength-of-schedule
```

### What to Extract

On the Athlon page, each NFL team has a schedule table with columns:

```
Week | Team |  | Opp | QB | RB | WR | TE | PK | DT
```

The **DT** column is what we need. It represents how easy it is for a DST (defense/special teams) to score fantasy points against that opponent's offense.

- Athlon DT rank **1** = easiest (opposing offense gives up the MOST fantasy points to defenses)
- Athlon DT rank **32** = hardest (opposing offense gives up the FEWEST fantasy points to defenses)

### Inversion Required

Our page uses rank 1 = hardest (red/avoid) and rank 32 = easiest (green). Athlon uses the opposite. **You must invert:**

```
stored_rank = 33 - athlon_rank
```

Examples:
- Athlon rank 1 (CIN, easiest for DEF) → stored as 32 (green/easy)
- Athlon rank 32 (DEN, hardest for DEF) → stored as 1 (red/avoid)
- Athlon rank 16 (SEA, average) → stored as 17 (neutral)

### How to Extract

Each team's offense has ONE DT rank. You can extract it from any opponent's schedule — the rank is consistent across all teams. For example, LAC's offense DT rank is 5 (from Athlon), so when ANY team plays LAC, the DEF rank for that matchup uses `33 - 5 = 28`.

**Procedure:**

1. **Fetch the Athlon page** using `WebFetch`:
   ```
   WebFetch https://athlonsports.com/fantasy/2026-fantasy-football-strength-of-schedule
   ```

2. **Find the DT rank for each of the 32 teams.** The page is long (32 team schedules). You may need to read the full output from a temp file. Each team's schedule table has a "DT" column — pick any week's value for a given opponent to determine that opponent's DT rank. The value is the same every week for the same opponent.

3. **Build the DEF array.** For each team, compute `33 - athlon_DT_rank` and create an entry `[teamAbbr, invertedRank]`. Sort the array by inverted rank ascending (1 first = hardest, 32 last = easiest).

   Example:
   ```
   DEN: Athlon 32 → inverted 1
   GB:  Athlon 31 → inverted 2
   CIN: Athlon 1  → inverted 32
   ```

4. **Replace the `DEF:` line** in the `defData` object in `draft-vs-defense-2026.html`:
   ```javascript
   DEF: [["DEN",1],["GB",2],["CHI",3], ..., ["CIN",32]]
   ```

5. **Update the date** in the subtitle and the `"Last updated"` badge.

### Athlon Abbreviation Mapping

Athlon uses the same abbreviations as our page (JAX, LAR, etc.). No conversion needed.

### Quick Reference: Athlon DT Ranks (Pre-Season 2026)

These are the Athlon DT ranks (before Week 1). They will shift as games are played. Use these to verify your extraction:

| Team | Athlon DT | Inverted |
|------|-----------|----------|
| CIN  | 1         | 32       |
| MIN  | 2         | 31       |
| LV   | 3         | 30       |
| TEN  | 4         | 29       |
| LAC  | 5         | 28       |
| CLE  | 6         | 27       |
| ARI  | 7         | 26       |
| NYJ  | 8         | 25       |
| NO   | 9         | 24       |
| NYG  | 10        | 23       |
| MIA  | 11        | 22       |
| NE   | 12        | 21       |
| BAL  | 13        | 20       |
| KC   | 14        | 19       |
| CAR  | 15        | 18       |
| ATL  | 16        | 17       |
| SEA  | 17        | 16       |
| IND  | 18        | 15       |
| WAS  | 19        | 14       |
| JAX  | 20        | 13       |
| SF   | 21        | 12       |
| TB   | 22        | 11       |
| BUF  | 23        | 10       |
| DET  | 24        | 9        |
| LAR  | 25        | 8        |
| HOU  | 26        | 7        |
| DAL  | 27        | 6        |
| PHI  | 28        | 5        |
| PIT  | 29        | 4        |
| CHI  | 30        | 3        |
| GB   | 31        | 2        |
| DEN  | 32        | 1        |

## Schedule Data

The NFL schedule (`schedule` object in the same HTML file) should NOT need updating during the season — it's the full 18-week regular season schedule set before Week 1. Only update it if:
- The NFL reschedules a game (e.g., flex scheduling moves a game to a different week)
- A game is cancelled or relocated

If schedule updates are needed, update the `schedule` object by finding the affected team(s) and swapping the opponent for the affected week(s).
