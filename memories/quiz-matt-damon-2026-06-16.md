# Learnings: Matt Damon Quiz Prep (2026-06-16)

## Overview

First quiz prep session. Built the entire workflow from scratch for a Matt Damon-themed pub quiz. The user wanted to study lesser-known Damon movies they weren't familiar with.

## Movie List Decisions

### Original list provided by user: 22 movies
### Final study list: 15 movies

**Filtered out (7 movies):**
- **Glory Daze** (43% RT, negligible release, minor role)
- **Jersey Girl** (42% RT, cameo in a flop)
- **Eurotrip** (47% RT, cameo — though "Scotty Doesn't Know" is iconic)
- **Brothers Grimm** (38% RT, critical and commercial flop)
- **Zero Theorem** (49% RT, minor role in a Terry Gilliam film)
- **Monuments Men** (30% RT, critically panned)
- **Jay and Silent Bob Strike Back** (52% RT, user explicitly excluded despite being above 50%)

**Added back by user:**
- **Legend of Bagger Vance** (43% RT, below the 50% threshold but user wanted it)

### Key Insight
The user wanted a mix of: above-50% rated movies PLUS specific movies they wanted to include regardless of rating. The filtering criteria should be a starting recommendation, not a hard rule. Always let the user override.

## Image Sourcing

### Source Used: IMDb API (api.imdbapi.dev)
- Worked excellently — free, no auth needed, great coverage
- All 15 movies had still_frame images available
- Downloaded 146 total stills across 15 movies (9-10 per movie)

### Coverage by Movie
| Movie | Available Stills | Downloaded | Notes |
|---|---|---|---|
| Mystic Pizza | 40 | 9 | 1 timeout on download |
| Field of Dreams | 34 | 10 | Good coverage |
| Geronimo | 11 | 10 | Limited but adequate |
| Courage Under Fire | 23 | 10 | Good coverage |
| Legend of Bagger Vance | 30 | 10 | Surprisingly good |
| Stuck on You | 10 | 9 | Limited, 1 failed (too small) |
| Good Shepherd | 37 | 9 | 1 timeout |
| Invictus | 31 | 10 | Good coverage |
| Green Zone | 28 | 10 | Good coverage |
| Contagion | 35 | 10 | Excellent coverage |
| We Bought a Zoo | 14 | 10 | Good coverage |
| Thor: Ragnarok | 16 | 10 | Good (mostly film stills, not Damon-specific) |
| Thor: Love and Thunder | 27 | 10 | Excellent (publicity photos, high-res) |
| Deadpool 2 | 23 | 10 | Good coverage |
| Stillwater | 45 | 9 | Excellent, 1 timeout |

### Issues Encountered
1. Python `urllib` got 403 from the API — had to use `User-Agent: curl/8.0` header
2. Python `urllib` had SSL errors on 2 movies — `curl` subprocess worked fine
3. 3 individual image URLs timed out during download — script handled gracefully
4. Some images from older movies had lower resolution (800px range)

### Alternative Sources Checked
- **film-grab.com**: Only had 4 of 15 movies. Good for visually notable films but limited coverage.
- **movie-screencaps.com**: Only had 2 of 15 movies. Good for blockbusters.
- **shotdeck.com**: Returned 403 — would need paid access.
- **movie-stills.com, thehdscreen.com**: Both dead sites (DNS failure).

## Study Page

- Built a single-file HTML page with all 146 images
- Features: thumbnail grid, fullscreen overlay, arrow key navigation
- Dark theme with gold accents
- Works offline (all images local, relative paths)
- User was happy with the result

## What to Improve Next Time

1. **Filter out portrait-oriented images** — poster-style stills (taller than wide) aren't great for a widescreen study grid
2. **Add face detection** — for quiz prep, stills showing the actor's face are more useful than landscape shots
3. **Try pagination** — for movies with many stills, fetch page 2 to get more variety
4. **Pre-filter by minimum resolution** — skip anything under 800px wide
5. **Consider grouping Thor movies** — Ragnarok and Love & Thunder are thematically linked; could be one section

## Quiz Tips for Matt Damon Specifically

- Quiz masters love the **unexpected cameo** questions (Thor, Deadpool 2)
- **Courage Under Fire** weight loss is a classic trivia fact
- **Invictus Oscar nomination** is always fair game
- **Contagion's COVID relevance** makes it timely quiz material
- **"Dickie Greenleaf" pseudonym in Deadpool 2** is a deep-cut trivia question (references Talented Mr. Ripley)
- **Bourne franchise** wasn't on this list but would be essential for any Damon quiz
