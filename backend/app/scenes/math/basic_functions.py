from manim import *
import numpy as np
from app.core.safe_expression import create_safe_lambda


class SineWaveAnimation(Scene):
    def __init__(self, amplitude=1, frequency=1, phase=0, duration=5, **kwargs):
        self.amplitude = amplitude
        self.frequency = frequency
        self.phase = phase
        self.duration = duration
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": np.arange(-4, 4.1, 2)},
            y_axis_config={"numbers_to_include": np.arange(-2, 2.1, 1)},
        )
        
        # Create sine function
        sine_func = lambda x: self.amplitude * np.sin(self.frequency * x + self.phase)
        
        # Create graph
        graph = axes.plot(sine_func, color=YELLOW)
        
        # Add labels
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Add function label
        func_label = MathTex(
            f"y = {self.amplitude} \\sin({self.frequency}x + {self.phase})"
        ).to_corner(UR)
        
        # Animate
        self.play(Create(axes), Create(labels))
        self.play(Create(graph))
        self.play(Write(func_label))
        
        # Animate the wave
        if self.duration > 3:
            self.play(
                graph.animate.become(
                    axes.plot(
                        lambda x: self.amplitude * np.sin(self.frequency * x + self.phase + PI),
                        color=YELLOW
                    )
                ),
                run_time=2
            )
        
        self.wait(1)


class QuadraticFunction(Scene):
    def __init__(self, a=1, b=0, c=0, show_vertex=True, show_roots=True, **kwargs):
        self.a = a
        self.b = b
        self.c = c
        self.show_vertex = show_vertex
        self.show_roots = show_roots
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-5, 10, 1],
            axis_config={"color": BLUE},
        )
        
        # Create quadratic function
        quad_func = lambda x: self.a * x**2 + self.b * x + self.c
        
        # Create graph
        graph = axes.plot(quad_func, color=GREEN)
        
        # Add labels
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Add function label
        func_label = MathTex(
            f"y = {self.a}x^2 + {self.b}x + {self.c}"
        ).to_corner(UR)
        
        # Animate
        self.play(Create(axes), Create(labels))
        self.play(Create(graph))
        self.play(Write(func_label))
        
        # Show vertex if requested
        if self.show_vertex:
            vertex_x = -self.b / (2 * self.a)
            vertex_y = quad_func(vertex_x)
            vertex_dot = Dot(axes.c2p(vertex_x, vertex_y), color=RED)
            vertex_label = MathTex(f"V({vertex_x:.2f}, {vertex_y:.2f})").next_to(vertex_dot, UP)
            self.play(Create(vertex_dot), Write(vertex_label))
        
        # Show roots if requested and they exist
        if self.show_roots:
            discriminant = self.b**2 - 4*self.a*self.c
            if discriminant >= 0:
                root1 = (-self.b + np.sqrt(discriminant)) / (2*self.a)
                root2 = (-self.b - np.sqrt(discriminant)) / (2*self.a)
                
                root1_dot = Dot(axes.c2p(root1, 0), color=YELLOW)
                root2_dot = Dot(axes.c2p(root2, 0), color=YELLOW)
                
                self.play(Create(root1_dot), Create(root2_dot))
        
        self.wait(2)


class DerivativeVisualization(Scene):
    def __init__(self, func_str="x**2", x_range=[-3, 3], **kwargs):
        self.func_str = func_str
        self.x_range = x_range
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[self.x_range[0], self.x_range[1], 1],
            y_range=[-5, 10, 1],
            axis_config={"color": BLUE},
        )
        
        # Create function safely
        func = create_safe_lambda(self.func_str)
        graph = axes.plot(func, color=WHITE)
        
        # Create derivative (numerical)
        dx = 0.01
        deriv_func = lambda x: (func(x + dx) - func(x - dx)) / (2 * dx)
        deriv_graph = axes.plot(deriv_func, color=YELLOW)
        
        # Labels
        labels = axes.get_axis_labels()
        func_label = MathTex(f"f(x) = {self.func_str}", color=WHITE).to_corner(UR)
        deriv_label = MathTex("f'(x)", color=YELLOW).next_to(func_label, DOWN)
        
        # Animate
        self.play(Create(axes), Create(labels))
        self.play(Create(graph), Write(func_label))
        self.wait(1)
        self.play(Create(deriv_graph), Write(deriv_label))
        
        # Show tangent line at a point
        x_val = 1
        tangent = self.get_tangent_line(axes, func, deriv_func, x_val)
        self.play(Create(tangent))
        
        self.wait(2)
    
    def get_tangent_line(self, axes, func, deriv_func, x_val):
        y_val = func(x_val)
        slope = deriv_func(x_val)
        
        # Create tangent line
        x_range = [-1, 1]
        tangent_func = lambda x: slope * (x - x_val) + y_val
        
        return axes.plot(
            tangent_func,
            x_range=[x_val + x_range[0], x_val + x_range[1]],
            color=RED
        )