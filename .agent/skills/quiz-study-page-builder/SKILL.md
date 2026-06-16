# Quiz Study Page Builder

## Purpose

Build an interactive HTML study page that displays all downloaded movie stills as big thumbnails, organized by movie, with a fullscreen click-to-zoom overlay.

## When to Use

- After images have been downloaded and `all_movies.json` exists
- When the user wants to visually study movie stills for quiz prep
- Whenever the study page needs to be rebuilt (new images, template changes)

## Architecture

The study page is a **single self-contained HTML file** with:
- All movie data injected as inline JavaScript JSON
- All images referenced via relative paths (works offline)
- No external dependencies (no CDN, no frameworks)
- CSS and JavaScript embedded in the HTML

### Template System

The template at `templates/study-page.html` contains a `{{MOVIES_JSON}}` placeholder. The build script replaces it with the actual movie data.

```html
<script>
const MOVIES = {{MOVIES_JSON}};
</script>
```

## Data Structure

The `MOVIES` object uses this structure:

```json
{
  "movie_key_year": {
    "title": "Movie Title",
    "year": 2024,
    "note": "Quiz-relevant note about the person's role",
    "dir": "movie_key_year",
    "images": [
      {"f": "movie_key_year_01_1920x1080.jpg", "w": 1920, "h": 1080}
    ]
  }
}
```

### Field Reference

| Field | Type | Description |
|---|---|---|
| `title` | string | Movie display name |
| `year` | number | Release year |
| `note` | string | Quiz-relevant context (role, awards, trivia) |
| `dir` | string | Subdirectory name containing images |
| `images` | array | List of image objects |
| `images[].f` | string | Filename (relative to `dir/`) |
| `images[].w` | number | Width in pixels |
| `images[].h` | number | Height in pixels |

### Image Path Resolution

Images are loaded from: `{dir}/{filename}`

Since the HTML file is in the quiz output folder (e.g., `quiz/matt-damon/study.html`) and images are in subdirectories (e.g., `quiz/matt-damon/{dir}/{filename}`), the relative path is just `{dir}/{filename}`.

## Study Page Features

### Grid Layout
- Responsive grid: `repeat(auto-fill, minmax(320px, 1fr))`
- Each thumbnail has 16:9 aspect ratio with `object-fit: cover`
- Image number badge (#1, #2, etc.) in top-left corner
- Resolution badge (1920x1080) in bottom-right corner
- Lazy loading for performance with many images
- Hover effect: slight lift + shadow

### Fullscreen Overlay
- Click any thumbnail → fullscreen overlay (94vw × 88vh max)
- Click the image again or press Esc → close
- Left/Right arrow keys → navigate between ALL images across all movies
- On-screen arrow buttons for mouse-only navigation
- Movie title, year, still number, and resolution displayed below image

### Navigation
- Sticky header with movie links
- Click any movie name → smooth scroll to that section
- Each section has `scroll-margin-top` to account for the sticky header

### Styling
- Dark theme (#0d0d0d background) for comfortable viewing
- Gold accent color (#f0c040) for movie titles and interactive elements
- Custom scrollbar styling
- Smooth transitions on hover

## Template Customization

### Colors
| Element | Value |
|---|---|
| Background | `#0d0d0d` |
| Header background | `#161616` |
| Accent/gold | `#f0c040` |
| Text | `#e8e8e8` |
| Muted text | `#888` |
| Card background | `#1a1a1a` |
| Border | `#2a2a2a` |

### Grid Size
Change `grid-template-columns` to adjust thumbnail sizing:
- More thumbnails per row: `minmax(240px, 1fr)`
- Fewer, bigger thumbnails: `minmax(400px, 1fr)`

### Aspect Ratio
Change `aspect-ratio` on `.thumb`:
- Widescreen: `16 / 9` (default)
- Square: `1 / 1`
- Portrait-friendly: `4 / 3`

## Serving the Page

The HTML file works directly from the filesystem (`file://` protocol). For issues with `file://`:

```bash
cd quiz/matt-damon/
python -m http.server 8765
# Then open http://localhost:8765/study.html
```

## Troubleshooting

| Issue | Fix |
|---|---|
| Images not loading | Check relative paths |
| Overlay not working | Check browser console for JS errors |
| Page too large/slow | Reduce `--count` in download script |
| Template placeholder error | Ensure `{{MOVIES_JSON}}` exists in the template |
| Some movies missing | Check `all_movies.json` — the movie may have had no downloadable stills |
