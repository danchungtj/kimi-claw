# Quiz Movie Research

## Purpose

Given an actor, director, or theme for a pub quiz, research their filmography and produce a curated list of movies worth studying. The goal is to help the quiz-goer recognize movies visually (from stills/screenshots) and know key facts about each one.

## When to Use

- User provides a list of movies they want to study
- User names an actor/director/theme and wants you to research the filmography
- User says they're unfamiliar with certain movies and need quiz prep

## Process

### Step 1: Gather the Movie List

If the user provides a list, use it directly. If they name a theme:
1. Research the full filmography (web search, Wikipedia, IMDb)
2. Identify which movies the user is unfamiliar with (ask if unclear)
3. Focus on those unfamiliar titles

### Step 2: Research Each Movie

For each movie, gather these data points:

| Data Point | Why It Matters |
|---|---|
| **Title & Year** | Basic identification |
| **Rotten Tomatoes score** | Critical reception — quiz questions often reference "critically acclaimed" or "poorly received" |
| **IMDb rating** | Audience reception |
| **Box office** | Hit or flop — common quiz trivia |
| **The person's role** | Lead, supporting, cameo, or extra — determines quiz relevance |
| **Cultural significance** | Awards, famous quotes, memes, historical context |
| **Director** | Often relevant for quiz questions |
| **Notable co-stars** | Cross-referencing with other actors is common quiz material |

### Step 3: Filter Recommendations

Present three categories to the user:

**KEEP** — Movies that are likely to appear in quiz questions:
- Well-rated (>50% RT)
- Culturally significant regardless of rating
- The person has a meaningful role (lead or significant supporting)
- Famous for any reason (quotes, scenes, awards, controversy)

**FILTER OUT** — Movies unlikely to be quiz material:
- Poorly rated (<50% RT) AND no cultural significance
- Box office bombs with no lasting impact
- Trace cameos or uncredited extras (unless the cameo itself is famous)
- Movies so obscure that quiz masters wouldn't expect knowledge of them

**BORDERLINE** — Flag for user decision:
- Mixed reviews (around 50% RT)
- The person has a notable but small role
- Cult movies that might or might not be quiz material

### Step 4: Present & Get Approval

Show the user a clear table with your recommendations and reasoning. Let them:
- Approve the filter list as-is
- Add back movies you filtered out
- Remove movies you wanted to keep
- Override any of your recommendations

### Step 5: Save to config.json

Once approved, update the quiz `config.json` with the final movie list. Each entry needs:
```json
{
  "key": "snake_case_title_year",
  "title": "Display Title",
  "year": 2024,
  "imdb_id": "tt1234567",
  "rt_score": 75,
  "role_note": "Brief note about the person's role and quiz-relevant context.",
  "dir_name": "snake_case_title_year"
}
```

## Finding IMDb IDs

IMDb IDs follow the format `tt` + 7 digits. Methods to find them:

1. **Web search**: Fastest and most reliable. Search `"Movie Title Year" site:imdb.com`
2. **Known IDs**: For famous movies, you may already know the ID
3. **Browser**: Navigate to imdb.com and extract from the URL
4. **API search**: `GET https://api.imdbapi.dev/search/titles?q=movie+name` (may be Cloudflare-blocked from scripts)

## Role Classification Guide

| Role Type | Quiz Relevance | Examples |
|---|---|---|
| **Lead** | Essential — almost certainly quiz material | Matt Damon in Good Will Hunting, The Bourne Identity |
| **Major Supporting** | High — likely quiz material | Matt Damon in Courage Under Fire, Invictus |
| **Minor Supporting** | Medium — possible quiz material | Matt Damon in Geronimo |
| **Famous Cameo** | Medium-High — the cameo itself is trivia | Matt Damon in Thor: Ragnarok, Deadpool 2 |
| **Brief Cameo** | Low — unless well-known | Matt Damon in Jay and Silent Bob Strike Back |
| **Uncredited Extra** | Very Low — skip unless famous | Matt Damon in Field of Dreams |
| **One-line role** | Very Low — skip | Matt Damon in Mystic Pizza |

## Tips from Past Quizzes

- Quiz masters love asking about **unexpected roles** (e.g., "Which Marvel movie does Matt Damon cameo in?")
- **Award nominations** are always quiz material (Oscar, Emmy, Golden Globe)
- **Box office bombs** with famous casts make good trivia ("Which $100M Matt Damon movie earned only $35M?")
- **Director collaborations** are common questions ("Which director worked with Matt Damon on both Green Zone and the Bourne films?")
- Include the **year** — "In what year was X released?" is a classic quiz question
