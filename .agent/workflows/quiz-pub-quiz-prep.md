# Pub Quiz Movie Study Prep Workflow

## Purpose

Build a visual movie study guide for pub quizzes. When the user tells you about a new quiz theme (e.g., "actor X", "director Y", "genre Z"), follow this workflow to produce a study page with movie stills.

## Quick Start Checklist

1. [ ] Read `skills/quiz-movie-research/SKILL.md`
2. [ ] Read `skills/quiz-image-sourcing/SKILL.md`
3. [ ] Read `memories/quiz-api-notes.md` for latest API tips
4. [ ] Get the user's movie list or theme
5. [ ] Research and filter movies → save to `quiz/config.json`
6. [ ] Look up IMDb IDs for all movies
7. [ ] Run `skills/quiz-image-sourcing/scripts/fetch_images.py` with the movie list
8. [ ] Run `skills/quiz-image-sourcing/scripts/download_stills.py` to download stills
9. [ ] Run `skills/quiz-image-sourcing/scripts/build_study_page.py` to generate the study page
10. [ ] Present the study page to the user
11. [ ] Capture learnings in `memories/quiz-{theme}-{date}.md`

## Prerequisites

- Python 3.x (uses only standard library — no pip installs)
- `curl` on PATH
- A list of movies related to the quiz theme

## Phase 1: Movie Research & Filtering

**Goal**: Produce a curated list of movies worth studying.

### Input
The user provides either:
- A list of specific movies they want to study
- An actor/director/theme name (you research the filmography)

### Process
1. For each movie, gather: title, year, Rotten Tomatoes score, IMDb rating, box office, cultural significance, and role type.
2. Present a filtering recommendation to the user.
3. User approves or modifies the list.

### Output
- Final movie list saved to the quiz `config.json`.

## Phase 2: Image Sourcing & Download

**Goal**: Download 10 high-resolution still frames per movie.

### Process
1. Run `fetch_images.py` — queries IMDb API for each movie's images, filters to `still_frame`, sorts by resolution.
2. Run `download_stills.py` — downloads the top 10 stills per movie via curl.
3. Images saved to `quiz/{theme}/` subdirectories.
4. Metadata saved to `quiz/{theme}/all_movies.json`.

### API Details
- Endpoint: `GET https://api.imdbapi.dev/titles/{imdb_id}/images?pageSize=50`
- No authentication required
- Must set `User-Agent: curl/8.0` header
- See `memories/quiz-api-notes.md` for latest workarounds

## Phase 3: Study Page Generation

**Goal**: Build an interactive HTML page with all stills for visual study.

### Process
1. Run `build_study_page.py` — reads config and all_movies.json, injects data into the template.
2. Output goes to `quiz/{theme}/study.html`.

### Study Page Features
- Big thumbnail grid organized by movie (chronological order)
- Click any thumbnail → fullscreen overlay
- Arrow key navigation, on-screen buttons
- Movie metadata and role notes displayed
- Works fully offline

## Phase 4: Learning Capture

1. Create a memory entry: `memories/quiz-{theme}-{date}.md`
2. Update `memories/quiz-api-notes.md` with any new API discoveries.

### What to Capture
- API changes or new endpoints discovered
- Movies that were harder to find images for and why
- Workflow steps that were slow or could be automated further
- User feedback on the study page or filtering
- New sources discovered and their coverage
