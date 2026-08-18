# PRD: Scroll Camera Workshop

## Product Requirements Document

**Project:** Scroll Camera Workshop — a stripped, customizable Three.js scroll-camera rig
**Folder:** `/class-ideas/kage/camera-workshop/`
**Main File:** `index.html` (single file + vendored `three.min.js`)
**Derived From:** Kage by Meng To (https://github.com/MengTo/kage)
**Created:** 2026-08-11
**Status:** Complete / Ready for class testing

---

## 1. Overview

A teaching build that strips Kage down to its cinematic core: **the camera rig**.
Students scroll through six sections while a live camera glides along two
CatmullRom splines — one through every waypoint **position**, one through every
waypoint **look-at target**. The entire experience is controlled by three knobs
at the top of the script:

```js
const CAM = [ /* { p, t, fov } — one waypoint per section */ ];
const TENSION = .42;  // spline bend
const LAMBDA  = 5.2;  // damp rate (the "feel")
```

Change one number, refresh, and the shots change. That is the whole assignment.

### Origin

The rig is derived from the camera system of Kage, a single-file WebGL night
walk by Meng To. All procedural world-building (temple, textures, bloom) was
removed; the camera + scroll choreography was kept and simplified. Kage carries
**no license** — this copy is for local educational use only.

---

## 2. Target Audience

- **AI Coding Class students** — the camera IS the lesson: waypoints → splines
  → easing → lookAt/FOV
- **Creative-coding students** — a readable ~350-line example of scroll-to-3D
- **Educators** — a customizable scaffold for a "make your own shots" project

---

## 3. Goals

- Teach the scroll→camera pipeline: sections → anchors → progress → damp → splines → lookAt
- Let every student remix the shots with 5-minute edits (the exercise list in the page)
- Provide a live HUD so the math is visible while scrolling
- Stay one file + one vendored library, no build step, no network

## 4. Non-Goals

- No Kage content (temple, generated plates, bloom, grain) — that is the full
  experience at `../index.html`
- No frameworks, no GSAP, no scroll library
- No assets beyond `three.min.js` (scene is procedural placeholders)

---

## 5. File Structure

```
camera-workshop/
├── index.html        ← the workshop (CAM table, rig, HUD, exercise list)
├── three.min.js      ← vendored Three.js r149 (local, offline)
└── PRD.md            ← this document
```

### Dependencies

| Dependency | Source | Purpose |
|---|---|---|
| three.min.js r149 | Local (copied from Kage) | WebGL rendering, splines, lookAt |

---

## 6. How It Works (the lesson)

1. **Sections** — six `<section data-cam="0..5">`, each `min-height:100vh`.
   The page is normal scrollable editorial content.
2. **Waypoints** — `CAM` holds one `{ p, t, fov }` per section. `p` = where the
   camera stands, `t` = where it looks, `fov` = lens width.
3. **Anchors** — `measure()` maps each section's midpoint to a scroll offset.
4. **Progress** — `progressFor(scrollY)` converts scroll pixels into a
   continuous shot number 0..5.
5. **Smoothing** — `RIG.smooth = ease(RIG.smooth, RIG.prog, LAMBDA, dt)`:
   a critically-damped chase. `LAMBDA` is the entire "feel."
6. **Apply** — sample both splines at `u = smooth / 5`, lerp FOV between the
   bracketing waypoints, add mouse parallax, then `position.copy + lookAt`.

### Exercise list (embedded in the page)

1. Change `CAM[0].p` → intro shot swings
2. Change `TENSION` (0 → .9) → path bends
3. Change `LAMBDA` (1 → 20) → snap vs. glide
4. Add a 6th waypoint + `<section data-cam="6">` → new chapter
5. Change only `t` → reframe without moving the path
6. Raise `fov` → wider, more nervous lens

---

## 7. How to Run

```
python -m http.server 4173 --bind 127.0.0.1   # from class-ideas/kage/
```

then open http://127.0.0.1:4173/camera-workshop/

Review hooks: `?shot=0..5` jumps to a shot deterministically. The HUD
(top-right, toggleable) shows shot number, raw vs. smoothed progress, camera
position, and FOV live.

---

## 8. License Note

Derived from Kage (Meng To), which grants **no license** for reuse or
redistribution. Local educational use only — do not publish. Three.js itself
remains under its included MIT license.
