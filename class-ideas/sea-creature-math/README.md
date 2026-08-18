# Sea Creature from One Line of Math

A recreation of the famous **#つぶやきProcessing** (Tsubuyaki Processing) one-liner that generates a sea-creature-like form from a single compressed formula.

## Files

| File | Description |
|------|-------------|
| `index.html` | Faithful reproduction of the original formula. Clean, minimal, 400x400 canvas. |
| `explained.html` | Interactive version with sliders and step-by-step breakdown of the math. |

## The Formula (Original)

```js
a=(y,d=mag(k=(4+cos(i/9-t*2))*cos(i/35),e=y/7-13)+sin(e/9+t/2)-4)=>
  point((q=2*sin(k*3)-y/35*k*(9+k*sin(cos(e)*9-d*2+t)))+40*cos(c=d-t)+200,q*sin(c)+d*35)

t=0,draw=$=>{t||createCanvas(w=400,w);background(9).stroke(w,96);for(t+=PI/80,i=1e4;i--;a(i/235)}
```

## How It Works

1. **Parameter sweep**: Loop `i` from 10,000 down to 0. Each `i` becomes `y = i / 235`.
2. **Base oscillation (`k`)**: Two cosine waves at different frequencies create the creature's backbone curve.
3. **Warped distance (`d`)**: `mag(k, e)` computes radial distance; adding `sin(e/9 + t/2)` warps it into an organic, breathing shape.
4. **Body silhouette (`q`)**: A sine term minus a carved-out term creates the jellyfish bell and trailing tendrils.
5. **Rotation & placement**: `c = d - t` rotates each point in time. Offset by +200 to center on canvas; `d*35` spreads points vertically.

The result is **10,000 semi-transparent points per frame**. No explicit lines — the creature emerges purely from point density and motion.

## Key Insight for Students

> Complex, organic forms can emerge from simple mathematical primitives (sine, cosine, distance) when layered and repeated at high density. The art is in choosing the right coefficients.

## Interactive Controls (explained.html)

- **Time Speed**: Slow down or speed up the animation
- **Point Count**: Reduce for performance, increase for density
- **Stroke Alpha**: Control transparency / glow intensity
- **Hue Shift**: Recolor the creature

## Running Locally

Both files use p5.js from CDN. Just open either HTML file in a browser — no build step needed.

## Source

Original tweet by [@yuruyurau](https://twitter.com/yuruyurau) — #つぶやきProcessing community.
