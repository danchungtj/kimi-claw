# Quiz Workflow Integration — 2026-06-16

## What We Did

Integrated Dan's self-contained pub quiz research system (`/quiz/`) into the broader kimi-claw `.agent/skills/` + `.agent/workflows/` framework. The quiz folder previously contained its own copy of skills, scripts, templates, memories, and agent instructions — all now absorbed into the canonical locations.

## New Skills Created

| Skill | Location | Purpose |
|---|---|---|
| `quiz-movie-research` | `.agent/skills/quiz-movie-research/SKILL.md` | Research filmography, filter by RT scores, role significance, produce curated movie list |
| `quiz-image-sourcing` | `.agent/skills/quiz-image-sourcing/SKILL.md` | IMDb API workflow (api.imdbapi.dev), download still frames, workarounds |
| `quiz-study-page-builder` | `.agent/skills/quiz-study-page-builder/SKILL.md` | Build interactive HTML study page with thumbnail grid, fullscreen overlay, arrow nav |

## Scripts & Templates Moved

| From | To |
|---|---|
| `quiz/scripts/fetch_images.py` | `.agent/skills/quiz-image-sourcing/scripts/` |
| `quiz/scripts/download_stills.py` | `.agent/skills/quiz-image-sourcing/scripts/` |
| `quiz/scripts/build_study_page.py` | `.agent/skills/quiz-image-sourcing/scripts/` |
| `quiz/scripts/requirements.txt` | `.agent/skills/quiz-image-sourcing/scripts/` |
| `quiz/templates/study-page.html` | `.agent/skills/quiz-study-page-builder/templates/` |

## New Workflow

- `.agent/workflows/quiz-pub-quiz-prep.md` — end-to-end checklist: research → download stills → build study page → capture learnings

## Memories Migrated

| From | To |
|---|---|
| `quiz/memories/api-notes.md` | `memories/quiz-api-notes.md` |
| `quiz/memories/2026-06-16-matt-damon-learnings.md` | `memories/quiz-matt-damon-2026-06-16.md` |

## Files Deleted (Redundant)

- `quiz/skills/`, `quiz/scripts/`, `quiz/templates/`, `quiz/memories/`
- `quiz/AGENTS.md`, `quiz/WORKFLOW.md`
- `quiz/config.json`, `quiz/README.md` (Matt Damon-specific, project complete)

## What Remains in `/quiz/`

- `matt-damon/` — 146 stills across 15 movies + `study.html` + `all_movies.json` + `movie_images_meta.json`

## AGENTS.md Updated

- Added "Quiz & Pub Trivia" skills section
- Added `/quiz/` to File Organization tree
- Documented skill paths and workflow reference

## Key Decisions

1. `/quiz/` stays as a top-level folder (alongside `/books/`, `/philosophers/`) — not inside `/research/`
2. Quiz workflow skills/scripts follow the same `.agent/skills/` pattern as book-research, philosophy-research, etc.
3. `config.json` deleted because it was Matt Damon-specific; new quizzes will create fresh configs from scratch

## API Notes Key Takeaway

- IMDb API (`api.imdbapi.dev`) is the primary image source — free, no auth, best coverage
- Critical workaround: `User-Agent: curl/8.0` header required when calling from Python; use `curl` subprocess instead of `urllib`
- Search endpoint is Cloudflare-blocked from scripts — look up IMDb IDs via web search instead
- Rate limit: 0.3–0.5 second delays between requests
- Sort stills by `width × height` descending for highest resolution
