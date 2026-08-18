# PRD: Math Sea Creature

## Product Requirements Document

**Project:** Math Sea Creature — #つぶやきProcessing Reproduction
**Folder:** `/class-ideas/sea-creature-math/`
**Main File:** `math-sea-creature.html`
**Created:** 2026-07-28
**Status:** Complete / Stable

---

## 1. Overview

An interactive web animation that reproduces the famous **#つぶやきProcessing** ("Tsubuyaki Processing") one-liner — a single compressed math formula that generates an organic, sea-creature-like form using 10,000 `point()` calls per frame. The app renders the creature in a wide hero canvas with live controls and KaTeX-rendered math explanations beneath.

### Origin

The formula was popularized on Twitter by the #つぶやきProcessing community, where developers challenge each other to create generative art in a single tweet (≤280 characters). This specific formula produces a jellyfish-like creature that appears to swim, breathe, and trail tendrils.

---

## 2. Target Audience

- **AI Coding Class students** — learning how math + code can produce art
- **Generative art enthusiasts** — exploring compact formula-based creativity
- **Math educators** — demonstrating trigonometry, parametric equations, and emergence

---

## 3. Goals

- Faithfully reproduce the original creature animation from the compressed formula
- Explain each step of the math in rendered LaTeX (KaTeX)
- Provide live controls for real-time parameter tweaking
- Support a fullscreen mode for pure visual presentation
- Keep everything self-contained (local deps, no build step)

## 4. Non-Goals

- No drag/pointer interaction with the creature (removed — too complex for the scope)
- No 3D rendering
- No audio
- No save/export functionality
- No server-side component

---

## 5. File Structure

```
sea-creature-math/
├── math-sea-creature.html    ← Main app (hero canvas + controls + KaTeX math)
├── index.html                ← Minimal faithful reproduction (no controls, 400×400)
├── README.md                 ← Brief project readme
├── PRD.md                    ← This document
└── libs/
    └── katex/                ← KaTeX library (CSS + JS + fonts)
        ├── katex.min.css
        ├── katex.min.js
        ├── auto-render.min.js
        └── fonts/            ← KaTeX font files (ttf, woff, woff2)
```

### Dependencies

| Dependency | Source | Purpose |
|---|---|---|
| p5.js 1.9.0 | CDN (`cdnjs.cloudflare.com`) | Canvas rendering, `point()`, `cos`, `sin`, `mag`, color modes |
| KaTeX | Local (`libs/katex/`) | LaTeX math rendering in the explanation panel |
| KaTeX auto-render | Local | Auto-detects `$...$$` and `$$...$$` delimiters in HTML |

> **Note:** KaTeX is loaded locally (not CDN) so the app works offline. The `libs/katex/` folder is copied from the project root `/libs/katex/`.

---

## 6. The Formula (Decoded)

### Original Compressed Form

```
a=(y,d=mag(k=(4+cos(i/9-t*2))*cos(i/35),e=y/7-13)+sin(e/9+t/2)-4)=>
  point((q=2*sin(k*3)-y/35*k*(9+k*sin(cos(e)*9-d*2+t)))+40*cos(c=d-t)+200,q*sin(c)+d*35)
```

### Expanded Step-by-Step

**Step 1 — Parameter Sweep:**
A single loop runs `i` from 10,000 down to 0.
$$y = \frac{i}{235}$$

**Step 2 — Base Oscillation (k):**
$$k = \bigl(4 + \cos(\tfrac{i}{9} - 2t)\bigr) \cdot \cos(\tfrac{i}{35})$$
Two cosine waves at different frequencies create the creature's backbone curve.

**Step 3 — Warped Distance (d):**
$$d = \sqrt{k^2 + e^2} + \sin(\tfrac{e}{9} + \tfrac{t}{2}) - 4$$
where $e = y/7 - 13$. The radial distance from (k, e) plus a sine wave gives the organic, breathing shape.

**Step 4 — Body Silhouette (q):**
$$q = 2\sin(3k) - \tfrac{y}{35} \cdot k \cdot \bigl(9 + k \cdot \sin(9\cos e - 2d + t)\bigr)$$
This subtracts a term that carves out the jellyfish bell and trailing tendrils.

**Step 5 — Rotation & Placement:**
$$c = d - t, \quad x = q + 40\cos c + 200, \quad p_y = q \sin c + 35d$$
The angle $c$ rotates each point in time. The +200 offset centers the creature horizontally on a 400px canvas.

### Key Parameters

| Variable | Role | Range |
|---|---|---|
| `i` | Loop counter (parameter sweep) | 10000 → 0 |
| `y` | Scaled parameter (`i / 235`) | ~0 → ~42 |
| `t` | Time (increments by `PI/80` per frame) | grows continuously |
| `k` | Backbone oscillation | varies |
| `e` | Vertical coordinate (`y/7 - 13`) | ~-13 to ~-7 |
| `d` | Warped radial distance | varies |
| `q` | Body silhouette after carving | varies |
| `c` | Rotation angle (`d - t`) | varies |

### World Coordinate System

The creature lives in a fixed **400×400 world space** (origin top-left, matching p5.js default). The canvas can be any pixel size — a `scale + translate` transform maps world → screen coordinates, keeping the creature centered with uniform scaling.

```javascript
const WORLD = 400;
let s = min(width / WORLD, height / WORLD);
translate((width - WORLD * s) / 2, (height - WORLD * s) / 2);
scale(s);
```

---

## 7. UI / UX Design

### Layout

```
┌─────────────────────────────────────────────────────┐
│  [FULLSCREEN]                              [button] │
│  Sea Creature Formula — Explained                   │
│  Decoding the #つぶやきProcessing one-liner          │
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │                                             │   │
│  │           HERO CANVAS (16:7)                │   │
│  │           Animated creature                 │   │
│  │                                             │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  ┌──────────────────┐  ┌──────────────────────┐   │
│  │ LIVE CONTROLS    │  │ HOW IT WORKS          │   │
│  │ • Time Speed     │  │ Step 1: Parameter     │   │
│  │ • Point Count    │  │ Step 2: Oscillation   │   │
│  │ • Stroke Alpha   │  │ Step 3: Distance      │   │
│  │ • Hue Shift      │  │ Step 4: Silhouette    │   │
│  │                  │  │ Step 5: Rotation      │   │
│  └──────────────────┘  └──────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

### Visual Style

- **Background:** `#0a0a0a` (near-black)
- **Panels:** `#111` with `#222` border, 6px border-radius
- **Font:** SF Mono / Monaco / Courier New (monospace)
- **Text:** Muted grays (`#888`, `#777`, `#555`, `#444`)
- **Accent color:** Teal-green (`#4a9`) for slider values and highlights
- **Canvas background:** `#090909` (value 9 in default RGB mode)

### Fullscreen Mode

- Button labeled `FULLSCREEN` in top-right corner (fixed position)
- On click: hides title, byline, drag hint, and all panels
- Canvas resizes to fill the entire viewport (`100vw × 100vh`)
- Button text changes to `EXIT`
- On exit: restores normal layout, canvas resizes back to hero size
- Canvas resize is deferred via `setTimeout(resizeToHolder, 30)` to let CSS apply first

---

## 8. Live Controls

| Control | Range | Default | Effect |
|---|---|---|---|
| Time Speed | 0 — 3 (step 0.1) | 1.0 | Multiplier on `t` increment (`PI/80 * speed`) |
| Point Count | 1000 — 20000 (step 500) | 10000 | Number of points drawn per frame |
| Stroke Alpha | 20 — 255 (step 5) | 96 | Transparency of each point |
| Hue Shift | 0 — 360 (step 10) | 0 | Base hue offset (color cycles with `d` value) |

### Color Model

The sketch uses **HSB color mode** (`colorMode(HSB, 360, 100, 100, 255)`):
- Hue: `(hueBase + d * 8) % 360` — varies with each point's depth value
- Saturation: 60 (moderate)
- Brightness: 100 (full)
- Alpha: user-controlled

### Stroke Weight

Points are drawn at `strokeWeight(1 / s)` where `s` is the world→screen scale factor. This keeps points at approximately 1 pixel regardless of canvas size.

---

## 9. Technical Architecture

### Single-File App

Everything is in `math-sea-creature.html` — no build step, no modules, no framework. Just:
1. `<script>` tag loading p5.js from CDN
2. `<link>` + `<script>` loading KaTeX from local `libs/`
3. Inline `<style>` for all CSS
4. Inline `<script>` for all p5.js logic

### p5.js Lifecycle

```
setup()
  → Create canvas sized to #sketch-holder client dimensions
  → Set HSB color mode
  → Wire up slider event listeners

draw()  (called every frame, ~60fps)
  → Clear background
  → Read slider values
  → Increment time t
  → Push transform (scale + translate for world→screen)
  → Loop: for each i from pointCount down to 0
      → computePoint(i) → {x, y, d}
      → Set stroke color (HSB)
      → point(x, y)
  → Pop transform
```

### World → Screen Transform

The creature occupies a 400×400 world space. The canvas can be any size. The transform:
1. Computes uniform scale: `s = min(width / 400, height / 400)`
2. Translates to center: `translate((width - 400*s) / 2, (height - 400*s) / 2)`
3. Scales: `scale(s)`

This ensures the creature is always centered and not stretched.

### Responsive Canvas

The `#sketch-holder` div uses `aspect-ratio: 16 / 7` and `width: 100%` (max 1100px). On window resize, `windowResized()` calls `resizeToHolder()` which reads the holder's new client dimensions and calls p5.js `resizeCanvas()`.

---

## 10. KaTeX Integration

### Loading

```html
<link rel="stylesheet" href="libs/katex/katex.min.css">
<script defer src="libs/katex/katex.min.js"></script>
<script defer src="libs/katex/auto-render.min.js"
  onload="renderMathInElement(document.body,{
    delimiters:[
      {left:'$$',right:'$$',display:true},
      {left:'$',right:'$',display:false}
    ]
  });">
</script>
```

### Usage in HTML

- Inline math: `$i$`, `$y = i / 235$`
- Display math: `$$k = \bigl(4 + \cos(\tfrac{i}{9} - 2t)\bigr) \cdot \cos(\tfrac{i}{35})$$`

KaTeX auto-render scans the page on load and replaces delimiters with rendered math.

### Why KaTeX (not MathJax)

- Faster rendering (synchronous, no reflow)
- Smaller bundle
- Already available in the project `/libs` folder

---

## 11. Recreating From Scratch

To rebuild this app from the PRD:

1. **Create folder structure:**
   ```
   sea-creature-math/
   ├── libs/katex/  (copy from project /libs/katex/)
   └── math-sea-creature.html
   ```

2. **HTML skeleton:**
   - Load p5.js 1.9.0 from CDN
   - Load KaTeX (CSS + JS + auto-render) from `libs/katex/`
   - Create `<div id="sketch-holder">` for the canvas
   - Create control panel with 4 range sliders
   - Create math panel with KaTeX-delimited formulas

3. **CSS:**
   - Dark theme (`#0a0a0a` background)
   - Hero canvas: `aspect-ratio: 16/7`, `max-width: 1100px`
   - Fullscreen button: `position: fixed; top: 16px; right: 16px`
   - Fullscreen mode: `.fs-mode` class hides everything except canvas

4. **JavaScript (p5.js):**
   - `WORLD = 400` constant
   - `setup()`: create canvas sized to holder, set HSB mode, wire sliders
   - `computePoint(i)`: the decoded formula (see Section 6)
   - `draw()`: world→screen transform, loop `pointCount` times, `point(p.x, p.y)`
   - `toggleFullscreen()`: toggle `.fs-mode` class, resize canvas
   - `windowResized()`: resize canvas to holder

5. **Key formula in JavaScript:**
   ```javascript
   function computePoint(i) {
     let y = i / 235;
     let k = (4 + cos(i / 9 - t * 2)) * cos(i / 35);
     let e = y / 7 - 13;
     let d = mag(k, e) + sin(e / 9 + t / 2) - 4;
     let q = 2 * sin(k * 3) - y / 35 * k * (9 + k * sin(cos(e) * 9 - d * 2 + t));
     let c = d - t;
     let x = q + 40 * cos(c) + 200;
     let py = q * sin(c) + d * 35;
     return { x, y: py, d };
   }
   ```

---

## 12. Lessons Learned

1. **World coordinates + scale transform** is the right approach for responsive canvases. Hardcoding pixel coordinates (original 400×400) doesn't scale — the creature stretches. Using a fixed world space with `scale()` + `translate()` keeps proportions correct at any canvas size.

2. **KaTeX `defer` + `onload` auto-render** — KaTeX must load with `defer` and auto-render is triggered in the `onload` callback. Without `defer`, the script runs before the DOM is parsed and math won't render.

3. **KaTeX local paths** — when the HTML is served from a subfolder, KaTeX paths must be relative (`libs/katex/...`), not root-relative (`/libs/katex/...`). Copying KaTeX into the project folder makes it self-contained.

4. **`aspect-ratio` CSS** for the canvas holder gives a responsive hero without JavaScript resize logic p5.js `windowResized()` still handles the actual `<canvas>` element resize.

5. **Fullscreen mode** requires a `setTimeout` delay before `resizeCanvas()` — CSS class toggle needs a tick to apply before the holder's new dimensions are readable.

6. **Point-based rendering** — the creature emerges entirely from point density. No lines, no fills, no polygons. 10,000 semi-transparent points per frame at 60fps creates the illusion of a continuous body.

7. **Stroke weight scaling** — when using `scale(s)`, `strokeWeight` is also scaled. To keep points at 1 pixel, use `strokeWeight(1 / s)`.

---

## 13. Future Enhancements (Not Implemented)

- **Color themes** — preset palettes (ocean, sunset, monochrome)
- **GIF/Video export** — capture the animation as a downloadable file
- **Parameter presets** — buttons to load interesting configurations
- **Sound** — map creature motion to ambient audio
- **Mobile touch** — pinch to zoom, drag to pan the world space
- **Multiple creatures** — render several with offset parameters
- **Code view** — show the live JavaScript alongside the animation

---

## 14. Minimal Version (`index.html`)

A separate minimal file exists for reference — a faithful 400×400 reproduction with no controls, no KaTeX, no fullscreen. Just the raw formula animating in a fixed-size canvas. Useful for quick demos or embedding.

---

## 15. Source Attribution

- Original formula: **#つぶやきProcessing** community on Twitter
- The compressed one-liner is a tradition where developers create generative art in ≤280 characters
- This reproduction expands and documents the formula for educational purposes
