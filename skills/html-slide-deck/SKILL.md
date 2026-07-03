---
name: "html-slide-deck"
description: "Build full-screen HTML slide decks from research or lesson content. Generates vanilla HTML/CSS/JS slides with keyboard navigation, bottom scrubber, local background images, and PDF export via scripts/html_to_pdf.py."
---

# HTML Slide Deck Skill

## Purpose

Turn research, lessons, or presentations into a browser-based, full-screen slide deck that:

- Runs offline with no framework or build step.
- Fills the entire browser window.
- Supports keyboard navigation (← →, Space, Home, End).
- Supports bottom-scrubber navigation (click or drag at the bottom to jump/scrub).
- Supports touch swipe navigation on mobile (swipe left to advance, swipe right to go back).
- Uses local background images generated via Replicate and compressed via `scripts/compress.py`.
- Keeps required fonts inside the deck folder so the whole folder is portable (USB drive, offline classroom).
- Exports to print-ready PDF via `scripts/html_to_pdf.py`.

## When to Invoke

**Trigger:** User asks for slides, a slide deck, a presentation, or says "make this into slides" for research/lesson content.

**Output:** A self-contained folder under `/slides/{descriptive-slug}/` containing:
- `index.html` — the slide deck
- `images/` — compressed JPG backgrounds + any logos/watermarks
- `libs/fonts/` — local copy of any fonts used by the deck
- `prompts.json` — image prompt registry
- `IMAGE_STYLE_GUIDE.md` — visual direction for the deck

Also update `/slides/index.html` with a card linking to the new deck.

## Workflow Overview

```
CONTENT (research page / lesson / outline)
    │
    ├─► Phase 1: Plan the deck
    │       ├─ Slide count and titles
    │       ├─ Key points per slide
    │       └─ Image concept per slide
    │
    ├─► Phase 2: Scaffold HTML
    │       ├─ Create `slides/{slug}/index.html`
    │       ├─ Build dark/light slides as needed
    │       ├─ Wire `img.slide-bg` + overlays
    │       └─ Point font `@font-face` to `libs/fonts/` inside the deck folder
    │
    ├─► Phase 3: Write prompts & style guide
    │       ├─ Create `slides/{slug}/prompts.json`
    │       └─ Create `slides/{slug}/IMAGE_STYLE_GUIDE.md`
    │
    ├─► Phase 4: Generate images
    │       ├─ Generate with `scripts/replicate_generate.py`
    │       ├─ Compress with `scripts/compress.py --dir ... --max-width 1920 --max-size 100`
    │       └─ Delete PNGs after JPG compression
    │
    ├─► Phase 5: Bundle local fonts
    │       ├─ Copy required font files into `slides/{slug}/libs/fonts/`
    │       └─ Update `@font-face` URLs to local `libs/fonts/...`
    │
    ├─► Phase 6: Add logos / watermarks (optional)
    │       ├─ Title slide: logo upper right
    │       └─ All other slides: small watermark lower right (≈140px), kept clear of content
    │
    ├─► Phase 7: Test in browser
    │       └─ Verify all backgrounds load, scrubber works, fonts correct
    │
    └─► Phase 8: Export PDF (when requested)
            └─ Run `python scripts/html_to_pdf.py slides/{slug}/index.html`
```

## File Layout

```
slides/
  {descriptive-slug}/              # One folder per deck; portable / offline-ready
    index.html                      # Main slide deck
    prompts.json                    # Image prompt registry
    IMAGE_STYLE_GUIDE.md            # Visual direction for this deck
    images/                         # Compressed JPG backgrounds
      slide-01-title.jpg
      slide-02-....jpg
      tehsiblogo.png                # Optional: logo
      TEHS LOGO TRANSPARENT.png     # Optional: watermark
    libs/                           # Local dependencies (no external references)
      fonts/
        Inter-VariableFont_opsz,wght.ttf
```

## Canonical Locations

| Asset | Location |
|-------|----------|
| Slide decks | `/slides/{descriptive-slug}/index.html` |
| Shared fonts | `/libs/fonts/` |
| Deck-local fonts | `slides/{slug}/libs/fonts/` |
| Image generation | `scripts/replicate_generate.py` |
| Image compression | `scripts/compress.py` |
| PDF export | `scripts/html_to_pdf.py` |
| Skill | `skills/html-slide-deck/SKILL.md` |
| Workflow | `.agent/workflows/html-slide-deck.md` |

## Design Conventions

- **Dark slides default.** Use `.slide.dark` unless content needs a light background.
- **Background images** use `object-fit: cover`, `width: 100%`, `height: 100%`.
- **Overlays** keep text readable:
  - Dark slides: `rgba(11,18,32,0.55)` → `rgba(11,18,32,0.78)`
  - Light slides (rare): `rgba(246,247,249,0.92)` → `rgba(246,247,249,0.75)`
- **Full-screen mode.** Slides are `100vw × 100vh`, no letterboxing.
- **Bottom scrubber.** Invisible 120px zone at bottom for click/drag navigation.
- **Touch swipe.** Horizontal swipes on mobile advance (left) or rewind (right).
- **Progress bar.** 4px teal bar at the very bottom.
- **No CDN.** All deps are local.
- **Portable / offline-ready.** Each deck copies its required fonts into `libs/fonts/` and references them with relative paths, so the whole folder can be moved to a USB drive or classroom PC without internet.

## Image Style Guide

Each deck should include `IMAGE_STYLE_GUIDE.md` in its folder. Default style for the repo:

**Visual direction:** Minimalist, iconic, single-line editorial illustrations in the style of Anthropic brand imagery and The School of Life sketches. Human, hand-drawn, conceptual — not photorealistic or AI-slick.

**Core rules:**
- Single continuous line drawings; thin, confident, slightly imperfect.
- Reduce each idea to its simplest symbolic form.
- Leave generous negative space.
- **Backgrounds:** deep teal, dark navy, or charcoal (`#0b1220` region).
- **Line work:** warm off-white, cream, or pale gold (`#f6f7f9` / `#f5b923` region).
- **Accents:** teal (`#00d4aa`) or warm gold (`#f5b923`).
- **No brown, beige, or terracotta backgrounds** — they clash with text overlays.
- No text, labels, or UI in the illustrations.

**Prompt formula:**

```
Minimalist single-line drawing, [subject / metaphor], hand-drawn continuous contour line,
thin warm-cream line on a deep dark teal background, small teal and gold accent marks,
generous negative space, iconic editorial illustration, no text, no photorealism,
no brown tones, 16:9 wide composition
```

For light-background slides, substitute: `soft light gray background, thin teal line art`.

## Common Commands

### Generate a single slide background
```powershell
python scripts/replicate_generate.py `
  --prompt "Minimalist single-line drawing, ..." `
  --output-dir "slides/{slug}/images" `
  --filename "slide-NN-concept.png" `
  --width 1920 --height 1080
```

### Compress generated backgrounds
```powershell
python scripts/compress.py --dir "slides/{slug}/images" --max-width 1920 --max-size 100
```

### Delete PNGs after compression
```powershell
Remove-Item "slides/{slug}/images/*.png"
```

### Copy fonts into the deck for portability
```powershell
New-Item -ItemType Directory -Path "slides/{slug}/libs/fonts" -Force
Copy-Item "libs/fonts/Inter-VariableFont_opsz,wght.ttf" "slides/{slug}/libs/fonts/" -Force
```

Then update the `@font-face` URL in `slides/{slug}/index.html`:
```css
src: url('libs/fonts/Inter-VariableFont_opsz,wght.ttf') format('truetype');
```

### Export to PDF
```powershell
python scripts/html_to_pdf.py slides/{slug}/index.html
```

## Core JS Patterns

### Touch swipe for mobile
```javascript
const deck = document.getElementById('deck');
let touchStartX = 0;
let touchStartY = 0;
const swipeThreshold = 50;

deck.addEventListener('touchstart', (e) => {
  touchStartX = e.changedTouches[0].screenX;
  touchStartY = e.changedTouches[0].screenY;
}, { passive: true });

deck.addEventListener('touchend', (e) => {
  const deltaX = e.changedTouches[0].screenX - touchStartX;
  const deltaY = e.changedTouches[0].screenY - touchStartY;
  if (Math.abs(deltaX) > Math.abs(deltaY) && Math.abs(deltaX) > swipeThreshold) {
    deltaX < 0 ? next() : prev();
  }
}, { passive: true });
```

## PDF Export Notes

- Default: A4 dark theme, 10mm margins.
- Pass `--landscape` for 16:9 landscape.
- The print stylesheet hides the scrubber and progress bar automatically.

## Gotchas

- `scripts/replicate_generate.py` may hit GFW/VPN SSL EOF errors. Retry one image at a time with 10–30s delays.
- Always set `--max-width 1920` when compressing slide backgrounds; default is 800.
- Always reference the compressed `.jpg` in HTML, never the original `.png`.
- Copy fonts into `slides/{slug}/libs/fonts/` so the deck is portable; never rely on the repo-level `/libs/fonts/` in the final deck.
- The bottom scrubber sits at `z-index: 101`; it must not be covered by slide content.
- The main deck file must be named `index.html` so the folder URL resolves cleanly.

## Related

- `scripts/replicate_generate.py`
- `scripts/compress.py`
- `scripts/html_to_pdf.py`
- `.agent/workflows/html-slide-deck.md`
