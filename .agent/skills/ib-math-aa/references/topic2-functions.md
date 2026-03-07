# Topic 2: Functions

## 2.1 Quadratic Transformations
```python
from manim import *

class QuadraticTransform(Scene):
    '''IB Topic 2: Transformations of y = x²'''
    def construct(self):
        title = Text("Quadratic Transformations", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-4, 4], y_range=[-2, 6], x_length=7, y_length=5)
        axes.move_to(ORIGIN)
        self.play(Create(axes), run_time=0.8)
        
        # Base parabola
        base = axes.plot(lambda x: x**2, color=WHITE)
        base_label = MathTex("y = x^2", font_size=28).to_corner(UL)
        self.play(Create(base), Write(base_label))
        self.wait(0.5)
        
        # Transformed
        transformed = axes.plot(lambda x: 2*(x-1)**2 - 1, color="#ffb74d")
        trans_label = MathTex("y = 2(x-1)^2 - 1", font_size=28, color="#ffb74d")
        trans_label.next_to(base_label, DOWN, aligned_edge=LEFT)
        
        self.play(Transform(base.copy(), transformed), Write(trans_label))
        self.wait(2)
```

## 2.2 Exponential vs Logarithmic
```python
from manim import *

class ExpLogComparison(Scene):
    '''IB Topic 2: Exponential and Logarithmic Functions'''
    def construct(self):
        title = Text("Exponential vs Logarithmic", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-2, 4], y_range=[-2, 4], x_length=6, y_length=5)
        axes.move_to(ORIGIN)
        self.play(Create(axes))
        
        # y = e^x
        exp_graph = axes.plot(lambda x: np.exp(x), x_range=[-2, 1.5], color="#4fc3f7")
        exp_label = MathTex("y = e^x", color="#4fc3f7", font_size=28).to_corner(UR)
        
        # y = ln(x)
        log_graph = axes.plot(lambda x: np.log(x), x_range=[0.1, 4], color="#81c784")
        log_label = MathTex("y = \\ln x", color="#81c784", font_size=28)
        log_label.next_to(exp_label, DOWN, aligned_edge=RIGHT)
        
        # y = x (line of reflection)
        identity = axes.plot(lambda x: x, color=GRAY, stroke_opacity=0.5)
        
        self.play(Create(exp_graph), Write(exp_label))
        self.play(Create(log_graph), Write(log_label))
        self.play(Create(identity))
        
        # Show they are inverses
        inverse_note = Text("Inverse functions", font_size=24, color="#f06292")
        inverse_note.to_edge(DOWN)
        self.play(FadeIn(inverse_note))
        self.wait(2)
```

## 2.3 Piecewise Function
```python
from manim import *

class PiecewiseFunction(Scene):
    '''IB Topic 2: Piecewise Function Definition'''
    def construct(self):
        title = Text("Piecewise Functions", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-4, 4], y_range=[-1, 5], x_length=7, y_length=5)
        axes.move_to(ORIGIN)
        self.play(Create(axes))
        
        # Three pieces with different colors
        piece1 = axes.plot(lambda x: x + 2, x_range=[-3, -1], color=BLUE)
        piece2 = axes.plot(lambda x: x**2, x_range=[-1, 2], color=GREEN)
        piece3 = axes.plot(lambda x: 4, x_range=[2, 3.5], color=RED)
        
        self.play(Create(piece1), run_time=0.8)
        self.play(Create(piece2), run_time=0.8)
        self.play(Create(piece3), run_time=0.8)
        
        # Definition in corner
        definition = MathTex(
            r"f(x) = \begin{cases} x+2 & x < -1 \\ x^2 & -1 \leq x \leq 2 \\ 4 & x > 2 \end{cases}",
            font_size=28
        ).to_corner(DR)
        
        self.play(Write(definition))
        self.wait(2)
```

## 2.4 Domain and Range
```python
from manim import *

class DomainRange(Scene):
    '''IB Topic 2: Domain and Range Visualization'''
    def construct(self):
        title = Text("Domain and Range", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-4, 4], y_range=[-2, 4], x_length=7, y_length=5)
        axes.move_to(ORIGIN)
        
        # Function: sqrt(x)
        func = axes.plot(lambda x: np.sqrt(x), x_range=[0, 4], color="#4fc3f7")
        
        self.play(Create(axes), Create(func))
        
        # Highlight domain on x-axis
        domain_line = Line(axes.c2p(0, 0), axes.c2p(4, 0), color=GREEN, stroke_width=6)
        domain_label = MathTex(r"\text{Domain: } x \geq 0", font_size=28, color=GREEN)
        domain_label.to_corner(DL)
        
        # Highlight range on y-axis
        range_line = Line(axes.c2p(0, 0), axes.c2p(0, 2), color=ORANGE, stroke_width=6)
        range_label = MathTex(r"\text{Range: } y \geq 0", font_size=28, color=ORANGE)
        range_label.to_corner(DR)
        
        self.play(Create(domain_line), Write(domain_label))
        self.play(Create(range_line), Write(range_label))
        self.wait(2)
```
