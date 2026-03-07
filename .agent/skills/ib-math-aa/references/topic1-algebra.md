# Topic 1: Number & Algebra

## 1.1 Arithmetic Sequence
```python
from manim import *

class ArithmeticSequence(Scene):
    '''IB Topic 1: Arithmetic Sequences - Show nth term formula'''
    def construct(self):
        # Title
        title = Text("Arithmetic Sequence", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Sequence visualization
        terms = VGroup(*[
            MathTex(f"a_{{{i+1}}}", font_size=36) for i in range(5)
        ]).arrange(RIGHT, buff=1)
        terms.move_to(ORIGIN + UP)
        
        arrows = VGroup(*[
            MathTex("+d", font_size=28, color="#81c784").next_to(
                terms[i], DOWN, buff=0.3
            ) for i in range(4)
        ])
        
        self.play(LaggedStart(*[Write(t) for t in terms], lag_ratio=0.3))
        self.play(LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.2))
        
        # Formula
        formula = MathTex(r"u_n = u_1 + (n-1)d", font_size=40, color="#ffb74d")
        formula.to_edge(DOWN, buff=1)
        box = SurroundingRectangle(formula, color=WHITE, buff=0.2)
        
        self.play(Write(formula), Create(box))
        self.wait(2)
```

## 1.2 Geometric Series Sum
```python
from manim import *

class GeometricSeriesSum(Scene):
    '''IB Topic 1: Sum of Geometric Series'''
    def construct(self):
        title = Text("Geometric Series", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Series expansion
        series = MathTex(r"S_n = a + ar + ar^2 + \cdots + ar^{n-1}", font_size=32)
        series.move_to(UP)
        self.play(Write(series), run_time=2)
        
        # Sum formula
        sum_formula = MathTex(r"S_n = \frac{a(1-r^n)}{1-r}", font_size=40, color="#81c784")
        sum_formula.move_to(DOWN)
        
        self.play(TransformMatchingShapes(series.copy(), sum_formula), run_time=1.5)
        
        # Condition
        condition = MathTex(r"|r| < 1 \text{ for convergence}", font_size=28, color="#f06292")
        condition.to_edge(DOWN)
        self.play(FadeIn(condition))
        self.wait(2)
```

## 1.3 Compound Interest
```python
from manim import *

class CompoundInterest(Scene):
    '''IB Topic 1: Compound Interest Growth'''
    def construct(self):
        title = Text("Compound Interest", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Formula
        formula = MathTex(r"A = P\left(1 + \frac{r}{n}\right)^{nt}", font_size=36)
        formula.move_to(UP * 0.5)
        self.play(Write(formula), run_time=1.5)
        
        # Labels
        labels = VGroup(
            MathTex(r"P = \text{Principal}", font_size=24, color="#81c784"),
            MathTex(r"r = \text{Annual rate}", font_size=24, color="#81c784"),
            MathTex(r"n = \text{Compounds/year}", font_size=24, color="#81c784"),
            MathTex(r"t = \text{Time in years}", font_size=24, color="#81c784"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        labels.to_corner(DL, buff=0.5)
        
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.3))
        self.wait(2)
```

## 1.4 Logarithm Laws
```python
from manim import *

class LogarithmLaws(Scene):
    '''IB Topic 1: Laws of Logarithms'''
    def construct(self):
        title = Text("Logarithm Laws", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        laws = VGroup(
            MathTex(r"\log_a(xy) = \log_a x + \log_a y"),
            MathTex(r"\log_a\left(\frac{x}{y}\right) = \log_a x - \log_a y"),
            MathTex(r"\log_a(x^n) = n\log_a x"),
            MathTex(r"\log_a a = 1, \quad \log_a 1 = 0"),
        ).arrange(DOWN, buff=0.5)
        
        for i, law in enumerate(laws):
            law.set_color(["#4fc3f7", "#81c784", "#ffb74d", "#f06292"][i])
        
        self.play(LaggedStart(*[Write(l) for l in laws], lag_ratio=0.5))
        self.wait(2)
```
