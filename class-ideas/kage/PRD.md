# PRD: Kage — A Night Walk Through a Mountain Temple

## Product Requirements Document

**Project:** Kage — interactive WebGL night walk (5-chapter scroll experience)
**Folder:** `/class-ideas/kage/`
**Main File:** `index.html` (single file, ~4,800 lines: HTML + CSS + JS)
**Origin:** https://github.com/MengTo/kage by Meng To
**Created:** 2026-08-11
**Status:** Cloned · Running locally · Ready for class testing

---

## 1. Overview

Kage is a cinematic single-page experience: a five-chapter night walk through a
fictional Kyoto mountain temple. A **live Three.js camera** moves through a
procedurally built temple (hall, torii, stairs, lanterns, maples, rocks, moon,
fog, rain, falling leaves, embers) as the reader scrolls. Editorial text,
generated scene plates, and alpha-preserving WebP foreground cutouts are layered
over the 3D world, with per-section fade/blur handoffs.

Everything lives in **one HTML file**. There is **no build step, no package
manager, no framework** — Three.js r149 is vendored locally, and both fonts are
embedded as base64 data URIs in `secret-pathways-assets/fonts.css`.

---

## 2. Target Audience

- **AI Coding Class students** — learning how procedural generation, scroll
  choreography, and layered compositing combine into one coherent experience
- **Creative-coding students** — studying Three.js scene construction without a build pipeline
- **Educators** — using it as a reference for "what one file + one library can do"

---

## 3. Goals

- Run the original experience locally with zero setup (single static server)
- Serve as a teaching reference for: procedural geometry, camera rigs driven by
  scroll, DOM/WebGL compositing, and performance-conscious animation loops
- Be fully self-contained and offline-capable (no runtime network requests)

## 4. Non-Goals (of the class sample)

- No conversion to frameworks, build tools, or a package-managed pipeline
- No rewriting of the original code
- No redistribution claims — the repo ships **without a license**; use is
  restricted to local learning/teaching

---

## 5. File Structure

```
kage/
├── index.html                 ← everything: markup, CSS, scene, scroll rig, logic
├── PROMPT.md                  ← the original implementation brief (build prompt)
├── README.md                  ← upstream README (how it is made, how to run)
├── PRD.md                     ← this document
├── assets/
│   └── kage-preview.webp      ← repo preview card image
└── secret-pathways-assets/
    ├── fonts.css              ← Onest / NotoJP / Wordmark as base64 @font-face
    ├── three.min.js           ← vendored Three.js r149 (MIT, no build step)
    ├── generated/             ← cinematic scene plates (webp)
    └── foreground/png/        ← alpha-preserving foreground cutouts (webp)
```

### Dependencies

| Dependency | Source | Purpose |
|---|---|---|
| three.min.js r149 | Local (`secret-pathways-assets/`) | WebGL rendering, post-processing |
| fonts.css | Local, base64-embedded | Typography, no network font fetch |
| Generated .webp plates | Local | Editorial scene imagery |
| Foreground .webp cutouts | Local | Collage depth layers over the 3D world |

> **No runtime network dependency.** A plain static file server is enough.

---

## 6. How It Works (architecture map)

The inline script is an IIFE with a job-queue boot loader (`JOBS` array — 14
steps) that drives the preloader percentage, then a single `frame()` loop.

### Page layers (z-order)

| Layer | z-index | Role |
|---|---|---|
| `#gl` (canvas) | 0 | Fixed full-viewport Three.js scene |
| `.page` (content) | 10 | Editorial text and cards |
| `#vignette` | 55 | Cinematic edge darkening |
| `#grain` | 60 | Film grain overlay |
| `.nav` / `#pre` | 50 / 100 | Navigation rail / preloader |

### Procedural scene builders

| Function | Builds |
|---|---|
| `buildShell` / `buildTemple` | terrain, hall, podium, stairs, brackets |
| `buildMoon` / `placeMoon` | vermilion moon + placement |
| `buildTorii` | torii gate |
| `buildLantern` / `buildRocks` / `buildMaple` | lanterns, stone clusters, maple trees |
| `buildForeground` / `cutoutMaterial` | WebP cutouts pinned at viewport bottom |
| `buildAtmosphere` / `buildLeafFall` / `buildWisps` | fog, rain, drifting leaves, embers |
| `buildWordmark` | 3D wordmark glyphs |
| `initPost` / `renderPost` | bloom, grain, vignette passes |

### Scroll choreography

- Five sections carry `data-cam="0..4"`; `measure()` records per-section anchors.
- `applyCamera()` interpolates camera position/lookAt between anchors from scroll
  progress (`progressFor`, `smooth` easing).
- Foreground stages are lifted/parked/retired per active section
  (`wireForegroundStages`, IntersectionObserver).
- Word-by-word heading reveals (`splitHeadingWords`, `wireReveals`), hero-exit
  choreography (`wireHeroExit`), nav rail + burger (`wireNav`).
- `REDUCE` flag honors `prefers-reduced-motion`.

### Testing hooks built into the original

- `?shot=0..4` — deterministic states for review (jumps to a section, forces reveals)
- `window.__kage` — debug handle exposing `RIG`, `WORLD`, `CAM`, `POST`, renderer, etc.
- Graceful `no-webgl` fallback if WebGL is unavailable.

---

## 7. How to Run

```
python -m http.server 4173 --bind 127.0.0.1
```

then open http://127.0.0.1:4173/

No build step, no install. Any static server (npx serve, VS Code Live Server,
etc.) works identically. The server for this class sample is already running.

---

## 8. License Note

The upstream repository grants **no license** for reuse or redistribution of the
original code and artwork. This copy is kept for **local educational use only**
and must not be published or redistributed. Three.js itself remains covered by
its included MIT license notice.
