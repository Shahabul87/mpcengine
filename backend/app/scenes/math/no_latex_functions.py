from manim import *
import numpy as np
from app.core.safe_expression import create_safe_lambda

class QuadraticFunctionNoLatex(Scene):
    def __init__(self, a=1, b=0, c=0, show_vertex=True, show_roots=True, **kwargs):
        super().__init__(**kwargs)
        self.a = a
        self.b = b
        self.c = c
        self.show_vertex = show_vertex
        self.show_roots = show_roots
        
    def construct(self):
        # Create axes without labels
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-10, 10, 2],
            axis_config={"color": BLUE, "include_numbers": False},
        )
        
        # Define quadratic function
        def quad_func(x):
            return self.a * x**2 + self.b * x + self.c
        
        # Create graph
        graph = axes.plot(quad_func, color=GREEN)
        
        # Add simple text labels (no LaTeX)
        func_text = Text(f"y = {self.a}x² + {self.b}x + {self.c}", font_size=24)
        func_text.to_corner(UR)
        
        # Show animation
        self.play(Create(axes))
        self.play(Create(graph))
        self.play(Write(func_text))
        
        # Show vertex if requested
        if self.show_vertex:
            vertex_x = -self.b / (2 * self.a)
            vertex_y = quad_func(vertex_x)
            vertex_dot = Dot(axes.coords_to_point(vertex_x, vertex_y), color=YELLOW)
            vertex_label = Text(f"Vertex: ({vertex_x:.2f}, {vertex_y:.2f})", font_size=20)
            vertex_label.next_to(vertex_dot, UP)
            self.play(Create(vertex_dot), Write(vertex_label))
        
        # Show roots if requested and they exist
        if self.show_roots:
            discriminant = self.b**2 - 4*self.a*self.c
            if discriminant >= 0:
                root1 = (-self.b + np.sqrt(discriminant)) / (2*self.a)
                root2 = (-self.b - np.sqrt(discriminant)) / (2*self.a)
                
                root1_dot = Dot(axes.coords_to_point(root1, 0), color=RED)
                root2_dot = Dot(axes.coords_to_point(root2, 0), color=RED)
                
                self.play(Create(root1_dot), Create(root2_dot))
                
                if discriminant > 0:
                    roots_label = Text(f"Roots: x = {root1:.2f}, {root2:.2f}", font_size=20)
                else:
                    roots_label = Text(f"Root: x = {root1:.2f}", font_size=20)
                roots_label.to_corner(DL)
                self.play(Write(roots_label))
        
        self.wait(2)


class DerivativeVisualizationNoLatex(Scene):
    def __init__(self, func_str="x**2", x_range=[-3, 3], **kwargs):
        super().__init__(**kwargs)
        self.func_str = func_str
        self.x_range = x_range
        
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[self.x_range[0], self.x_range[1], 1],
            y_range=[-10, 10, 2],
            axis_config={"color": BLUE, "include_numbers": False},
        )
        
        # Define function and derivative safely
        func = create_safe_lambda(self.func_str)
        
        def derivative(x, h=0.001):
            return (func(x + h) - func(x - h)) / (2 * h)
        
        # Plot original function
        graph = axes.plot(func, color=GREEN)
        
        # Plot derivative
        deriv_graph = axes.plot(derivative, color=RED)
        
        # Add labels
        func_label = Text(f"f(x) = {self.func_str}", color=GREEN, font_size=24)
        func_label.to_corner(UR)
        
        deriv_label = Text("f'(x) = derivative", color=RED, font_size=24)
        deriv_label.next_to(func_label, DOWN)
        
        # Animate
        self.play(Create(axes))
        self.play(Create(graph), Write(func_label))
        self.wait(1)
        self.play(Create(deriv_graph), Write(deriv_label))
        
        # Show tangent line at a point
        x_val = 1
        y_val = func(x_val)
        slope = derivative(x_val)
        
        # Create tangent line
        tangent_length = 2
        tangent = Line(
            axes.coords_to_point(x_val - tangent_length/2, y_val - slope*tangent_length/2),
            axes.coords_to_point(x_val + tangent_length/2, y_val + slope*tangent_length/2),
            color=YELLOW
        )
        
        point = Dot(axes.coords_to_point(x_val, y_val), color=YELLOW)
        
        self.play(Create(point), Create(tangent))
        
        # Move the tangent line along the curve
        for x in np.linspace(-2, 2, 20):
            y = func(x)
            slope = derivative(x)
            new_tangent = Line(
                axes.coords_to_point(x - tangent_length/2, y - slope*tangent_length/2),
                axes.coords_to_point(x + tangent_length/2, y + slope*tangent_length/2),
                color=YELLOW
            )
            new_point = Dot(axes.coords_to_point(x, y), color=YELLOW)
            self.play(
                Transform(tangent, new_tangent),
                Transform(point, new_point),
                run_time=0.1
            )
        
        self.wait(2)