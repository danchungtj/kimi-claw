---
name: IB Mathematics AA Templates
description: Ready-to-use Manim templates for IB Mathematics Analysis and Approaches curriculum. Covers all 5 topics with SL and HL content.
---

# IB Mathematics AA Templates

Use this skill when generating Manim animations for IB Mathematics Analysis and Approaches topics.

## Curriculum Topics

| Topic | Reference File | Key Concepts |
|-------|---------------|--------------|
| 1. Number & Algebra | `topic1-algebra.md` | Sequences, series, logs, exponents |
| 2. Functions | `topic2-functions.md` | Transformations, quadratics, piecewise |
| 3. Geometry & Trig | `topic3-geometry.md` | Unit circle, vectors, 3D solids |
| 4. Statistics & Probability | `topic4-statistics.md` | Distributions, probability trees |
| 5. Calculus | `topic5-calculus.md` | Derivatives, integrals, optimization |

## How to Use

1. **Identify the IB topic** from the user's request
2. **Load the relevant reference file** from the `references/` folder
3. **Use templates as starting points** - modify as needed
4. **Follow IB notation conventions** (e.g., f'(x) for derivatives)

## Template Pattern

All templates follow this structure:
```python
from manim import *

class TopicScene(Scene):
    '''
    IB Topic: [Topic Number - Subtopic]
    Learning Objective: [What students learn]
    Timing: ~15-30 seconds
    '''
    def construct(self):
        self.show_title()      # 0-3s: Topic introduction
        self.show_concept()    # 3-10s: Main visualization
        self.show_formula()    # 10-15s: Mathematical notation
```

## Color Conventions (IB Style)

- **Primary (Blue)**: `#4fc3f7` - Main mathematical objects
- **Secondary (Green)**: `#81c784` - Supporting elements, solutions
- **Highlight (Orange)**: `#ffb74d` - Key points, answers
- **Emphasis (Pink)**: `#f06292` - Warnings, important notes

## Quick Reference

### Topic 1 Triggers
- "arithmetic sequence", "geometric series", "compound interest", "logarithm laws"

### Topic 2 Triggers
- "quadratic transformation", "exponential function", "piecewise function", "domain and range"

### Topic 3 Triggers
- "unit circle", "sine cosine", "vector addition", "3D solid"

### Topic 4 Triggers
- "normal distribution", "probability tree", "box plot", "correlation"

### Topic 5 Triggers
- "derivative", "tangent line", "integral", "optimization", "area under curve"
