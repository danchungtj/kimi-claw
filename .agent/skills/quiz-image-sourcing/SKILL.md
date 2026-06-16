# Quiz Image Sourcing

## Purpose

Download high-resolution still frame screenshots from movies using the IMDb API (imdbapi.dev). These stills are used to build a visual study page for quiz preparation.

## When to Use

- After the movie list has been finalized in config.json
- When you need to source screenshots for the study page
- Whenever the user wants movie stills for any purpose

## Primary Source: IMDb API (imdbapi.dev)

### Why IMDb API

- **Free** — no authentication required for image endpoints
- **Best coverage** — every movie on IMDb has images
- **High resolution** — stills up to 4K+ resolution
- **Categorized** — images are typed (still_frame, poster, publicity)
- **Direct URLs** — images serve from m.media-amazon.com, directly downloadable

### API Endpoints

| Endpoint | Method | Auth Required | Notes |
|---|---|---|---|
| `/titles/{id}/images` | GET | No | Main endpoint for movie images |
| `/titles/{id}` | GET | No | Movie metadata (title, year, etc.) |
| `/search/titles?q={query}` | GET | No | Search — may be Cloudflare-blocked |
| `/names/{id}/images` | GET | No | Actor photos (not useful for stills) |

### Base URL

```
https://api.imdbapi.dev
```

### Fetching Images

```bash
curl -s -H "User-Agent: curl/8.0" \
  "https://api.imdbapi.dev/titles/tt1598778/images?pageSize=50"
```

### Response Structure

```json
{
  "images": [
    {
      "url": "https://m.media-amazon.com/images/M/...",
      "width": 2048,
      "height": 1362,
      "type": "still_frame"
    }
  ],
  "totalCount": 288,
  "nextPageToken": "eyJpZCI6..."
}
```

### Image Types

| Type | Description | Use for Study? |
|---|---|---|
| `still_frame` | Actual movie screenshots | **YES** — primary source |
| `poster` | Official marketing posters | Maybe — for movie identification |
| `publicity` | Behind-the-scenes, press photos | Usually no |

### Critical Workarounds

1. **User-Agent header is mandatory** when calling from Python:
   ```python
   # This WILL fail with 403:
   urllib.request.urlopen(url)
   
   # This works:
   subprocess.run(["curl", "-s", "-H", "User-Agent: curl/8.0", url])
   ```

2. **Search endpoint is unreliable** — Cloudflare often blocks it from scripts. Use known IMDb IDs instead of searching.

3. **Use curl subprocess for downloads** — more reliable than urllib for large files:
   ```python
   subprocess.run([
       "curl", "-s", "-o", filepath, "-L",
       "-H", "User-Agent: curl/8.0",
       "--connect-timeout", "15",
       "--max-time", "45",
       url
   ])
   ```

4. **Rate limiting** — add 0.3–0.5 second delays between requests to avoid triggering Cloudflare.

5. **Some URLs timeout** — the download script should verify file size > 1KB and skip failures. It's safe to re-run (idempotent).

6. **Pagination** — `pageSize=50` is the max. Use `nextPageToken` to get more images if needed.

### Sorting Strategy

Always sort stills by resolution (width × height) descending before selecting:
```python
stills.sort(key=lambda x: x.get("width", 0) * x.get("height", 0), reverse=True)
```

## Alternative Sources (Backup)

| Source | Coverage | Access | Notes |
|---|---|---|---|
| film-grab.com | ~600+ movies | Free browsing | Skewed toward visually notable films |
| movie-screencaps.com | Moderate | Free/CDN | Popular movies only |
| shotdeck.com | Extensive | Paid only | Professional-grade |
| screencapped.net | Spotty | Free | Community-driven |

## Scripts

Scripts are in `scripts/`:

- `fetch_images.py` — Query IMDb API for each movie's images, filter to still_frame, sort by resolution
- `download_stills.py` — Download top N stills per movie via curl
- `build_study_page.py` — Generate interactive HTML study page

### Requirements
- Python 3.x (stdlib only — no pip installs)
- `curl` on PATH

### Usage

```bash
cd scripts/

# Step 1: Fetch image metadata
python fetch_images.py --config ../../../quiz/config.json --output ../../../quiz/matt-damon

# Step 2: Download stills (10 per movie)
python download_stills.py --config ../../../quiz/config.json --output ../../../quiz/matt-damon --count 10

# Step 3: Build the study page
python build_study_page.py --config ../../../quiz/config.json --data ../../../quiz/matt-damon/all_movies.json --template ../templates/study-page.html --output ../../../quiz/matt-damon/study.html
```

## Post-Download Verification

After downloading, verify:
- Each movie subfolder exists with images
- `all_movies.json` contains entries for all movies
- Image files are valid JPGs (not error pages or empty files)
- Resolution is adequate (at least 800px wide for study purposes)
