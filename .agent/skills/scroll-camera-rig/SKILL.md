---
name: "scroll-camera-rig"
description: "Builds scroll-driven Three.js camera rigs from editable waypoints (position, lookAt, FOV) using CatmullRom splines and damped easing. Invoke when creating scroll-camera 3D pages, camera-movement lessons, or Kage-style scroll stories."
---

# Scroll Camera Rig (Three.js)

Turn page scroll into a cinematic camera path. The whole system is three knobs
— a waypoint table, a spline tension, and a damp rate — plus ~60 lines of rig
code. No scroll library, no GSAP, no build step.

Derived from Kage by Meng To (github.com/MengTo/kage, no license — local
educational use only). Canonical teaching build:
`class-ideas/kage/camera-workshop/index.html`.

## When to Use

Dan says (or intent matches):

- "Build a scroll-driven 3D camera / camera path"
- "Make a scroll storytelling page in Three.js"
- "Teach camera movement as a lesson" / "camera workshop"
- "Remix Kage" / "strip the Kage camera rig for a class"
- "Multiple shots that change as you scroll"

Use over a framework approach when the deliverable is one HTML file, zero
dependencies, and the camera IS the feature.

## Core Idea

Every shot is one waypoint:

```js
const CAM = [
  { p: [0, 4.5, 16], t: [0, 6, -10], fov: 40 },  // p = camera position
  { p: [-6, 3, 12], t: [1.2, 5.5, -12], fov: 46 },// t = look-at target
  // ... one per section
];
```

- Two `CatmullRomCurve3` splines — one through all `p`, one through all `t`.
  Sampled at the same `u`, so the shot and its look-at arrive together.
- `progressFor(scrollY)` maps scroll pixels to a continuous shot number 0..N-1
  using each section's midpoint as an anchor.
- `ease(smooth, prog, LAMBDA, dt)` chases the target without overshoot —
  `LAMBDA` is the entire "feel" of the camera.
- `applyCamera()` samples both splines, lerps FOV between waypoints, adds mouse
  parallax, then `position.copy + lookAt`.

## The Recipe

1. **Sections**: `<section data-cam="0">…</section>`, one per shot. Each
   `min-height:100vh`. The page is scrollable editorial content, not a slider.
2. **Waypoints**: one `CAM` entry per section (index must match `data-cam`).
3. **Anchors**: `measure()` sets `anchors[i]` to each section's midpoint
   (first = 0, last = maxScroll, monotonic-clamped).
4. **Progress**: `progressFor(scrollY)` → 0..N-1 continuous.
5. **Smooth**: `RIG.smooth = ease(RIG.smooth, RIG.prog, LAMBDA, dt)`.
6. **Apply**: spline `getPoint(u)`, FOV lerp, parallax, `lookAt`, done.

## Defaults

| Knob | Default | Effect |
|---|---|---|
| `TENSION` | `0.42` | 0 = straight lines, .9 = swooping arcs |
| `LAMBDA`  | `5.2`  | 1 = floaty, 20 = locked to scroll |
| Waypoints | 6 | hero + 4 chapters + footer |
| FOV range | 36–48 | wider FOV = more nervous, open frame |
| Parallax  | `mx*.62` pos, `mx*.20` target | hand-held drift, never breaks frame |
| Pixel ratio | `min(dpr, 2)` | mobile GPU guard |

## Pitfalls

- **Tall screens crop the shot.** Compose waypoints for a wide frame, then step
  back along the view axis when `aspect < 1.62` (see Kage's `fitAspect`).
- **Anchor monotonicity.** Clamp each anchor `>= previous + 1` or `progressFor`
  can backtrack.
- **Reduce motion.** When `prefers-reduced-motion`, set `RIG.smooth = RIG.prog`
  (no glide) — reading must survive.
- **The `damp` name collision.** Use one easing helper; don't shadow it.
- **Post is optional.** Kage's bloom/grain/vignette are independent; a rig with
  plain `renderer.render` is a complete lesson.
- **No license upstream.** Kage carries no license; keep remixes local/teaching
  only and attribute.

## Class Exercises (camera workshop)

1. Change `CAM[0].p` → the intro shot swings.
2. Change `TENSION` (0 → .9) → the path bends.
3. Change `LAMBDA` (1 → 20) → snap vs. glide.
4. Add a 6th waypoint + `<section data-cam="6">` → a new chapter.
5. Change only `t` → reframe without moving the path.
6. Raise `fov` in one shot → a wider, more nervous lens.

## Acceptance Checks

- [ ] `?shot=0..N-1` jumps to each shot deterministically
- [ ] Scroll all the way down and back — camera returns exactly
- [ ] No console errors; HUD shows smooth value gliding toward progress
- [ ] Works at desktop and ~390px width; no horizontal scrollbar
- [ ] `prefers-reduced-motion` removes the glide
- [ ] No network requests (three.min.js vendored, fonts system-only)

## Related

- Demo: `demo/index.html` (minimal, ~200 lines) + `demo/PROMPT.md`
- Full teaching build: `class-ideas/kage/camera-workshop/index.html`
- Original: `class-ideas/kage/` (full Kage experience)
- Upstream reference (MIT): MengTo/skills `threejs`, `cinematic-scroll-storytelling`,
  `build-game-camera-controls`
