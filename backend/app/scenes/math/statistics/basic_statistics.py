from manim import *
import numpy as np
from typing import List, Union


class MeanMedianMode(Scene):
    def __init__(self, data_points=[2, 3, 3, 4, 5, 5, 5, 6, 7, 8], 
                 highlight_color="#FF6B6B", bar_color="#4ECDC4", **kwargs):
        self.data_points = data_points
        self.highlight_color = highlight_color
        self.bar_color = bar_color
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Mean, Median, and Mode", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create bar chart
        data = np.array(self.data_points)
        unique, counts = np.unique(data, return_counts=True)
        
        chart = BarChart(
            values=counts.tolist(),
            bar_names=[str(int(x)) for x in unique],
            y_range=[0, max(counts) + 1, 1],
            x_length=10,
            y_length=4,
            bar_colors=[self.bar_color]
        )
        chart.shift(UP * 0.5)
        
        self.play(Create(chart))
        self.wait()
        
        # Calculate statistics
        mean_val = np.mean(data)
        median_val = np.median(data)
        mode_val = unique[np.argmax(counts)]
        
        # Display statistics
        stats_group = VGroup()
        
        mean_text = Text(f"Mean: {mean_val:.2f}", font_size=24, color=YELLOW)
        median_text = Text(f"Median: {median_val:.1f}", font_size=24, color=GREEN)
        mode_text = Text(f"Mode: {int(mode_val)}", font_size=24, color=RED)
        
        stats_group.add(mean_text, median_text, mode_text)
        stats_group.arrange(DOWN, buff=0.3)
        stats_group.to_edge(DOWN, buff=1)
        
        # Animate statistics
        self.play(Write(mean_text))
        self.wait(0.5)
        
        # Highlight mean on chart
        mean_line = DashedLine(
            chart.coords_to_point(mean_val - min(unique), 0),
            chart.coords_to_point(mean_val - min(unique), max(counts)),
            color=YELLOW,
            stroke_width=3
        )
        self.play(Create(mean_line))
        
        self.play(Write(median_text))
        self.wait(0.5)
        
        # Highlight median
        median_line = DashedLine(
            chart.coords_to_point(median_val - min(unique), 0),
            chart.coords_to_point(median_val - min(unique), max(counts)),
            color=GREEN,
            stroke_width=3
        )
        self.play(Create(median_line))
        
        self.play(Write(mode_text))
        self.wait(0.5)
        
        # Highlight mode bar
        mode_idx = list(unique).index(mode_val)
        self.play(chart.bars[mode_idx].animate.set_color(RED))
        
        self.wait(2)


class VarianceAndStandardDeviation(Scene):
    def __init__(self, sample_size=20, distribution_type="normal", 
                 show_calculation=True, **kwargs):
        self.sample_size = sample_size
        self.distribution_type = distribution_type
        self.show_calculation = show_calculation
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Variance and Standard Deviation", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate data based on distribution type
        if self.distribution_type == "normal":
            data = np.random.normal(10, 2, self.sample_size)
        elif self.distribution_type == "uniform":
            data = np.random.uniform(5, 15, self.sample_size)
        else:
            data = np.random.exponential(10, self.sample_size)
        
        # Create scatter plot
        dots = VGroup()
        mean_val = np.mean(data)
        
        axes = Axes(
            x_range=[0, self.sample_size + 1, 5],
            y_range=[min(data) - 2, max(data) + 2, 2],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": True}
        )
        axes.shift(UP * 0.5)
        
        self.play(Create(axes))
        
        for i, value in enumerate(data):
            dot = Dot(axes.coords_to_point(i + 1, value), color=BLUE)
            dots.add(dot)
        
        self.play(Create(dots))
        
        # Draw mean line
        mean_line = DashedLine(
            axes.coords_to_point(0, mean_val),
            axes.coords_to_point(self.sample_size + 1, mean_val),
            color=YELLOW,
            stroke_width=3
        )
        mean_label = Text(f"Mean: {mean_val:.2f}", font_size=20, color=YELLOW)
        mean_label.next_to(mean_line, RIGHT)
        
        self.play(Create(mean_line), Write(mean_label))
        
        if self.show_calculation:
            # Show variance calculation
            variance = np.var(data)
            std_dev = np.std(data)
            
            formula_group = VGroup()
            
            var_formula = MathTex(
                r"\sigma^2 = \frac{1}{n}\sum_{i=1}^{n}(x_i - \mu)^2",
                font_size=30
            )
            var_result = Text(f"Variance: {variance:.2f}", font_size=24)
            
            std_formula = MathTex(
                r"\sigma = \sqrt{\sigma^2}",
                font_size=30
            )
            std_result = Text(f"Std Dev: {std_dev:.2f}", font_size=24)
            
            formula_group.add(var_formula, var_result, std_formula, std_result)
            formula_group.arrange(DOWN, buff=0.3)
            formula_group.to_edge(DOWN, buff=0.5)
            
            self.play(Write(var_formula))
            self.wait()
            self.play(Write(var_result))
            self.wait()
            self.play(Write(std_formula))
            self.wait()
            self.play(Write(std_result))
            
            # Show standard deviation bands
            upper_band = DashedLine(
                axes.coords_to_point(0, mean_val + std_dev),
                axes.coords_to_point(self.sample_size + 1, mean_val + std_dev),
                color=GREEN,
                stroke_width=2
            )
            lower_band = DashedLine(
                axes.coords_to_point(0, mean_val - std_dev),
                axes.coords_to_point(self.sample_size + 1, mean_val - std_dev),
                color=GREEN,
                stroke_width=2
            )
            
            self.play(Create(upper_band), Create(lower_band))
            
            # Highlight points within 1 std dev
            for i, (dot, value) in enumerate(zip(dots, data)):
                if mean_val - std_dev <= value <= mean_val + std_dev:
                    self.play(dot.animate.set_color(GREEN), run_time=0.1)
        
        self.wait(2)


class BoxPlot(Scene):
    def __init__(self, datasets=[[1, 2, 3, 4, 5, 6, 7, 8, 9], 
                                [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]], 
                 labels=["Dataset 1", "Dataset 2"], 
                 show_outliers=True, **kwargs):
        self.datasets = datasets
        self.labels = labels
        self.show_outliers = show_outliers
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Box Plot Visualization", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create axes
        max_val = max(max(dataset) for dataset in self.datasets)
        min_val = min(min(dataset) for dataset in self.datasets)
        
        axes = Axes(
            x_range=[0, len(self.datasets) + 1, 1],
            y_range=[min_val - 2, max_val + 2, 2],
            x_length=8,
            y_length=6,
            axis_config={"include_numbers": True}
        )
        
        self.play(Create(axes))
        
        # Create box plots
        for i, (data, label) in enumerate(zip(self.datasets, self.labels)):
            data = np.array(data)
            
            # Calculate quartiles
            q1 = np.percentile(data, 25)
            q2 = np.percentile(data, 50)  # median
            q3 = np.percentile(data, 75)
            iqr = q3 - q1
            
            # Calculate whisker positions
            lower_whisker = max(min(data), q1 - 1.5 * iqr)
            upper_whisker = min(max(data), q3 + 1.5 * iqr)
            
            # Find outliers
            outliers = data[(data < lower_whisker) | (data > upper_whisker)]
            
            x_pos = i + 1
            box_width = 0.4
            
            # Create box
            box = Rectangle(
                width=box_width,
                height=axes.y_length * (q3 - q1) / (axes.y_range[1] - axes.y_range[0]),
                stroke_color=WHITE,
                fill_color=BLUE,
                fill_opacity=0.5
            )
            box.move_to(axes.coords_to_point(x_pos, (q1 + q3) / 2))
            
            # Median line
            median_line = Line(
                axes.coords_to_point(x_pos - box_width/2, q2),
                axes.coords_to_point(x_pos + box_width/2, q2),
                color=RED,
                stroke_width=3
            )
            
            # Whiskers
            lower_whisker_line = Line(
                axes.coords_to_point(x_pos, q1),
                axes.coords_to_point(x_pos, lower_whisker),
                color=WHITE
            )
            upper_whisker_line = Line(
                axes.coords_to_point(x_pos, q3),
                axes.coords_to_point(x_pos, upper_whisker),
                color=WHITE
            )
            
            # Whisker caps
            lower_cap = Line(
                axes.coords_to_point(x_pos - box_width/4, lower_whisker),
                axes.coords_to_point(x_pos + box_width/4, lower_whisker),
                color=WHITE
            )
            upper_cap = Line(
                axes.coords_to_point(x_pos - box_width/4, upper_whisker),
                axes.coords_to_point(x_pos + box_width/4, upper_whisker),
                color=WHITE
            )
            
            # Label
            label_text = Text(label, font_size=20)
            label_text.next_to(axes.coords_to_point(x_pos, min_val - 1), DOWN)
            
            # Animate creation
            self.play(
                Create(box),
                Create(median_line),
                Create(lower_whisker_line),
                Create(upper_whisker_line),
                Create(lower_cap),
                Create(upper_cap),
                Write(label_text)
            )
            
            # Show outliers if enabled
            if self.show_outliers and len(outliers) > 0:
                for outlier in outliers:
                    dot = Dot(
                        axes.coords_to_point(x_pos, outlier),
                        color=RED,
                        radius=0.08
                    )
                    self.play(Create(dot), run_time=0.2)
        
        # Add legend
        legend = VGroup()
        legend_items = [
            ("Q1 (25%)", BLUE),
            ("Median", RED),
            ("Q3 (75%)", BLUE),
            ("Outliers", RED)
        ]
        
        for i, (text, color) in enumerate(legend_items):
            item = VGroup()
            if text == "Outliers":
                symbol = Dot(color=color, radius=0.08)
            else:
                symbol = Square(side_length=0.2, color=color, fill_opacity=0.5)
            label = Text(text, font_size=16)
            label.next_to(symbol, RIGHT, buff=0.2)
            item.add(symbol, label)
            legend.add(item)
        
        legend.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        legend.to_edge(RIGHT)
        
        self.play(Create(legend))
        self.wait(2)