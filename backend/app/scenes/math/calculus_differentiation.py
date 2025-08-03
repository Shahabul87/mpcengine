from manim import *
import numpy as np
from app.core.safe_expression import create_safe_lambda


class DifferentiationVisualization(Scene):
    def __init__(
        self,
        func_str="x**3 - 3*x",
        x_point=1,
        show_tangent=True,
        show_secant_approach=True,
        animate_derivative_graph=True,
        show_derivative_formula=True,
        **kwargs
    ):
        self.func_str = func_str
        self.x_point = x_point
        self.show_tangent = show_tangent
        self.show_secant_approach = show_secant_approach
        self.animate_derivative_graph = animate_derivative_graph
        self.show_derivative_formula = show_derivative_formula
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-5, 5, 1],
            axis_config={"color": BLUE},
        )
        axes_labels = axes.get_axis_labels()
        
        # Create function safely
        func = create_safe_lambda(self.func_str)
        graph = axes.plot(func, color=WHITE)
        
        # Function label
        func_label = MathTex(f"f(x) = {self.func_str}", color=WHITE).to_corner(UL)
        
        # Animate basics
        self.play(Create(axes), Write(axes_labels))
        self.play(Create(graph), Write(func_label))
        
        # Show point
        point = Dot(axes.c2p(self.x_point, func(self.x_point)), color=YELLOW)
        point_label = MathTex(
            f"({self.x_point}, {func(self.x_point):.2f})",
            color=YELLOW
        ).next_to(point, UR, buff=0.1)
        
        self.play(Create(point), Write(point_label))
        
        # Show secant lines approaching tangent
        if self.show_secant_approach:
            h_values = [1, 0.5, 0.1, 0.01]
            secant_lines = []
            
            for h in h_values:
                x1, y1 = self.x_point, func(self.x_point)
                x2, y2 = self.x_point + h, func(self.x_point + h)
                
                # Calculate slope
                slope = (y2 - y1) / h
                
                # Create secant line
                secant = axes.plot(
                    lambda x: slope * (x - x1) + y1,
                    x_range=[x1 - 1, x1 + 1],
                    color=GREEN
                )
                
                # Slope label
                slope_label = MathTex(
                    f"m = \\frac{{\\Delta y}}{{\\Delta x}} = {slope:.3f}",
                    color=GREEN
                ).to_edge(RIGHT)
                
                if h == h_values[0]:
                    self.play(Create(secant), Write(slope_label))
                else:
                    self.play(
                        Transform(secant_lines[-1], secant),
                        Transform(slope_labels[-1], slope_label),
                        run_time=0.5
                    )
                
                secant_lines.append(secant)
                slope_labels = [slope_label] if h == h_values[0] else slope_labels
                
                self.wait(0.5)
        
        # Show tangent line
        if self.show_tangent:
            # Calculate derivative at point
            dx = 0.0001
            derivative = (func(self.x_point + dx) - func(self.x_point - dx)) / (2 * dx)
            
            # Create tangent line
            tangent = axes.plot(
                lambda x: derivative * (x - self.x_point) + func(self.x_point),
                x_range=[self.x_point - 1.5, self.x_point + 1.5],
                color=RED
            )
            
            tangent_label = MathTex(
                f"f'({self.x_point}) = {derivative:.3f}",
                color=RED
            ).next_to(func_label, DOWN)
            
            if self.show_secant_approach:
                self.play(
                    Transform(secant_lines[-1], tangent),
                    run_time=1
                )
            else:
                self.play(Create(tangent))
            
            self.play(Write(tangent_label))
        
        # Show derivative graph
        if self.animate_derivative_graph:
            # Create derivative function
            deriv_func = lambda x: (func(x + dx) - func(x - dx)) / (2 * dx)
            deriv_graph = axes.plot(deriv_func, color=ORANGE)
            
            deriv_label = MathTex("f'(x)", color=ORANGE).next_to(tangent_label, DOWN)
            
            self.play(Create(deriv_graph), Write(deriv_label))
            
            # Show relationship
            moving_point = Dot(color=YELLOW)
            moving_tangent = Line(color=RED)
            
            def update_point(mob, alpha):
                x = -2 + 4 * alpha
                mob.move_to(axes.c2p(x, func(x)))
            
            def update_tangent(mob, alpha):
                x = -2 + 4 * alpha
                slope = deriv_func(x)
                start = axes.c2p(x - 0.5, func(x) - 0.5 * slope)
                end = axes.c2p(x + 0.5, func(x) + 0.5 * slope)
                mob.become(Line(start, end, color=RED))
            
            self.play(
                UpdateFromAlphaFunc(moving_point, update_point),
                UpdateFromAlphaFunc(moving_tangent, update_tangent),
                run_time=3
            )
        
        self.wait(2)


class ChainRuleVisualization(Scene):
    def __init__(
        self,
        outer_func="x**2",
        inner_func="sin(x)",
        x_value=PI/4,
        show_composition=True,
        show_derivative_steps=True,
        **kwargs
    ):
        self.outer_func = outer_func
        self.inner_func = inner_func
        self.x_value = x_value
        self.show_composition = show_composition
        self.show_derivative_steps = show_derivative_steps
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Chain Rule Visualization").to_edge(UP)
        self.play(Write(title))
        
        # Show composition
        if self.show_composition:
            # Composition notation
            comp_notation = MathTex(
                f"f(g(x)) = ({self.inner_func})^2",
                f"\\\\",
                f"\\text{{where }} g(x) = {self.inner_func}",
                f"\\\\",
                f"\\text{{and }} f(u) = {self.outer_func.replace('x', 'u')}"
            ).shift(UP)
            
            self.play(Write(comp_notation))
        
        # Chain rule formula
        chain_rule = MathTex(
            "\\frac{d}{dx}[f(g(x))] = f'(g(x)) \\cdot g'(x)",
            color=YELLOW
        ).shift(DOWN)
        
        self.play(Write(chain_rule))
        
        # Show specific example
        if self.show_derivative_steps:
            # Calculate derivatives
            example = MathTex(
                f"\\frac{{d}}{{dx}}[({self.inner_func})^2]",
                f"= 2({self.inner_func}) \\cdot \\frac{{d}}{{dx}}[{self.inner_func}]",
                f"= 2({self.inner_func}) \\cdot \\cos(x)",
                f"= 2\\sin(x)\\cos(x)",
                f"= \\sin(2x)"
            ).scale(0.8).shift(DOWN * 2)
            
            for i, part in enumerate(example):
                self.play(Write(part), run_time=0.8)
                self.wait(0.5)
        
        self.wait(2)


class ProductRuleVisualization(Scene):
    def __init__(
        self,
        func1="x**2",
        func2="sin(x)",
        x_min=-PI,
        x_max=PI,
        show_area_interpretation=True,
        **kwargs
    ):
        self.func1 = func1
        self.func2 = func2
        self.x_min = x_min
        self.x_max = x_max
        self.show_area_interpretation = show_area_interpretation
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[self.x_min, self.x_max, PI/2],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
        )
        
        # Functions
        f = create_safe_lambda(self.func1)
        g = create_safe_lambda(self.func2)
        product = lambda x: f(x) * g(x)
        
        # Graphs
        graph_f = axes.plot(f, color=RED)
        graph_g = axes.plot(g, color=GREEN)
        graph_product = axes.plot(product, color=PURPLE)
        
        # Labels
        label_f = MathTex(f"f(x) = {self.func1}", color=RED).to_corner(UL)
        label_g = MathTex(f"g(x) = {self.func2}", color=GREEN).next_to(label_f, DOWN)
        label_product = MathTex(
            f"h(x) = f(x)g(x) = ({self.func1})({self.func2})",
            color=PURPLE
        ).next_to(label_g, DOWN)
        
        # Animate
        self.play(Create(axes))
        self.play(Create(graph_f), Write(label_f))
        self.play(Create(graph_g), Write(label_g))
        self.play(Create(graph_product), Write(label_product))
        
        # Product rule formula
        product_rule = MathTex(
            "\\frac{d}{dx}[f(x)g(x)] = f'(x)g(x) + f(x)g'(x)",
            color=YELLOW
        ).to_edge(DOWN)
        
        self.play(Write(product_rule))
        
        # Show geometric interpretation if requested
        if self.show_area_interpretation:
            # Create rectangle representation
            x_val = PI/4
            rect_width = 0.5
            
            # Rectangle for f(x) * g(x)
            rect = Rectangle(
                width=axes.x_length * rect_width / (axes.x_range[1] - axes.x_range[0]),
                height=axes.y_length * abs(f(x_val) * g(x_val)) / (axes.y_range[1] - axes.y_range[0]),
                fill_opacity=0.3,
                fill_color=PURPLE
            )
            
            # Position at x_val
            rect.move_to(axes.c2p(x_val, 0), DOWN)
            
            # Labels for rectangle sides
            f_label = MathTex(f"f({x_val:.2f})", color=RED).scale(0.5)
            g_label = MathTex(f"g({x_val:.2f})", color=GREEN).scale(0.5)
            
            self.play(FadeIn(rect))
            self.play(
                Write(f_label.next_to(rect, LEFT)),
                Write(g_label.next_to(rect, DOWN))
            )
        
        self.wait(2)


class ImplicitDifferentiation(Scene):
    def __init__(
        self,
        equation="x**2 + y**2 = 25",  # Circle
        point=(3, 4),
        show_steps=True,
        show_tangent=True,
        **kwargs
    ):
        self.equation = equation
        self.point = point
        self.show_steps = show_steps
        self.show_tangent = show_tangent
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Implicit Differentiation").to_edge(UP)
        self.play(Write(title))
        
        # Show equation
        eq = MathTex(self.equation).shift(UP * 2)
        self.play(Write(eq))
        
        # Create axes
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[-6, 6, 1],
            axis_config={"color": BLUE},
        )
        
        # For circle example
        if "x**2 + y**2" in self.equation:
            # Extract radius
            radius = np.sqrt(25)  # Hardcoded for example
            circle = Circle(radius=axes.x_length * radius / 12, color=WHITE)
            circle.move_to(axes.c2p(0, 0))
            
            self.play(Create(axes))
            self.play(Create(circle))
            
            # Show point
            point_dot = Dot(axes.c2p(*self.point), color=YELLOW)
            self.play(Create(point_dot))
            
            # Show differentiation steps
            if self.show_steps:
                steps = MathTex(
                    "\\frac{d}{dx}[x^2 + y^2] = \\frac{d}{dx}[25]",
                    "\\\\",
                    "2x + 2y\\frac{dy}{dx} = 0",
                    "\\\\",
                    "\\frac{dy}{dx} = -\\frac{x}{y}",
                    "\\\\",
                    f"\\text{{At }} ({self.point[0]}, {self.point[1]}): \\frac{{dy}}{{dx}} = -\\frac{{{self.point[0]}}}{{{self.point[1]}}} = {-self.point[0]/self.point[1]:.2f}"
                ).scale(0.7).to_edge(RIGHT)
                
                for i in range(0, len(steps), 2):
                    self.play(Write(steps[i:i+2]))
                    self.wait(0.5)
            
            # Show tangent line
            if self.show_tangent:
                slope = -self.point[0] / self.point[1]
                tangent = axes.plot(
                    lambda x: slope * (x - self.point[0]) + self.point[1],
                    x_range=[self.point[0] - 2, self.point[0] + 2],
                    color=RED
                )
                self.play(Create(tangent))
        
        self.wait(2)