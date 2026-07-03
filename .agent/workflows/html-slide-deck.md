# HTML Slide Deck Workflow

## Purpose

Turn research, lessons, or presentation outlines into a full-screen, offline-ready HTML slide deck.

## Quick Start Checklist

1. [ ] Read `skills/html-slide-deck/SKILL.md`
2. [ ] Confirm source content (research page, lesson, or outline)
3. [ ] Plan slide count, titles, and image concepts
4. [ ] Create `/slides/{descriptive-slug}/` folder
5. [ ] Create `/slides/{descriptive-slug}/index.html` as the deck file
6. [ ] Build slides in HTML with `.slide.dark` / `.slide.light` classes
7. [ ] Write `IMAGE_STYLE_GUIDE.md` inside the deck folder
8. [ ] Write image prompts to `/slides/{descriptive-slug}/prompts.json`
9. [ ] Generate backgrounds with `scripts/replicate_generate.py`
10. [ ] Compress backgrounds with `scripts/compress.py --dir ... --max-width 1920 --max-size 100`
11. [ ] Delete original PNGs after compression
12. [ ] Copy required fonts into `/slides/{descriptive-slug}/libs/fonts/`
13. [ ] Update font `@font-face` URLs to point to local `libs/fonts/`
14. [ ] Add logos/watermarks if requested
15. [ ] Test in browser: keyboard nav, bottom scrubber, swipe on mobile, all images load, offline-ready
16. [ ] Export PDF with `scripts/html_to_pdf.py` when requested
17. [ ] Add a card to `/slides/index.html` linking to the new deck
18. [ ] Update `research/index.html` or relevant index if the deck should be linked

## Phase 1: Planning

**Goal:** Define the narrative and visual plan.

### Input
- Existing research HTML page
- Markdown outline
- User-provided bullet list

### Process
1. Decide slide count (typically 12–24).
2. Write one headline per slide.
3. Identify 1–3 supporting bullets or a simple visual (stat grid, two-column list, quote).
4. For each slide, choose an image concept that fits the Anthropic-style editorial formula in `IMAGE_STYLE_GUIDE.md`.

### Output
- `slides/{slug}/prompts.json` with one entry per slide image.
- `slides/{slug}/IMAGE_STYLE_GUIDE.md` with the deck's visual rules.

## Phase 2: HTML Scaffold

**Goal:** Build the slide deck file.

### Process
1. Create `/slides/{slug}/index.html`.
2. Keep the shared `<style>` block, scrubber JS, and progress bar from existing decks.
3. Replace placeholder slides with your content.
4. Set `data-bg` on each `.slide` to match the `data-base` of its background image.
5. Point `@font-face` to `libs/fonts/` inside the deck folder (not the repo root `/libs/fonts/`).

### Output
- `/slides/{slug}/index.html`

## Phase 3: Image Generation

**Goal:** Produce compressed JPG backgrounds for every slide.

### Process
1. Run `scripts/replicate_generate.py` one image at a time if behind a VPN/GFW.
2. After each batch, run `scripts/compress.py --dir slides/{slug}/images --max-width 1920 --max-size 100`.
3. Delete the PNG originals.
4. Verify HTML references `.jpg` only.

### Output
- `/slides/{slug}/images/slide-NN-concept.jpg`

## Phase 4: Bundle Local Fonts

**Goal:** Make the deck portable so it works offline from a USB drive.

### Process
1. Create `/slides/{slug}/libs/fonts/`.
2. Copy every font file referenced by the deck into that folder.
3. Update all `@font-face` `src` URLs to relative paths like `libs/fonts/Inter-VariableFont_opsz,wght.ttf`.
4. Verify the deck has no references to `/libs/fonts/`, CDNs, or other external resources.

### Output
- `/slides/{slug}/libs/fonts/`

## Phase 5: Branding

**Goal:** Add school/organization logos and watermarks.

### Conventions
- Title slide only: logo in upper right corner.
- All other slides: small watermark in lower right corner (≈140px wide), low opacity (≈0.15), kept clear of content.
- Use CSS `::before` and `::after` pseudo-elements so no extra markup is needed.

## Phase 6: Testing

**Goal:** Verify the deck works as a presentation and is portable.

### Checklist
- [ ] All backgrounds load (check browser network tab).
- [ ] Keyboard navigation works (← → Space Home End).
- [ ] Bottom scrubber jumps/scrubs through slides.
- [ ] Touch swipe works on mobile: swipe left to advance, swipe right to go back.
- [ ] Fonts load from `libs/fonts/` inside the deck folder.
- [ ] No external requests in the Network tab (no CDN, no repo-root `/libs/`).
- [ ] No console errors.
- [ ] Full screen fills window.
- [ ] Deck works when the whole folder is copied to another drive or machine.

## Phase 7: PDF Export (optional)

**Goal:** Produce a print-ready PDF.

### Process
```powershell
python scripts/html_to_pdf.py slides/{slug}/index.html
```

### Options
- `--format a4|letter|a3`
- `--theme dark|light`
- `--landscape`
- `--margin 10mm`

## Phase 8: Cleanup & Documentation

1. Confirm no stray PNGs in `images/`.
2. Confirm `prompts.json` and `IMAGE_STYLE_GUIDE.md` are up to date.
3. Confirm all fonts the deck needs are inside `libs/fonts/` (no external refs).
4. Update `AGENTS.md` if new conventions were established.
5. Add a card to `/slides/index.html` so the deck is discoverable from the slides library.
6. Update relevant index pages (e.g., `research/index.html`) with a link to the deck.

## Directory Reference

```
slides/
  index.html                       # Library / index of all decks
  {descriptive-slug}/              # Self-contained; can be moved offline
    index.html
    IMAGE_STYLE_GUIDE.md
    prompts.json
    images/
    libs/                           # Local dependencies (fonts, etc.)
      fonts/
```

## Naming Rule

The slide deck file must always be named `index.html` and live inside a descriptively named subfolder. This lets the folder URL (`/slides/{slug}/`) resolve directly to the deck.
