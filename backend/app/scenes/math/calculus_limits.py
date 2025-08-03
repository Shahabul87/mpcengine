from manim import *
import numpy as np
from app.core.safe_expression import create_safe_lambda, eval_replacer


class LimitVisualization(Scene):
    def __init__(
        self,
        func_str="(x**2 - 1)/(x - 1)",
        limit_point=1,
        approach_from="both",  # left, right, both
        show_table=True,
        show_epsilon_delta=False,
        epsilon=0.5,
        **kwargs
    ):
        self.func_str = func_str
        self.limit_point = limit_point
        self.approach_from = approach_from
        self.show_table = show_table
        self.show_epsilon_delta = show_epsilon_delta
        self.epsilon = epsilon
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-1, 3, 0.5],
            y_range=[-1, 5, 1],
            axis_config={"color": BLUE},
        )
        axes_labels = axes.get_axis_labels()
        
        # Create function safely (handle discontinuity)
        safe_func = create_safe_lambda(self.func_str)
        def func(x):
            try:
                if abs(x - self.limit_point) < 0.0001:
                    # For removable discontinuity, calculate limit
                    h = 0.0001
                    return safe_func(self.limit_point + h)
                return safe_func(x)
            except:
                return None
        
        # Plot function with gap at discontinuity
        left_graph = axes.plot(
            func,
            x_range=[-1, self.limit_point - 0.01],
            color=WHITE
        )
        right_graph = axes.plot(
            func,
            x_range=[self.limit_point + 0.01, 3],
            color=WHITE
        )
        
        # Function label
        func_label = MathTex(f"f(x) = {self.func_str}").to_corner(UL)
        
        # Animate
        self.play(Create(axes), Write(axes_labels))
        self.play(Create(left_graph), Create(right_graph), Write(func_label))
        
        # Show the discontinuity point
        discontinuity = Dot(
            axes.c2p(self.limit_point, 2),  # y=2 for (x²-1)/(x-1) at x=1
            color=RED,
            fill_opacity=0
        ).scale(1.5)
        self.play(Create(discontinuity))
        
        # Show limit notation
        limit_notation = MathTex(
            f"\\lim_{{x \\to {self.limit_point}}} {self.func_str} = ?",
            color=YELLOW
        ).next_to(func_label, DOWN)
        self.play(Write(limit_notation))
        
        # Show approaching values
        if self.approach_from in ["left", "both"]:
            self._show_approach_from_left(axes, func)
        
        if self.approach_from in ["right", "both"]:
            self._show_approach_from_right(axes, func)
        
        # Show value table
        if self.show_table:
            self._show_value_table(func)
        
        # Show epsilon-delta definition
        if self.show_epsilon_delta:
            self._show_epsilon_delta(axes, func)
        
        # Show the limit value
        limit_value = MathTex(
            f"\\lim_{{x \\to {self.limit_point}}} {self.func_str} = 2",
            color=GREEN
        ).move_to(limit_notation)
        self.play(Transform(limit_notation, limit_value))
        
        self.wait(2)
    
    def _show_approach_from_left(self, axes, func):
        x_values = [0.5, 0.7, 0.9, 0.95, 0.99]
        dots = VGroup()
        
        for x in x_values:
            y = func(x)
            if y is not None:
                dot = Dot(axes.c2p(x, y), color=GREEN)
                dots.add(dot)
                self.play(Create(dot), run_time=0.3)
        
        # Arrow showing approach
        arrow = Arrow(
            axes.c2p(0.5, func(0.5)),
            axes.c2p(0.99, func(0.99)),
            color=GREEN
        )
        self.play(Create(arrow))
        self.play(FadeOut(arrow), FadeOut(dots))
    
    def _show_approach_from_right(self, axes, func):
        x_values = [1.5, 1.3, 1.1, 1.05, 1.01]
        dots = VGroup()
        
        for x in x_values:
            y = func(x)
            if y is not None:
                dot = Dot(axes.c2p(x, y), color=BLUE)
                dots.add(dot)
                self.play(Create(dot), run_time=0.3)
        
        # Arrow showing approach
        arrow = Arrow(
            axes.c2p(1.5, func(1.5)),
            axes.c2p(1.01, func(1.01)),
            color=BLUE
        )
        self.play(Create(arrow))
        self.play(FadeOut(arrow), FadeOut(dots))
    
    def _show_value_table(self, func):
        # Create table
        table_data = []
        x_vals = [0.9, 0.99, 0.999, 1.001, 1.01, 1.1]
        
        for x in x_vals:
            y = func(x)
            if y is not None:
                table_data.append([f"{x:.3f}", f"{y:.4f}"])
        
        table = Table(
            table_data,
            col_labels=[MathTex("x"), MathTex("f(x)")],
            include_outer_lines=True
        ).scale(0.5).to_edge(RIGHT)
        
        self.play(Create(table))
        
        # Highlight convergence
        self.play(
            table.get_entries((2, 2)).animate.set_color(YELLOW),
            table.get_entries((5, 2)).animate.set_color(YELLOW),
        )
    
    def _show_epsilon_delta(self, axes, func):
        # Epsilon-delta visualization
        limit_val = 2  # For our example
        
        # Epsilon band
        epsilon_upper = axes.plot(
            lambda x: limit_val + self.epsilon,
            x_range=[-1, 3],
            color=YELLOW,
            stroke_width=2
        )
        epsilon_lower = axes.plot(
            lambda x: limit_val - self.epsilon,
            x_range=[-1, 3],
            color=YELLOW,
            stroke_width=2
        )
        
        epsilon_band = VGroup(epsilon_upper, epsilon_lower)
        epsilon_label = MathTex("\\epsilon", color=YELLOW).next_to(epsilon_upper, RIGHT)
        
        self.play(Create(epsilon_band), Write(epsilon_label))
        
        # Find delta
        delta = 0.25  # Simplified for visualization
        
        # Delta interval
        delta_left = axes.get_vertical_line(
            axes.c2p(self.limit_point - delta, 0),
            color=ORANGE
        )
        delta_right = axes.get_vertical_line(
            axes.c2p(self.limit_point + delta, 0),
            color=ORANGE
        )
        
        delta_interval = VGroup(delta_left, delta_right)
        delta_label = MathTex("\\delta", color=ORANGE).next_to(delta_right, DOWN)
        
        self.play(Create(delta_interval), Write(delta_label))
        
        # Show that f(x) stays within epsilon when x is within delta
        self.wait(1)
        self.play(
            FadeOut(epsilon_band),
            FadeOut(epsilon_label),
            FadeOut(delta_interval),
            FadeOut(delta_label)
        )


class ContinuityVisualization(Scene):
    def __init__(
        self,
        func_type="removable",  # removable, jump, infinite, oscillating
        show_definition=True,
        **kwargs
    ):
        self.func_type = func_type
        self.show_definition = show_definition
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"{self.func_type.title()} Discontinuity").to_edge(UP)
        self.play(Write(title))
        
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
        )
        self.play(Create(axes))
        
        if self.func_type == "removable":
            self._show_removable_discontinuity(axes)
        elif self.func_type == "jump":
            self._show_jump_discontinuity(axes)
        elif self.func_type == "infinite":
            self._show_infinite_discontinuity(axes)
        elif self.func_type == "oscillating":
            self._show_oscillating_discontinuity(axes)
        
        # Show continuity definition
        if self.show_definition:
            definition = MathTex(
                "\\text{Continuous at } x = a \\text{ if:}",
                "\\\\",
                "1. \\, f(a) \\text{ exists}",
                "\\\\",
                "2. \\, \\lim_{x \\to a} f(x) \\text{ exists}",
                "\\\\",
                "3. \\, \\lim_{x \\to a} f(x) = f(a)"
            ).scale(0.7).to_edge(RIGHT)
            
            self.play(Write(definition))
        
        self.wait(2)
    
    def _show_removable_discontinuity(self, axes):
        # f(x) = (x² - 1)/(x - 1) with hole at x = 1
        func = lambda x: (x**2 - 1)/(x - 1) if abs(x - 1) > 0.01 else None
        
        # Plot with gap
        left_graph = axes.plot(
            lambda x: x + 1,
            x_range=[-3, 0.99],
            color=WHITE
        )
        right_graph = axes.plot(
            lambda x: x + 1,
            x_range=[1.01, 3],
            color=WHITE
        )
        
        # Hole
        hole = Dot(axes.c2p(1, 2), color=RED, fill_opacity=0).scale(1.5)
        
        self.play(Create(left_graph), Create(right_graph))
        self.play(Create(hole))
        
        # Show that limit exists
        limit_point = Dot(axes.c2p(1, 2), color=GREEN)
        self.play(Create(limit_point))
        
        label = MathTex("\\lim_{x \\to 1} f(x) = 2", color=GREEN).next_to(hole, UR)
        self.play(Write(label))
    
    def _show_jump_discontinuity(self, axes):
        # Step function
        left_graph = axes.plot(
            lambda x: 1,
            x_range=[-3, 0],
            color=WHITE
        )
        right_graph = axes.plot(
            lambda x: -1,
            x_range=[0, 3],
            color=WHITE
        )
        
        # Points at discontinuity
        left_point = Dot(axes.c2p(0, 1), color=WHITE)
        right_point = Dot(axes.c2p(0, -1), color=WHITE, fill_opacity=0)
        
        self.play(Create(left_graph), Create(right_graph))
        self.play(Create(left_point), Create(right_point))
        
        # Show jump
        jump_arrow = DoubleArrow(
            axes.c2p(0, -1),
            axes.c2p(0, 1),
            color=RED
        )
        jump_label = Text("Jump", color=RED).scale(0.5).next_to(jump_arrow, RIGHT)
        
        self.play(Create(jump_arrow), Write(jump_label))
    
    def _show_infinite_discontinuity(self, axes):
        # f(x) = 1/x
        left_graph = axes.plot(
            lambda x: 1/x,
            x_range=[-3, -0.1],
            color=WHITE
        )
        right_graph = axes.plot(
            lambda x: 1/x,
            x_range=[0.1, 3],
            color=WHITE
        )
        
        # Asymptote
        asymptote = DashedLine(
            axes.c2p(0, -3),
            axes.c2p(0, 3),
            color=RED
        )
        
        self.play(Create(left_graph), Create(right_graph))
        self.play(Create(asymptote))
        
        label = MathTex("x = 0", color=RED).next_to(asymptote, UP)
        self.play(Write(label))
    
    def _show_oscillating_discontinuity(self, axes):
        # sin(1/x) near x = 0
        # Plot away from zero
        graph = axes.plot(
            lambda x: np.sin(1/x),
            x_range=[0.1, 3],
            color=WHITE
        )
        
        self.play(Create(graph))
        
        # Show oscillation near zero
        oscillation_region = Rectangle(
            width=0.2,
            height=4,
            color=YELLOW,
            fill_opacity=0.2
        ).move_to(axes.c2p(0, 0))
        
        self.play(Create(oscillation_region))
        
        label = Text("Rapid oscillation", color=YELLOW).scale(0.5).next_to(oscillation_region, UP)
        self.play(Write(label))