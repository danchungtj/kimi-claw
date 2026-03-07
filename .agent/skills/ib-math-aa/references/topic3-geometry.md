# Topic 3: Geometry & Trigonometry

## 3.1 Unit Circle with Sine/Cosine
```python
from manim import *

class UnitCircle(Scene):
    '''IB Topic 3: Unit Circle with Sine and Cosine'''
    def construct(self):
        title = Text("Unit Circle", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Circle and axes
        circle = Circle(radius=2, color=WHITE)
        axes = Axes(x_range=[-2.5, 2.5], y_range=[-2.5, 2.5], x_length=5, y_length=5)
        axes.move_to(ORIGIN)
        
        self.play(Create(axes), Create(circle))
        
        # Angle and point
        angle = 45 * DEGREES
        point = Dot(circle.point_at_angle(angle), color="#ffb74d")
        radius_line = Line(ORIGIN, circle.point_at_angle(angle), color="#4fc3f7")
        
        # Projections
        cos_line = DashedLine(circle.point_at_angle(angle), 
                              [2*np.cos(angle), 0, 0], color=GREEN)
        sin_line = DashedLine(circle.point_at_angle(angle), 
                              [0, 2*np.sin(angle), 0], color=RED)
        
        cos_label = MathTex(r"\cos\theta", font_size=24, color=GREEN).next_to(cos_line, DOWN)
        sin_label = MathTex(r"\sin\theta", font_size=24, color=RED).next_to(sin_line, LEFT)
        
        self.play(Create(radius_line), Create(point))
        self.play(Create(cos_line), Create(sin_line))
        self.play(Write(cos_label), Write(sin_label))
        self.wait(2)
```

## 3.2 Sine Rule
```python
from manim import *

class SineRule(Scene):
    '''IB Topic 3: Sine Rule for Non-Right Triangles'''
    def construct(self):
        title = Text("Sine Rule", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Triangle
        A, B, C = LEFT*2 + DOWN, RIGHT*2 + DOWN, UP*1.5
        triangle = Polygon(A, B, C, color=WHITE)
        self.play(Create(triangle))
        
        # Labels
        labels = VGroup(
            MathTex("A", font_size=28).next_to(A, DL, buff=0.1),
            MathTex("B", font_size=28).next_to(B, DR, buff=0.1),
            MathTex("C", font_size=28).next_to(C, UP, buff=0.1),
            MathTex("a", font_size=28, color=RED).move_to((B+C)/2 + RIGHT*0.3),
            MathTex("b", font_size=28, color=GREEN).move_to((A+C)/2 + LEFT*0.3),
            MathTex("c", font_size=28, color=BLUE).move_to((A+B)/2 + DOWN*0.3),
        )
        self.play(*[Write(l) for l in labels])
        
        # Formula
        formula = MathTex(
            r"\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}",
            font_size=36
        ).to_edge(DOWN)
        box = SurroundingRectangle(formula, color="#ffb74d")
        
        self.play(Write(formula), Create(box))
        self.wait(2)
```

## 3.3 Vector Addition
```python
from manim import *

class VectorAddition(Scene):
    '''IB Topic 3: Vector Addition (Tip-to-Tail)'''
    def construct(self):
        title = Text("Vector Addition", font_size=42, color="#4fc3f7")
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        
        # Vectors
        vec_a = Arrow(ORIGIN, RIGHT*3 + UP*1, color=BLUE, buff=0)
        vec_b = Arrow(RIGHT*3 + UP*1, RIGHT*4 + UP*3, color=GREEN, buff=0)
        vec_sum = Arrow(ORIGIN, RIGHT*4 + UP*3, color=RED, buff=0)
        
        label_a = MathTex(r"\vec{a}", font_size=28, color=BLUE)
        label_a.next_to(vec_a.get_center(), DOWN)
        label_b = MathTex(r"\vec{b}", font_size=28, color=GREEN)
        label_b.next_to(vec_b.get_center(), RIGHT)
        label_sum = MathTex(r"\vec{a} + \vec{b}", font_size=28, color=RED)
        label_sum.next_to(vec_sum.get_center(), LEFT)
        
        self.play(Create(vec_a), Write(label_a))
        self.play(Create(vec_b), Write(label_b))
        self.play(Create(vec_sum), Write(label_sum))
        self.wait(2)
```

## 3.4 3D Solid Volume
```python
from manim import *

class ConeVolume(ThreeDScene):
    '''IB Topic 3: Volume of a Cone'''
    def construct(self):
        self.set_camera_orientation(phi=70*DEGREES, theta=-45*DEGREES)
        
        # Cone
        cone = Cone(base_radius=1.5, height=3, direction=UP, fill_opacity=0.6, color=BLUE)
        
        # Labels
        radius_line = Line(ORIGIN, RIGHT*1.5, color=RED)
        height_line = Line(ORIGIN, UP*3, color=GREEN)
        
        r_label = MathTex("r", font_size=28, color=RED)
        h_label = MathTex("h", font_size=28, color=GREEN)
        
        self.add_fixed_in_frame_mobjects(r_label, h_label)
        r_label.move_to(DOWN*2 + RIGHT*0.5)
        h_label.move_to(LEFT*2 + UP*1.5)
        
        # Formula
        formula = MathTex(r"V = \frac{1}{3}\pi r^2 h", font_size=36)
        self.add_fixed_in_frame_mobjects(formula)
        formula.to_corner(UR)
        
        self.play(Create(cone), run_time=2)
        self.play(Create(radius_line), Create(height_line))
        self.play(Write(formula))
        self.wait(2)
```
