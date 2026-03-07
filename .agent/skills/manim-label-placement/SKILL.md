---
name: Manim Label Placement
description: Patterns and rules to prevent overlapping labels, text, and visual elements in Manim animations. Critical for readable educational content.
---

# Label Placement & Overlap Prevention

Use this skill when generating Manim animations to ensure all labels, formulas, and text are properly positioned without overlapping.

## The Overlap Problem

Common issues:
- Labels on top of graph lines (unreadable)
- Multiple labels stacking in same corner
- Formula boxes overlapping with axes
- Point labels covering each other
- Text extending beyond frame

## Core Principles

### 1. Zone-Based Positioning

Divide the frame into zones and assign elements to specific zones:

```
┌─────────┬─────────┬─────────┐
│   UL    │   UP    │   UR    │ ← Titles, main formulas
├─────────┼─────────┼─────────┤
│  LEFT   │  CENTER │  RIGHT  │ ← Main content (graphs, shapes)
├─────────┼─────────┼─────────┤
│   DL    │  DOWN   │   DR    │ ← Secondary labels, definitions
└─────────┴─────────┴─────────┘
```

**Rule**: Never place two elements in the same zone.

### 2. Label Assignment Strategy

| Element Type | Primary Zone | Fallback Zone |
|--------------|--------------|---------------|
| Title | `UP` (to_edge) | - |
| Main formula | `UR` | `UL` |
| Graph | `CENTER` | - |
| Point labels | Near point + shift | Away from axis |
| Axis labels | Along axis edge | - |
| Definitions | `DL` or `DR` | `DOWN` |
| Legend | `UR` | `DR` |

## Anti-Overlap Patterns

### Pattern 1: Always Use `buff`

```python
# BAD - labels may touch
label.next_to(object, RIGHT)

# GOOD - explicit spacing
label.next_to(object, RIGHT, buff=0.3)
```

**Minimum buffs:**
- Text to object: `buff=0.2`
- Between labels: `buff=0.3`
- To edges: `buff=0.5`

### Pattern 2: Shift Away from Danger Zones

```python
# Point near origin - label would overlap axis
point = Dot(axes.c2p(0.5, 0.5))

# BAD
label.next_to(point, DOWN)  # May hit x-axis

# GOOD - shift away from axis
label.next_to(point, UR, buff=0.15)  # Upper-right, clear of axes
```

### Pattern 3: VGroup for Multiple Labels

```python
# BAD - labels may overlap
label1.to_corner(UR)
label2.to_corner(UR)  # Overlaps label1!

# GOOD - arrange as group
labels = VGroup(label1, label2, label3)
labels.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
labels.to_corner(UR, buff=0.5)
```

### Pattern 4: Background Rectangle for Contrast

```python
# When label MUST appear over a graph
label = MathTex("y = x^2")
label.add_background_rectangle(color=BLACK, opacity=0.8, buff=0.1)
label.next_to(graph.get_top(), UP)
```

### Pattern 5: Smart Point Label Placement

```python
def safe_label_direction(point_coords, axes):
    """Choose label direction that avoids axes"""
    x, y = point_coords
    
    if x < 0.5:  # Near y-axis
        return RIGHT
    elif y < 0.5:  # Near x-axis
        return UP
    else:
        return UR  # Default: upper-right
```

### Pattern 6: Corner Rotation for Many Labels

```python
# When you have 4+ labels, rotate through corners
corners = [UL, UR, DR, DL]
for i, label in enumerate(labels):
    label.to_corner(corners[i % 4], buff=0.5)
```

## Specific Scenarios

### Graph with Multiple Curves

```python
# Each curve label on different side
curve1_label.next_to(curve1.get_end(), RIGHT, buff=0.2)
curve2_label.next_to(curve2.get_end(), UR, buff=0.2)
curve3_label.next_to(curve3.get_start(), LEFT, buff=0.2)
```

### Piecewise Function Labels

```python
# Assign each piece a corner
labels = VGroup(
    piece1_label.to_corner(UL, buff=0.5),  # First piece → UL
    piece2_label.to_corner(UR, buff=0.5),  # Second piece → UR
    piece3_label.to_corner(DR, buff=0.5),  # Third piece → DR
)
```

### Derivative/Tangent Labels

```python
# Function label above, derivative below
func_label.to_corner(UR, buff=0.5)
deriv_label.to_corner(DR, buff=0.5)

# Tangent point label: offset from line
point_label.next_to(tangent_point, UL, buff=0.15)
```

### Coordinate Points

```python
# For points near axes, always shift AWAY from axes
point = axes.c2p(2, 3)
label = MathTex("(2, 3)", font_size=24)

# Check which quadrant and offset accordingly
if x > 0 and y > 0:  # Quadrant I
    label.next_to(point, UR, buff=0.1)
elif x < 0 and y > 0:  # Quadrant II
    label.next_to(point, UL, buff=0.1)
# etc.
```

## Validation Checklist

Before finalizing any scene, verify:

- [ ] Title at TOP only, not overlapping graph area
- [ ] No two labels in the same corner
- [ ] Point labels shifted away from axes
- [ ] Graph curves have labels at their ENDS, not middle
- [ ] Formula box in corner, not center
- [ ] All `next_to()` calls have `buff` parameter
- [ ] Background rectangles added for text over busy areas

## Example: Clean Layout

```python
from manim import *

class CleanLayout(Scene):
    def construct(self):
        # ZONE: UP - Title only
        title = Text("Quadratic Function", font_size=36, color="#4fc3f7")
        title.to_edge(UP, buff=0.5)
        
        # ZONE: CENTER - Graph
        axes = Axes(x_range=[-3, 3], y_range=[-1, 5], x_length=6, y_length=4)
        graph = axes.plot(lambda x: x**2, color=BLUE)
        
        # ZONE: UR - Formula
        formula = MathTex("y = x^2", font_size=28)
        formula.to_corner(UR, buff=0.5)
        
        # ZONE: DL - Vertex label
        vertex_label = MathTex("\\text{Vertex: }(0, 0)", font_size=24)
        vertex_label.to_corner(DL, buff=0.5)
        
        # Point labels: AWAY from center
        point1 = Dot(axes.c2p(1, 1), color=RED)
        p1_label = MathTex("(1, 1)", font_size=20)
        p1_label.next_to(point1, UR, buff=0.1)  # UR = away from axes
        
        self.add(title, axes, graph, formula, vertex_label, point1, p1_label)
```
