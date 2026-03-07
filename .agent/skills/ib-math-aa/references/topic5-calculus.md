# Topic 5: Calculus

## 5.1 Derivative as Limit
```python
from manim import *

class DerivativeLimit(Scene):
    '''IB Topic 5: Derivative as Limit of Secant Lines'''
    def construct(self):
        title = Text("Derivative as Limit", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-1, 4], y_range=[-1, 8], x_length=6, y_length=5)
        axes.move_to(ORIGIN)
        
        func = axes.plot(lambda x: x**2, x_range=[0, 3], color="#4fc3f7")
        
        self.play(Create(axes), Create(func))
        
        # Point of tangency
        a = 1
        point_a = Dot(axes.c2p(a, a**2), color=RED)
        
        # Secant lines approaching tangent
        for h in [1.5, 1, 0.5, 0.2]:
            point_b = Dot(axes.c2p(a+h, (a+h)**2), color=YELLOW)
            secant = Line(
                axes.c2p(a-0.5, a**2 - 0.5*(2*a + h)),
                axes.c2p(a+h+0.5, (a+h)**2 + 0.5*(2*a + h)),
                color=GREEN
            )
            self.play(Create(secant), Create(point_b), run_time=0.5)
            self.wait(0.3)
            self.remove(secant, point_b)
        
        # Final tangent
        tangent = Line(axes.c2p(0, -1), axes.c2p(2.5, 4), color=RED)
        self.play(Create(tangent), Create(point_a))
        
        # Formula
        formula = MathTex(r"f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}", font_size=28)
        formula.to_edge(DOWN)
        self.play(Write(formula))
        self.wait(2)
```

## 5.2 Optimization
```python
from manim import *

class Optimization(Scene):
    '''IB Topic 5: Optimization - Maximum Rectangle Area'''
    def construct(self):
        title = Text("Optimization", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-1, 4], y_range=[0, 10], x_length=6, y_length=4)
        axes.move_to(LEFT*2)
        
        # Parabola constraint
        parabola = axes.plot(lambda x: 9 - x**2, x_range=[0, 3], color="#4fc3f7")
        self.play(Create(axes), Create(parabola))
        
        # Optimal rectangle at x = sqrt(3)
        x_opt = np.sqrt(3)
        rect = Rectangle(
            width=2*x_opt/3*6/4, height=(9-x_opt**2)/10*4,
            color=GREEN, fill_opacity=0.5
        )
        rect.move_to(axes.c2p(x_opt/2, (9-x_opt**2)/2))
        
        self.play(Create(rect))
        
        # Solution
        solution = VGroup(
            MathTex(r"A(x) = 2x(9-x^2)", font_size=24),
            MathTex(r"A'(x) = 18 - 6x^2 = 0", font_size=24),
            MathTex(r"x = \sqrt{3}", font_size=24, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(DR)
        
        self.play(Write(solution))
        self.wait(2)
```

## 5.3 Area Under Curve (Riemann Sums)
```python
from manim import *

class RiemannSum(Scene):
    '''IB Topic 5: Riemann Sums to Integral'''
    def construct(self):
        title = Text("Riemann Sums", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[0, 4], y_range=[0, 5], x_length=6, y_length=4)
        axes.move_to(ORIGIN)
        
        func = axes.plot(lambda x: 0.5*x**2, x_range=[0, 3], color="#4fc3f7")
        self.play(Create(axes), Create(func))
        
        # Increasing number of rectangles
        for n_rects in [4, 8, 16]:
            rects = axes.get_riemann_rectangles(
                func, x_range=[0, 3], dx=3/n_rects,
                color=GREEN, fill_opacity=0.5
            )
            self.play(Create(rects), run_time=1)
            self.wait(0.5)
            if n_rects < 16:
                self.remove(rects)
        
        # Integral
        integral = MathTex(
            r"\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^n f(x_i)\Delta x",
            font_size=28
        ).to_edge(DOWN)
        self.play(Write(integral))
        self.wait(2)
```

## 5.4 Chain Rule
```python
from manim import *

class ChainRule(Scene):
    '''IB Topic 5: Chain Rule Visualization'''
    def construct(self):
        title = Text("Chain Rule", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Composition diagram
        box_f = Rectangle(width=2, height=1, color=BLUE)
        box_g = Rectangle(width=2, height=1, color=GREEN)
        
        box_g.shift(LEFT*3)
        box_f.shift(RIGHT*0)
        
        label_g = MathTex("g", font_size=36).move_to(box_g)
        label_f = MathTex("f", font_size=36).move_to(box_f)
        
        arrow1 = Arrow(LEFT*5, box_g.get_left(), buff=0.1)
        arrow2 = Arrow(box_g.get_right(), box_f.get_left(), buff=0.1)
        arrow3 = Arrow(box_f.get_right(), RIGHT*3, buff=0.1)
        
        x_label = MathTex("x", font_size=28).next_to(arrow1, UP)
        gx_label = MathTex("g(x)", font_size=28).next_to(arrow2, UP)
        fgx_label = MathTex("f(g(x))", font_size=28).next_to(arrow3, UP)
        
        self.play(Create(box_g), Create(box_f), Write(label_g), Write(label_f))
        self.play(Create(arrow1), Create(arrow2), Create(arrow3))
        self.play(Write(x_label), Write(gx_label), Write(fgx_label))
        
        # Formula
        formula = MathTex(
            r"\frac{d}{dx}[f(g(x))] = f'(g(x)) \cdot g'(x)",
            font_size=36, color="#ffb74d"
        ).to_edge(DOWN)
        box = SurroundingRectangle(formula, color=WHITE)
        
        self.play(Write(formula), Create(box))
        self.wait(2)
```

## 5.5 Fundamental Theorem of Calculus (HL)
```python
from manim import *

class FTC(Scene):
    '''IB Topic 5 (HL): Fundamental Theorem of Calculus'''
    def construct(self):
        title = Text("Fundamental Theorem", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Part 1
        part1 = MathTex(
            r"\frac{d}{dx}\int_a^x f(t)\,dt = f(x)",
            font_size=32
        )
        part1.move_to(UP)
        
        # Part 2
        part2 = MathTex(
            r"\int_a^b f(x)\,dx = F(b) - F(a)",
            font_size=32
        )
        part2.move_to(DOWN)
        
        label1 = Text("Part 1 (Derivative of integral)", font_size=20, color=GRAY)
        label1.next_to(part1, UP)
        
        label2 = Text("Part 2 (Evaluation)", font_size=20, color=GRAY)
        label2.next_to(part2, UP)
        
        self.play(Write(label1), Write(part1))
        self.wait(1)
        self.play(Write(label2), Write(part2))
        
        # Connection
        connection = MathTex(r"F'(x) = f(x)", font_size=28, color="#81c784")
        connection.to_edge(DOWN)
        self.play(Write(connection))
        self.wait(2)
```
