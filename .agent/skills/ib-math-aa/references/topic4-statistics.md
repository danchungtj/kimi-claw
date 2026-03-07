# Topic 4: Statistics & Probability

## 4.1 Normal Distribution
```python
from manim import *

class NormalDistribution(Scene):
    '''IB Topic 4: Normal Distribution Curve'''
    def construct(self):
        title = Text("Normal Distribution", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        axes = Axes(x_range=[-4, 4], y_range=[0, 0.5], x_length=8, y_length=4)
        axes.move_to(DOWN*0.5)
        
        # Normal curve
        def normal(x):
            return np.exp(-x**2/2) / np.sqrt(2*np.pi)
        
        curve = axes.plot(normal, color="#4fc3f7")
        
        # Mean line
        mean_line = DashedLine(axes.c2p(0, 0), axes.c2p(0, 0.4), color=RED)
        mu_label = MathTex(r"\mu", font_size=28, color=RED).next_to(mean_line, UP)
        
        # Std dev markers
        std_markers = VGroup(*[
            DashedLine(axes.c2p(i, 0), axes.c2p(i, normal(i)), color=GRAY)
            for i in [-2, -1, 1, 2]
        ])
        
        self.play(Create(axes))
        self.play(Create(curve), run_time=2)
        self.play(Create(mean_line), Write(mu_label))
        self.play(Create(std_markers))
        
        # Notation
        notation = MathTex(r"X \sim N(\mu, \sigma^2)", font_size=32)
        notation.to_corner(UR)
        self.play(Write(notation))
        self.wait(2)
```

## 4.2 Probability Tree
```python
from manim import *

class ProbabilityTree(Scene):
    '''IB Topic 4: Probability Tree Diagram'''
    def construct(self):
        title = Text("Probability Tree", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Start node
        start = Dot(LEFT*4, color=WHITE)
        
        # First branch: A and A'
        a_node = Dot(LEFT*1 + UP*1.5)
        a_line = Line(start.get_center(), a_node.get_center())
        a_label = MathTex(r"P(A)", font_size=24, color=BLUE).next_to(a_line, UP)
        
        not_a_node = Dot(LEFT*1 + DOWN*1.5)
        not_a_line = Line(start.get_center(), not_a_node.get_center())
        not_a_label = MathTex(r"P(A')", font_size=24, color=RED).next_to(not_a_line, DOWN)
        
        # Second branches
        b_given_a = Dot(RIGHT*2 + UP*2.5)
        b_line1 = Line(a_node.get_center(), b_given_a.get_center())
        
        self.play(Create(start))
        self.play(Create(a_line), Create(not_a_line))
        self.play(Write(a_label), Write(not_a_label))
        self.play(Create(a_node), Create(not_a_node))
        
        # Product rule
        rule = MathTex(r"P(A \cap B) = P(A) \times P(B|A)", font_size=28)
        rule.to_edge(DOWN)
        self.play(Write(rule))
        self.wait(2)
```

## 4.3 Box Plot
```python
from manim import *

class BoxPlot(Scene):
    '''IB Topic 4: Box Plot Construction'''
    def construct(self):
        title = Text("Box Plot", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Number line
        line = NumberLine(x_range=[0, 100, 10], length=10, include_numbers=True)
        line.move_to(DOWN)
        self.play(Create(line))
        
        # Box plot values: min=10, Q1=25, median=45, Q3=70, max=90
        min_val, q1, median, q3, max_val = 10, 25, 45, 70, 90
        
        # Box
        box = Rectangle(
            width=(q3-q1)/10, height=1, 
            fill_color=BLUE, fill_opacity=0.5
        )
        box.move_to(line.n2p((q1+q3)/2) + UP*0.5)
        
        # Median line
        median_line = Line(
            line.n2p(median) + UP*0.5 - UP*0.5,
            line.n2p(median) + UP*1.5 - UP*0.5,
            color=RED, stroke_width=3
        )
        
        # Whiskers
        left_whisker = Line(line.n2p(min_val)+UP*0.5, line.n2p(q1)+UP*0.5)
        right_whisker = Line(line.n2p(q3)+UP*0.5, line.n2p(max_val)+UP*0.5)
        
        self.play(Create(box))
        self.play(Create(median_line))
        self.play(Create(left_whisker), Create(right_whisker))
        
        # Labels
        labels = VGroup(
            MathTex(r"Q_1", font_size=24).next_to(line.n2p(q1), UP*2),
            MathTex(r"Q_2", font_size=24, color=RED).next_to(line.n2p(median), UP*2),
            MathTex(r"Q_3", font_size=24).next_to(line.n2p(q3), UP*2),
        )
        self.play(*[Write(l) for l in labels])
        self.wait(2)
```

## 4.4 Binomial Distribution
```python
from manim import *
from scipy.special import comb

class BinomialDistribution(Scene):
    '''IB Topic 4: Binomial Distribution Bar Chart'''
    def construct(self):
        title = Text("Binomial Distribution", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        n, p = 10, 0.5
        
        # Calculate probabilities
        probs = [comb(n, k) * (p**k) * ((1-p)**(n-k)) for k in range(n+1)]
        
        # Bar chart
        chart = BarChart(
            values=probs,
            bar_names=[str(i) for i in range(n+1)],
            y_range=[0, 0.3, 0.1],
            bar_colors=[BLUE]
        )
        chart.scale(0.8).move_to(DOWN*0.5)
        
        self.play(Create(chart), run_time=2)
        
        # Formula
        formula = MathTex(r"P(X=k) = \binom{n}{k}p^k(1-p)^{n-k}", font_size=28)
        formula.to_corner(UR)
        self.play(Write(formula))
        self.wait(2)
```
