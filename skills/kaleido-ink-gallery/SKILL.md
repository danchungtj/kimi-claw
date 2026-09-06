---
name: "kaleido-ink-gallery"
description: "Manage the kaleido-ink art gallery in /class-ideas/. Add new pieces (PNG to WebP + thumbnail), renumber after deletions, and update gallery.html. Invoke when adding, removing, or renumbering gallery images."
trigger: "kaleido ink", "ink gallery", "add gallery images", "renumber gallery", "class-ideas gallery", "QQ paint studio"
---

# Kaleido Ink Gallery Skill

Manages the art gallery at `class-ideas/gallery.html`. Artwork is created in QQ's Paint Studio (a canvas-based web app at `class-ideas/web-art/022-kaleido-ink.html`), exported as PNG, then converted to WebP for the gallery.

## Gallery Structure

```
class-ideas/
  gallery.html              → Grid + lightbox viewer (JS-generated, COUNT-driven)
  images/
    kaleido-ink-01.webp     → Full-size (1920×1080, WebP quality 85)
    kaleido-ink-02.webp
    ...
    kaleido-ink-NN.webp
    thumbs/
      kaleido-ink-01.webp   → Thumbnails (480×270, WebP quality 80)
      ...
  web-art/
    022-kaleido-ink.html    → QQ's Paint Studio (the art tool)
```

## Specifications

| Asset | Dimensions | Format | Quality | Approx Size |
|-------|-----------|--------|---------|-------------|
| Full image | 1920×1080 | WebP | 85 | 200-400 KB |
| Thumbnail | 480×270 | WebP | 80 | 30-50 KB |

## Workflows

### A. Add New Images

1. **Convert PNGs to WebP** — Place exported PNGs in `class-ideas/images/`, then convert:
   ```
   python scripts/kaleido_gallery.py add --png "images/kaleido-ink (1).png" "images/kaleido-ink (2).png"
   ```
   - Converts RGBA → RGB, saves as next available number(s)
   - Creates matching thumbnails
   - **Deletes original PNGs** after conversion

2. **Update gallery.html** — Change three values:
   - `const COUNT = NN;` (line ~171)
   - `<p class="count">NN pieces</p>` (line ~154)
   - `<div id="lb-counter">1 / NN</div>` (line ~168)

   Or use the script:
   ```
   python scripts/kaleido_gallery.py update-count --count 72
   ```

### B. Remove an Image (Delete + Renumber)

1. **Delete the piece** — Remove both full and thumb:
   ```
   python scripts/kaleido_gallery.py remove --num 31
   ```

2. **Renumber to close the gap** — Shifts all numbers after the deleted one down by 1:
   ```
   python scripts/kaleido_gallery.py renumber --from 31
   ```
   - Uses `os.replace()` to handle stale files on Windows
   - Processes both `images/` and `images/thumbs/`
   - Verifies no gaps remain

3. **Update gallery.html** — Set COUNT to new total.

### C. Full Sync (Verify + Repair)

Run a full verification of gallery state:
```
python scripts/kaleido_gallery.py verify
```
Checks:
- No gaps in 01..NN sequence
- Every main image has a matching thumbnail
- No stray PNG files remain
- COUNT in gallery.html matches actual file count
- Reports any mismatches

## gallery.html Architecture

The gallery is fully JS-driven — no hardcoded image entries. The loop generates all thumbnails:

```javascript
const COUNT = 72;  // <-- only value to change
const pad = n => String(n).padStart(2, '0');

for (let i = 1; i <= COUNT; i++) {
  const n = pad(i);
  // creates <a> with thumb + lightbox link
}
```

Three places reference the count:
1. `const COUNT = NN;` — drives the loop
2. `<p class="count">NN pieces</p>` — visible label
3. `<div id="lb-counter">1 / NN</div>` — lightbox counter default

## Critical Rules

- **Always delete PNGs after conversion** — Never leave raw PNGs in `images/`
- **Use `os.replace()` on Windows** — `Path.rename()` fails if target exists (WinError 183)
- **Renumber in ascending order** — 32→31, 33→32, ... prevents collisions
- **Update all three COUNT references** — gallery will break if they mismatch
- **Verify after every operation** — Run `verify` command to catch gaps

## Canonical Script

All operations go through `scripts/kaleido_gallery.py`. Do not write ad-hoc Python.

## Git History

This gallery has been renumbered at least 3 times (see git log). The renumber-before-add pattern is the proven workflow:
1. Close any gaps first (renumber)
2. Add new images at the end
3. Update COUNT
4. Verify
