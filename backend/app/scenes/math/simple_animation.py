from manim import *

class SimpleCircleAnimation(Scene):
    def __init__(self, radius=1, color="#FF0000", **kwargs):
        super().__init__(**kwargs)
        self.radius = radius
        self.color = color
        
    def construct(self):
        # Create a simple circle without any text/latex
        circle = Circle(radius=self.radius, color=self.color)
        
        # Simple animations
        self.play(Create(circle))
        self.play(circle.animate.scale(2))
        self.play(circle.animate.scale(0.5))
        self.play(Rotate(circle, angle=2*PI))
        self.play(FadeOut(circle))

class SimpleSquareAnimation(Scene):
    def __init__(self, side_length=1, color="#0000FF", **kwargs):
        super().__init__(**kwargs)
        self.side_length = side_length
        self.color = color
        
    def construct(self):
        # Create a simple square
        square = Square(side_length=self.side_length, color=self.color)
        
        # Animations
        self.play(Create(square))
        self.play(square.animate.shift(UP * 2))
        self.play(square.animate.shift(DOWN * 2))
        self.play(square.animate.rotate(PI/2))
        self.play(FadeOut(square))