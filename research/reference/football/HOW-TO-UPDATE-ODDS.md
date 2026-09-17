# How to Update NFL Schedule Odds

This guide explains how to update the spreads and over/under totals on the 2026 NFL Schedule Grid page.

## File Architecture

| File | Purpose | Edit this? |
|------|---------|------------|
| `nfl-schedule-2026.html` | Page layout, CSS, rendering logic, filters | No — only edit if changing UI/features |
| `nfl-2026-data.js` | All game data: teams, schedule, spreads, O/U, TV | **Yes — this is the only file you edit to update odds** |

The HTML loads the data file via `<script src="nfl-2026-data.js">` before running its rendering logic. You never need to touch the HTML to update odds.

## Data Format

Each game is an array with exactly 10 fields:

```javascript
[week, day, date, time, awayAbbr, homeAbbr, homeSpread, overUnder, tvNetwork, notes]
```

| Index | Field | Type | Example | Notes |
|-------|-------|------|---------|-------|
| 0 | week | number | `1` | 1-18 |
| 1 | day | string | `"Sun"` | Wed/Thu/Fri/Sat/Sun/Mon |
| 2 | date | string | `"Sep 13"` | Month + day |
| 3 | time | string | `"1:00 PM"` | Eastern time, or `"TBD"` |
| 4 | away | string | `"NE"` | Team abbreviation |
| 5 | home | string | `"SEA"` | Team abbreviation |
| 6 | **homeSpread** | number | `-4.5` | **Negative = home favored. Positive = home underdog. 0 = pick'em.** |
| 7 | **overUnder** | number | `45.5` | Total points expected |
| 8 | tv | string | `"NBC"` | Broadcast network |
| 9 | notes | string | `"Melbourne"` | International location, holiday, or empty `""` |

## What to Update

**Only update index 6 (homeSpread) and index 7 (overUnder).** Leave all other fields unchanged.

### Spread convention

Spreads are from the **home team's perspective**:
- `-4.5` means the home team is favored by 4.5 points
- `+3` means the home team is a 3-point underdog
- `0` means pick'em (no favorite)

Example: `[1,"Wed","Sep 9","8:20 PM","NE","SEA",-4.5,45.5,"NBC",""]`
- Seattle (home) is favored by 4.5
- New England (away) is a 4.5-point underdog
- The over/under is 45.5 total points

### International games

International games use `"vs"` in the display instead of `"@"` — this is handled automatically by the rendering logic when the notes field contains a location name. The spread is still from the "home" team's perspective (the team listed second), even though the game is at a neutral site.

## Where to Find Current Odds

| Source | URL | Notes |
|--------|-----|-------|
| DraftKings | `https://sportsbook.draftkings.com/leagues/football/nfl` | Most current US lines |
| FanDuel | `https://sportsbook.fanduel.com/sports/navigation/ff.nfl` | Check for line movement |
| hittingpaydirt | `https://hittingpaydirt.com/2026-complete-nfl-season-lined/` | Season look-ahead lines (opening) |
| Vegas Insider | `https://www.vegasinsider.com/nfl/odds/las-vegas/` | Consensus Vegas lines |
| CBS Sports | `https://www.cbssports.com/nfl/feature/gambling/odds/` | Line movement history |

**Pick one consistent source** and note it in the odds-source note on the page. If mixing sources, note which source was used and the date.

## Step-by-Step Update Process

1. **Open `nfl-2026-data.js`** — not the HTML file
2. **Find the week(s)** you want to update using the `// === WEEK N:` comment headers
3. **Match the game** by looking at the away team (index 4) and home team (index 5)
4. **Update homeSpread** (index 6) and **overUnder** (index 7) — change only those two numbers
5. **Do not add or remove commas, quotes, or brackets** — just swap the numbers
6. **Save the file**
7. **Reload `nfl-schedule-2026.html`** in the browser to verify

## Example: Updating a Single Game

Before (Week 1, NE @ SEA, opening line):
```javascript
[1,"Wed","Sep 9","8:20 PM","NE","SEA",-4.5,45.5,"NBC",""],
```

After (line moved to SEA -6, O/U 44):
```javascript
[1,"Wed","Sep 9","8:20 PM","NE","SEA",-6,44,"NBC",""],
```

Only two values changed: `-4.5` → `-6` and `45.5` → `44`.

## Common Pitfalls

- **Do NOT put quotes around numbers.** Spreads and O/U are numeric, not strings. Use `-4.5`, not `"-4.5"`.
- **Do NOT add trailing commas** after the last game in the array.
- **Do NOT change team abbreviations.** Use exactly the abbreviations defined in the TEAMS constant at the top of the file.
- **Do NOT reorder games** within a week — the schedule order matters for display.
- **Do NOT edit `nfl-schedule-2026.html`** to change odds. The HTML file contains only rendering logic, not data.

## Team Abbreviation Reference

```
NE  New England      NYJ NY Jets        BUF Buffalo       MIA Miami
BAL Baltimore        CIN Cincinnati     CLE Cleveland     PIT Pittsburgh
HOU Houston          IND Indianapolis   JAX Jacksonville  TEN Tennessee
DEN Denver           KC  Kansas City    LV  Las Vegas     LAC LA Chargers
DAL Dallas           NYG NY Giants      WAS Washington     PHI Philadelphia
CHI Chicago          DET Detroit        GB  Green Bay     MIN Minnesota
ATL Atlanta          CAR Carolina       NO  New Orleans   TB  Tampa Bay
ARI Arizona          SF  San Francisco  SEA Seattle       LAR LA Rams
```

## Verification Checklist

After updating odds, verify:
- [ ] Page loads without console errors (open DevTools → Console)
- [ ] Grid renders all 272 games (check stats bar shows "272 total games")
- [ ] Updated games show new spread/O/U values in their cards
- [ ] No cards appear blank or broken
- [ ] Filter buttons still work (click "Big Spreads (7+)" to see if updated spreads moved games in/out of this filter)
