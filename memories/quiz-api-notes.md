# API Notes — Cumulative Reference

**Always read this file before starting any image sourcing.** It contains hard-won tips from past sessions.

Last updated: 2026-06-16

## IMDb API (api.imdbapi.dev)

### Authentication
- **No auth required** for `/titles/{id}/images` endpoint (confirmed June 2026)
- The `/search/titles` endpoint may require different handling (Cloudflare blocks)
- User email on file: dan.chung.tj@gmail.com

### Required Headers
```
User-Agent: curl/8.0
```
Without this header, Python's `urllib` gets **HTTP 403 Forbidden**. The `curl` command-line tool works without it, but Python does not.

### Best Practices
- **Use `subprocess` with `curl`** for all API calls and downloads — more reliable than `urllib` or `requests`
- **Set `--connect-timeout 15` and `--max-time 45`** on curl downloads to avoid hanging on slow URLs
- **Add 0.3–0.5 second delays** between requests to avoid rate limiting
- **`pageSize=50`** is the maximum per request. Use `nextPageToken` for more images.
- **Sort by `width * height` descending** to prioritize high-resolution stills

### Known Issues
1. **Search endpoint Cloudflare block**: `GET /search/titles?q=...` returns a Cloudflare challenge page when called from scripts. Workaround: look up IMDb IDs via web search instead.
2. **SSL errors with Python urllib**: Some movies trigger `SSL: UNEXPECTED_EOF_WHILE_READING` errors. Workaround: use `curl` subprocess instead.
3. **Some image URLs timeout**: Random URLs from m.media-amazon.com may hang. The download script handles this with timeouts and skips failures.
4. **Image count varies widely**: Popular movies (Thor, Deadpool) have 400–700+ images. Older/obscure movies may have only 10–20. Always check `totalCount`.
5. **Top images by resolution may be misattributed**: The highest-resolution stills (5000+ px) are sometimes from completely different movies. CRITICAL: Always visually verify the top few downloaded images before finalizing. If the first few look wrong, skip them and take from further down the list. (Found with MI Fallout tt4912910 — top 4 stills at 5300px were from random movies, correct stills started around position #6-11.)
6. **Wrong IMDb IDs**: Double-check every IMDb ID before fetching. `tt3531824` was Nerve (2016), not MI Fallout. The correct ID for MI Fallout is `tt4912910`. Always verify the title returned matches the expected movie.

### Image Types
| Type | Filter for Study? | Notes |
|---|---|---|
| `still_frame` | **YES** | Actual movie screenshots — the primary type |
| `poster` | Maybe | Official posters — good for identification but not scene study |
| `publicity` | No | Press photos, behind-the-scenes — not from the film itself |

### Pagination
Response includes `nextPageToken` for additional pages. To paginate:
```
GET /titles/{id}/images?pageSize=50&pageToken={nextPageToken}
```
For most movies, the first page of 50 images (filtered to still_frame) is sufficient for 10 top stills.

## Alternative Screenshot Sources

### film-grab.com
- **Status**: Working (June 2026)
- **Coverage**: ~600+ movies, skewed toward visually notable/cinematographer-favorite films
- **Access**: Free browsing. Downloads may require Patreon.
- **Search URL**: `https://film-grab.com/?s=movie+name`
- **Good for**: Arthouse and visually striking films
- **Coverage for Matt Damon**: 4 of 15 movies (Deadpool 2, Contagion, Thor Ragnarok, Thor Love and Thunder)

### movie-screencaps.com
- **Status**: Working (June 2026)
- **Coverage**: Moderate — popular movies and recent releases
- **Access**: Individual screenshots free via CDN (`caps.b-cdn.net`). ZIP downloads require Patreon ($3/month).
- **Search URL**: `https://movie-screencaps.com/?s=movie+name`
- **URL pattern**: `https://movie-screencaps.com/{movie-slug}-{year}/`
- **Good for**: Blockbuster films with extensive galleries (80+ pages per movie)

### screencapped.net
- **Status**: Working (June 2026)
- **Coverage**: Spotty — community-driven, depends on user contributions
- **Access**: Free, no login required
- **Search**: Coppermine gallery search
- **Good for**: TV shows and some movies

### shotdeck.com
- **Status**: Working but returns 403 to simple fetch (June 2026)
- **Coverage**: Extensive, professional-grade
- **Access**: **Paid subscription required** — no free tier for downloads
- **Good for**: Cinematography-quality stills if budget allows

### Dead Sites (Do Not Use)
- **movie-stills.com** — DNS failure, dead since at least 2019
- **thehdscreen.com** — DNS failure, never existed as a public site

## Lessons Learned

1. **Always try the IMDb API first** — it has the best coverage and is free
2. **Have a backup source** — for movies with few IMDb stills, check film-grab.com and movie-screencaps.com
3. **Verify downloads** — check file size > 1KB to catch failed downloads (HTML error pages can be saved as .jpg)
4. **Older movies have fewer stills** — manage expectations for pre-2000 films
5. **Re-running download_stills.py is safe** — it skips already-downloaded files
