# Scroll Camera Rig — Demo Prompts

Demo: `demo/index.html` — a minimal scroll-camera rig: 4 waypoints, 2 splines,
1 damp rate, ~150 lines. The camera is the feature; the scene is placeholders.

## Minimal prompt

> Build a scroll-driven Three.js camera page. Every section is
> `min-height:100vh` with `data-cam="n"`. A `CAM` table holds one waypoint per
> section: `{ p:[x,y,z], t:[x,y,z], fov }`. Two CatmullRomCurve3 splines — one
> through all `p`, one through all `t`. Scroll maps to a continuous shot number;
> `ease(smooth, prog, 5.2, dt)` glides it. Sample both splines at `u=smooth/N`,
> lerp FOV, `lookAt`. Placeholder scene: ground plane, fog, a few primitives.

## Recreation prompt (Kage camera only)

> Recreate the camera system of Kage (github.com/MengTo/kage), not the content:
> 6 waypoints `{ p, t, fov }` for hero + 4 chapters + footer; two CatmullRom
> splines with tension .42; `progressFor(scrollY)` with per-section midpoint
> anchors; critically-damped ease at 5.2; mouse parallax at 62% on position and
> 20% on target, fading after shot 1.6; `?shot=0..5` deterministic jumps;
> `prefers-reduced-motion` disables the glide. Use a placeholder scene — cubes,
> a moon sphere, colored lanterns.

## Remix prompt (class exercise)

> Take the demo and make a "camera workshop" page where students learn by
> editing: a clearly-marked `CAM` table with comments on `p`, `t`, `fov`; a
> `TENSION` and `LAMBDA` constant; a live HUD showing shot number, smooth vs
> progress, camera position and FOV; and a numbered exercise list (change a
> waypoint, bend the spline, change the damp rate, add a chapter). Keep it one
> file, vendored three.min.js, no build step.

## Guardrails

- Anchors must be monotonic (`anchors[i] >= anchors[i-1] + 1`).
- Compose for wide frames; step back on tall screens or the shot crops.
- Respect `prefers-reduced-motion`.
- `?shot=n` must produce identical states on reload.
- No network requests — vendor three.min.js locally.
