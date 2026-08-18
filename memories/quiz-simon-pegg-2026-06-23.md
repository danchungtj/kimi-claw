# Learnings: Simon Pegg Quiz Prep (2026-06-23)

## Overview

Second quiz prep session. Built a Simon Pegg-themed pub quiz study page following the Matt Damon workflow. The user wanted popular movies where Pegg is at least a co-star (no bit parts).

## Movie List

### Selected: 11 movies
1. Shaun of the Dead (2004) — Lead, 92% RT, Cornetto Trilogy #1
2. Mission: Impossible III (2006) — Supporting (Benji Dunn), 71% RT
3. Hot Fuzz (2007) — Lead, 91% RT, Cornetto Trilogy #2
4. Star Trek (2009) — Supporting (Scotty), 94% RT
5. Paul (2011) — Co-lead, 70% RT
6. Mission: Impossible - Ghost Protocol (2011) — Supporting, 94% RT
7. Star Trek Into Darkness (2013) — Supporting (Scotty), 84% RT
8. The World's End (2013) — Lead, 89% RT, Cornetto Trilogy #3
9. Mission: Impossible - Rogue Nation (2015) — Supporting, 94% RT
10. Star Trek Beyond (2016) — Supporting (Scotty, co-writer), 86% RT
11. Mission: Impossible - Fallout (2018) — Supporting, 97% RT

### Excluded (with reasons)
- **Run Fatboy Run** (2007) — Lead role but 60% RT, less well-known
- **Burke & Hare** (2010) — Lead but ~35% RT, critical flop
- **Hector and the Search for Happiness** (2014) — Lead but ~38% RT
- **Man Up** (2015) — Lead, 80% RT but less well-known
- **Absolutely Anything** (2015) — Lead but ~20% RT, terrible
- **Star Wars: The Force Awakens** (2015) — Bit part as Unkar Plutt (disguised)
- **Ready Player One** (2018) — Supporting but borderline significance
- **Rogue One** (2016) — Supporting but very brief role
- **Terminal** (2018) — Lead but obscure, poor ratings
- **Cloverfield Paradox** (2018) — Voice only (radio voice)

### Key Insight
Simon Pegg's filmography clusters around franchises: MI (5 films), Star Trek (3 films), Cornetto Trilogy (3 films). Quiz masters love franchise connections. Consider grouping franchise films as sections.

## Image Sourcing

### Source: IMDb API (api.imdbapi.dev)
- Same workflow as Matt Damon — worked perfectly again
- All 11 movies had sufficient still_frame images
- Downloaded 110 total stills (10 per movie, zero failures)
- Total size: 102MB (higher quality than Matt Damon set due to more 4K stills)
- MI III and Ghost Protocol had many 3840x2160 stills (4K!)
- Rogue Nation had one massive 4234x2818 still

### Improvements from Matt Damon session
- Filtered out portrait-oriented images (height/width > 1.2)
- Set minimum width to 800px (up from implicit)
- Sorted by resolution descending for best quality first
- All 10 images per movie succeeded (no timeouts or failures)

## Study Page
- Same format as Matt Damon: dark theme, gold accents, thumbnail grid, fullscreen overlay, arrow key navigation
- Works offline with relative paths
- 11 movies, 110 stills total

## Quiz Tips for Simon Pegg Specifically
- **Cornetto Trilogy** connection is essential quiz material (Shaun, Hot Fuzz, World's End)
- **Benji Dunn** across 5 MI films is a great "how many films" question
- **Scotty** in the Star Trek reboot trilogy — classic casting question
- **Co-writer credits** on Hot Fuzz, World's End, Star Trek Beyond, Paul — deeper trivia
- **Nick Frost partnership** across multiple films (Shaun, Hot Fuzz, World's End, Paul) is always quiz-worthy
- Pegg was originally considered for **Hobbit** roles but turned them down
- **Star Trek Beyond** screenplay credit is a surprising fact
