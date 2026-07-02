# Slide Image Style Guide

## Visual Direction

Minimalist, iconic, single-line editorial illustrations in the style of Anthropic's brand imagery and The School of Life sketches. The drawings should feel **human, hand-drawn, and conceptual** — not photorealistic or AI-slick.

## Core Style Rules

1. **Single continuous line drawings**
   - Figures and objects are built from one unbroken, flowing contour line.
   - Lines are thin, confident, and slightly imperfect — never vector-perfect.

2. **Minimal and iconic**
   - Reduce each idea to its simplest symbolic form.
   - Prefer one central figure or metaphor over complex scenes.
   - Leave generous negative space.

3. **Hand-drawn texture**
   - Slight wobble, sketch marks, and organic line weight variation are desirable.
   - Occasional light scribbles, dots, or abstract marks can add energy.

4. **Color palette**
   - **Backgrounds:** deep teal, dark navy, or charcoal (#0b1220 region). This matches the slide deck's dark mode.
   - **Line work:** warm off-white, cream, or pale gold (#f6f7f9 / #f5b923 region).
   - **Accents:** teal (#00d4aa) or warm gold (#f5b923) for emphasis.
   - Avoid brown, beige, or terracotta backgrounds — the blog images used those, but slides need dark backgrounds so text overlays remain readable.

5. **No text, no labels, no UI**
   - Illustrations must be purely visual.
   - No letters, numbers, buttons, screens with text, or detailed interfaces.

6. **Mood**
   - Thoughtful, calm, slightly melancholic or hopeful.
   - Human-centric. Technology is suggested abstractly, not depicted literally.

## Prompt Formula

```
Minimalist single-line drawing, [subject / metaphor], hand-drawn continuous contour line, thin warm-cream line on a deep dark teal background, small teal and gold accent marks, generous negative space, iconic editorial illustration, no text, no photorealism, no brown tones, 16:9 wide composition
```

## Per-Slide Concepts

| Slide | Concept | Suggested Motif |
|---|---|---|
| 1 Title | AI + teaching | Abstract neural pathways merging with an open book |
| 3 ATM Myth | Past vs. present automation | Vintage cash register and modern card reader as simple line icons |
| 4 Jevons Paradox | Efficiency → demand | Steam engine piston with rising spiral of energy |
| 5 Innovator's Dilemma | Resistance to change | Old desk facing a glowing new doorway |
| 7 Augmented | Work expands | Four small icons: plane, spreadsheet, pen, house frame |
| 9 What AI Handles | Automation of tasks | Hand passing papers to a simple mechanical arm |
| 10 What AI Fails At | Human connection | Teacher and student facing each other, heads close |
| 13 Polarization | Diverging paths | Single figure at a fork, one path bright, one dim |
| 16 Stability | Strong foundation | Solid cube with a small sprouting plant |
| 17 Adaptability | Riding change | Figure balancing on a curling wave |
| 18 Creativity | Invisible made visible | Lightbulb with abstract shapes floating out |
| 20 Conclusion | Human + AI partnership | Two figures side by side, one drawn, one suggested by lines |

## Technical Specs

- Format: PNG
- Resolution: 1920 × 1080
- Model: google/nano-banana-pro via scripts/replicate_generate.py
- After generation: compress to JPG via scripts/compress.py (target <100KB)
- HTML references compressed JPG
