from manim import *
import numpy as np
from app.core.safe_expression import create_safe_lambda


class IntegrationVisualization(Scene):
    def __init__(
        self,
        func_str="x**2",
        x_min=-2,
        x_max=2,
        num_rectangles=10,
        riemann_type="midpoint",  # left, right, midpoint
        show_area_value=True,
        animate_riemann=True,
        show_antiderivative=False,
        **kwargs
    ):
        self.func_str = func_str
        self.x_min = x_min
        self.x_max = x_max
        self.num_rectangles = num_rectangles
        self.riemann_type = riemann_type
        self.show_area_value = show_area_value
        self.animate_riemann = animate_riemann
        self.show_antiderivative = show_antiderivative
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[self.x_min - 1, self.x_max + 1, 0.5],
            y_range=[-1, 10, 1],
            axis_config={"color": BLUE},
            tips=False,
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Create function safely
        func = create_safe_lambda(self.func_str)
        graph = axes.plot(func, color=WHITE, x_range=[self.x_min, self.x_max])
        
        # Function label
        func_label = MathTex(f"f(x) = {self.func_str}", color=WHITE).to_corner(UR)
        
        # Create Riemann rectangles
        dx = (self.x_max - self.x_min) / self.num_rectangles
        rectangles = VGroup()
        
        for i in range(self.num_rectangles):
            x_left = self.x_min + i * dx
            x_right = x_left + dx
            
            if self.riemann_type == "left":
                x_sample = x_left
            elif self.riemann_type == "right":
                x_sample = x_right
            else:  # midpoint
                x_sample = (x_left + x_right) / 2
            
            y_sample = func(x_sample)
            
            rect = Rectangle(
                width=axes.x_length * dx / (axes.x_range[1] - axes.x_range[0]),
                height=axes.y_length * y_sample / (axes.y_range[1] - axes.y_range[0]),
                fill_opacity=0.3,
                fill_color=BLUE,
                stroke_color=BLUE,
            )
            
            # Position rectangle
            rect.move_to(axes.c2p(x_left, 0), DL)
            rect.shift(RIGHT * rect.width / 2)
            rect.shift(UP * rect.height / 2)
            
            rectangles.add(rect)
        
        # Calculate area
        area = sum(
            func(self.x_min + (i + 0.5) * dx) * dx 
            for i in range(self.num_rectangles)
        )
        
        # Area label
        area_label = MathTex(
            f"\\text{{Area}} \\approx {area:.3f}",
            color=YELLOW
        ).next_to(func_label, DOWN)
        
        # Integration label
        int_label = MathTex(
            f"\\int_{{{self.x_min}}}^{{{self.x_max}}} {self.func_str} \\, dx",
            color=GREEN
        ).next_to(area_label, DOWN)
        
        # Animate
        self.play(Create(axes), Write(axes_labels))
        self.play(Create(graph), Write(func_label))
        
        if self.animate_riemann:
            # Animate rectangles one by one
            for rect in rectangles:
                self.play(Create(rect), run_time=0.1)
        else:
            self.play(Create(rectangles))
        
        if self.show_area_value:
            self.play(Write(area_label))
            self.play(Write(int_label))
        
        # Show more rectangles for better approximation
        if self.num_rectangles < 50:
            self.wait(1)
            
            # Create finer rectangles
            fine_rectangles = VGroup()
            fine_dx = (self.x_max - self.x_min) / 50
            
            for i in range(50):
                x_left = self.x_min + i * fine_dx
                x_sample = x_left + fine_dx / 2
                y_sample = func(x_sample)
                
                rect = Rectangle(
                    width=axes.x_length * fine_dx / (axes.x_range[1] - axes.x_range[0]),
                    height=axes.y_length * y_sample / (axes.y_range[1] - axes.y_range[0]),
                    fill_opacity=0.3,
                    fill_color=GREEN,
                    stroke_color=GREEN,
                )
                
                rect.move_to(axes.c2p(x_left, 0), DL)
                rect.shift(RIGHT * rect.width / 2)
                rect.shift(UP * rect.height / 2)
                
                fine_rectangles.add(rect)
            
            # Update area
            fine_area = sum(
                func(self.x_min + (i + 0.5) * fine_dx) * fine_dx 
                for i in range(50)
            )
            
            fine_area_label = MathTex(
                f"\\text{{Area}} \\approx {fine_area:.4f}",
                color=YELLOW
            ).move_to(area_label)
            
            self.play(
                Transform(rectangles, fine_rectangles),
                Transform(area_label, fine_area_label),
                run_time=2
            )
        
        self.wait(2)


class DefiniteIntegralVisualization(Scene):
    def __init__(
        self,
        func_str="x**2",
        x_min=-2,
        x_max=2,
        show_ftc=True,  # Fundamental Theorem of Calculus
        antiderivative_str=None,
        show_signed_area=True,
        **kwargs
    ):
        self.func_str = func_str
        self.x_min = x_min
        self.x_max = x_max
        self.show_ftc = show_ftc
        self.antiderivative_str = antiderivative_str
        self.show_signed_area = show_signed_area
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 8, 1],
            axis_config={"color": BLUE},
        )
        axes_labels = axes.get_axis_labels()
        
        # Create function safely
        func = create_safe_lambda(self.func_str)
        graph = axes.plot(func, color=WHITE)
        
        # Create area under curve
        area = axes.get_area(
            graph,
            x_range=[self.x_min, self.x_max],
            color=BLUE,
            opacity=0.3
        )
        
        # Labels
        func_label = MathTex(f"f(x) = {self.func_str}").to_corner(UR)
        
        # Animate
        self.play(Create(axes), Write(axes_labels))
        self.play(Create(graph), Write(func_label))
        self.play(FadeIn(area))
        
        # Show bounds
        x_min_line = axes.get_vertical_line(
            axes.i2gp(self.x_min, graph), color=YELLOW
        )
        x_max_line = axes.get_vertical_line(
            axes.i2gp(self.x_max, graph), color=YELLOW
        )
        
        self.play(Create(x_min_line), Create(x_max_line))
        
        # Show integral notation
        integral_notation = MathTex(
            f"\\int_{{{self.x_min}}}^{{{self.x_max}}} {self.func_str} \\, dx"
        ).next_to(func_label, DOWN)
        
        self.play(Write(integral_notation))
        
        # Calculate actual integral value if antiderivative is provided
        if self.show_ftc and self.antiderivative_str:
            F = create_safe_lambda(self.antiderivative_str)
            integral_value = F(self.x_max) - F(self.x_min)
            
            ftc_calculation = MathTex(
                f"F(x) = {self.antiderivative_str}",
                f"\\\\",
                f"= F({self.x_max}) - F({self.x_min})",
                f"\\\\",
                f"= {F(self.x_max):.3f} - {F(self.x_min):.3f}",
                f"\\\\",
                f"= {integral_value:.3f}"
            ).scale(0.7).next_to(integral_notation, DOWN)
            
            self.play(Write(ftc_calculation))
        
        # Show signed area if function goes below x-axis
        if self.show_signed_area:
            # Check if function has negative values
            x_vals = np.linspace(self.x_min, self.x_max, 100)
            y_vals = [func(x) for x in x_vals]
            
            if min(y_vals) < 0:
                # Create negative area
                neg_area = axes.get_area(
                    graph,
                    x_range=[self.x_min, self.x_max],
                    color=RED,
                    opacity=0.3,
                    bounded_graph=axes.get_graph(lambda x: 0)
                )
                
                self.play(
                    area.animate.set_fill(GREEN, 0.3),
                    FadeIn(neg_area)
                )
                
                # Label positive and negative areas
                pos_label = Text("Positive", color=GREEN).scale(0.5)
                neg_label = Text("Negative", color=RED).scale(0.5)
                
                self.play(
                    Write(pos_label.next_to(area, UP)),
                    Write(neg_label.next_to(neg_area, DOWN))
                )
        
        self.wait(2)


class IntegrationTechniques(Scene):
    def __init__(
        self,
        technique="substitution",  # substitution, parts, partial_fractions
        func_str="2*x*sqrt(x**2 + 1)",
        u_substitution=None,
        show_steps=True,
        **kwargs
    ):
        self.technique = technique
        self.func_str = func_str
        self.u_substitution = u_substitution
        self.show_steps = show_steps
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Integration by {self.technique.replace('_', ' ').title()}").to_edge(UP)
        self.play(Write(title))
        
        if self.technique == "substitution":
            self._show_substitution()
        elif self.technique == "parts":
            self._show_integration_by_parts()
        elif self.technique == "partial_fractions":
            self._show_partial_fractions()
        
        self.wait(2)
    
    def _show_substitution(self):
        # Original integral
        original = MathTex(
            f"\\int {self.func_str} \\, dx"
        ).shift(UP * 2)
        
        self.play(Write(original))
        
        if self.u_substitution and self.show_steps:
            # Show substitution
            u_sub = MathTex(
                f"\\text{{Let }} u = {self.u_substitution}",
                f"\\\\",
                f"\\text{{Then }} du = \\frac{{d}}{{dx}}({self.u_substitution}) \\, dx"
            ).next_to(original, DOWN)
            
            self.play(Write(u_sub))
            
            # Show transformed integral
            transformed = MathTex(
                "\\int \\text{{[transformed expression]} \\, du"
            ).next_to(u_sub, DOWN)
            
            self.play(Write(transformed))
    
    def _show_integration_by_parts(self):
        # Formula
        formula = MathTex(
            "\\int u \\, dv = uv - \\int v \\, du"
        ).shift(UP * 2)
        
        self.play(Write(formula))
        
        # Example
        example = MathTex(
            f"\\int {self.func_str} \\, dx"
        ).next_to(formula, DOWN)
        
        self.play(Write(example))
    
    def _show_partial_fractions(self):
        # Show decomposition
        decomp = MathTex(
            "\\frac{P(x)}{Q(x)} = \\frac{A}{x-a} + \\frac{B}{x-b} + \\ldots"
        ).shift(UP * 2)
        
        self.play(Write(decomp))