from manim import *
import numpy as np
from scipy import stats


class HypothesisTestingConcept(Scene):
    def __init__(self, alpha=0.05, test_type="two-tailed", 
                 show_power=True, show_errors=True, **kwargs):
        self.alpha = alpha
        self.test_type = test_type
        self.show_power = show_power
        self.show_errors = show_errors
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Hypothesis Testing Framework", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Null and alternative hypotheses
        hypotheses = VGroup(
            MathTex(r"H_0: \mu = \mu_0", font_size=36, color=BLUE),
            MathTex(r"H_1: \mu \neq \mu_0", font_size=36, color=RED)
        )
        hypotheses.arrange(DOWN, buff=0.5)
        hypotheses.shift(UP * 2)
        
        self.play(Write(hypotheses[0]))
        self.wait(0.5)
        self.play(Write(hypotheses[1]))
        
        # Create null distribution
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.5, 0.1],
            x_length=10,
            y_length=4,
            axis_config={"include_numbers": True}
        )
        axes.shift(DOWN * 1)
        
        self.play(Create(axes))
        
        # Normal distribution under null hypothesis
        x_vals = np.linspace(-4, 4, 200)
        y_vals = stats.norm.pdf(x_vals, 0, 1)
        
        null_curve = axes.plot_line_graph(
            x_values=x_vals,
            y_values=y_vals,
            line_color=BLUE,
            stroke_width=3
        )
        
        null_label = Text("Distribution under H₀", font_size=20, color=BLUE)
        null_label.next_to(null_curve, UP)
        
        self.play(Create(null_curve), Write(null_label))
        
        # Show rejection regions
        if self.test_type == "two-tailed":
            z_critical = stats.norm.ppf(1 - self.alpha/2)
            
            # Left rejection region
            left_x = np.linspace(-4, -z_critical, 50)
            left_y = stats.norm.pdf(left_x, 0, 1)
            left_area = axes.plot_line_graph(
                x_values=left_x,
                y_values=left_y,
                line_color=RED,
                fill_color=RED,
                fill_opacity=0.3,
                stroke_width=0
            )
            
            # Right rejection region
            right_x = np.linspace(z_critical, 4, 50)
            right_y = stats.norm.pdf(right_x, 0, 1)
            right_area = axes.plot_line_graph(
                x_values=right_x,
                y_values=right_y,
                line_color=RED,
                fill_color=RED,
                fill_opacity=0.3,
                stroke_width=0
            )
            
            # Critical values
            left_line = DashedLine(
                axes.coords_to_point(-z_critical, 0),
                axes.coords_to_point(-z_critical, 0.4),
                color=RED
            )
            right_line = DashedLine(
                axes.coords_to_point(z_critical, 0),
                axes.coords_to_point(z_critical, 0.4),
                color=RED
            )
            
            critical_labels = VGroup(
                MathTex(f"-{z_critical:.2f}", font_size=20, color=RED),
                MathTex(f"{z_critical:.2f}", font_size=20, color=RED)
            )
            critical_labels[0].next_to(left_line, DOWN)
            critical_labels[1].next_to(right_line, DOWN)
            
            self.play(
                Create(left_area), Create(right_area),
                Create(left_line), Create(right_line),
                Write(critical_labels)
            )
            
            # Alpha labels
            alpha_labels = VGroup(
                MathTex(r"\frac{\alpha}{2}", font_size=20, color=RED),
                MathTex(r"\frac{\alpha}{2}", font_size=20, color=RED)
            )
            alpha_labels[0].move_to(axes.coords_to_point(-3, 0.05))
            alpha_labels[1].move_to(axes.coords_to_point(3, 0.05))
            
            self.play(Write(alpha_labels))
        
        # Show Type I and Type II errors
        if self.show_errors:
            error_table = Table(
                [["", "H₀ True", "H₀ False"],
                 ["Reject H₀", "Type I Error (α)", "Correct (Power)"],
                 ["Fail to Reject H₀", "Correct (1-α)", "Type II Error (β)"]],
                include_outer_lines=True
            )
            error_table.scale(0.5)
            error_table.to_edge(DOWN)
            
            self.play(Create(error_table))
            
            # Highlight Type I error
            self.play(error_table.get_cell((2, 2)).animate.set_color(RED))
            self.wait()
            
            # Highlight Type II error
            self.play(error_table.get_cell((3, 3)).animate.set_color(ORANGE))
        
        # Show power curve
        if self.show_power:
            self.wait()
            self.play(FadeOut(error_table))
            
            # Alternative distribution
            alt_mean = 2
            alt_curve = axes.plot_line_graph(
                x_values=x_vals,
                y_values=stats.norm.pdf(x_vals, alt_mean, 1),
                line_color=GREEN,
                stroke_width=3
            )
            
            alt_label = Text("Distribution under H₁", font_size=20, color=GREEN)
            alt_label.next_to(alt_curve, UP, buff=0.1)
            
            self.play(Create(alt_curve), Write(alt_label))
            
            # Power region
            if self.test_type == "two-tailed":
                power_x = np.linspace(z_critical, 4, 50)
                power_y = stats.norm.pdf(power_x, alt_mean, 1)
                power_area = axes.plot_line_graph(
                    x_values=power_x,
                    y_values=power_y,
                    line_color=GREEN,
                    fill_color=GREEN,
                    fill_opacity=0.3,
                    stroke_width=0
                )
                
                power_label = Text("Power = 1 - β", font_size=20, color=GREEN)
                power_label.move_to(axes.coords_to_point(3, 0.15))
                
                self.play(Create(power_area), Write(power_label))
                
                # Beta region
                beta_x = np.linspace(-z_critical, z_critical, 50)
                beta_y = stats.norm.pdf(beta_x, alt_mean, 1)
                beta_area = axes.plot_line_graph(
                    x_values=beta_x,
                    y_values=beta_y,
                    line_color=ORANGE,
                    fill_color=ORANGE,
                    fill_opacity=0.3,
                    stroke_width=0
                )
                
                beta_label = MathTex(r"\beta", font_size=20, color=ORANGE)
                beta_label.move_to(axes.coords_to_point(1, 0.05))
                
                self.play(Create(beta_area), Write(beta_label))
        
        self.wait(2)


class TTest(Scene):
    def __init__(self, sample_size=30, effect_size=0.5, 
                 test_type="independent", show_calculation=True, **kwargs):
        self.sample_size = sample_size
        self.effect_size = effect_size
        self.test_type = test_type
        self.show_calculation = show_calculation
        super().__init__(**kwargs)
    
    def construct(self):
        if self.test_type == "independent":
            title = Text("Independent Samples t-Test", font_size=40)
        elif self.test_type == "paired":
            title = Text("Paired Samples t-Test", font_size=40)
        else:
            title = Text("One-Sample t-Test", font_size=40)
        
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate sample data
        np.random.seed(42)
        if self.test_type == "independent":
            group1 = np.random.normal(0, 1, self.sample_size)
            group2 = np.random.normal(self.effect_size, 1, self.sample_size)
            
            # Display samples
            sample_text = VGroup(
                Text(f"Group 1: n = {self.sample_size}", font_size=20, color=BLUE),
                Text(f"Group 2: n = {self.sample_size}", font_size=20, color=RED)
            )
            sample_text.arrange(DOWN, buff=0.2)
            sample_text.to_edge(LEFT).shift(UP)
            
            self.play(Write(sample_text))
            
            # Create box plots
            axes = Axes(
                x_range=[0, 3, 1],
                y_range=[-3, 4, 1],
                x_length=6,
                y_length=5,
                axis_config={"include_numbers": True}
            )
            axes.shift(RIGHT * 2)
            
            self.play(Create(axes))
            
            # Draw distributions
            for i, (data, color, x_pos) in enumerate([(group1, BLUE, 1), (group2, RED, 2)]):
                # Box plot components
                q1, median, q3 = np.percentile(data, [25, 50, 75])
                mean = np.mean(data)
                
                box = Rectangle(
                    width=0.4,
                    height=axes.y_length * (q3 - q1) / 7,
                    stroke_color=color,
                    fill_color=color,
                    fill_opacity=0.3
                )
                box.move_to(axes.coords_to_point(x_pos, (q1 + q3) / 2))
                
                median_line = Line(
                    axes.coords_to_point(x_pos - 0.2, median),
                    axes.coords_to_point(x_pos + 0.2, median),
                    color=color,
                    stroke_width=3
                )
                
                mean_dot = Dot(
                    axes.coords_to_point(x_pos, mean),
                    color=YELLOW,
                    radius=0.08
                )
                
                self.play(Create(box), Create(median_line), Create(mean_dot))
            
            if self.show_calculation:
                # t-test calculation
                t_stat, p_value = stats.ttest_ind(group1, group2)
                df = 2 * self.sample_size - 2
                
                # Formula
                formula = MathTex(
                    r"t = \frac{\bar{x}_1 - \bar{x}_2}{s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}",
                    font_size=30
                )
                formula.to_edge(DOWN).shift(UP * 1.5)
                
                self.play(Write(formula))
                
                # Results
                results = VGroup(
                    Text(f"t-statistic: {t_stat:.3f}", font_size=24),
                    Text(f"df: {df}", font_size=24),
                    Text(f"p-value: {p_value:.4f}", font_size=24),
                    Text(
                        "Reject H₀" if p_value < 0.05 else "Fail to reject H₀",
                        font_size=24,
                        color=RED if p_value < 0.05 else GREEN
                    )
                )
                results.arrange(DOWN, buff=0.2)
                results.to_edge(DOWN)
                
                self.play(Write(results))
        
        elif self.test_type == "paired":
            # Generate paired data
            before = np.random.normal(0, 1, self.sample_size)
            after = before + np.random.normal(self.effect_size, 0.5, self.sample_size)
            differences = after - before
            
            # Display
            axes = Axes(
                x_range=[0, self.sample_size + 1, 5],
                y_range=[-3, 4, 1],
                x_length=10,
                y_length=5,
                axis_config={"include_numbers": True}
            )
            axes_labels = axes.get_axis_labels(x_label="Subject", y_label="Value")
            
            self.play(Create(axes), Write(axes_labels))
            
            # Plot paired points
            for i in range(min(self.sample_size, 20)):  # Limit for visibility
                before_dot = Dot(
                    axes.coords_to_point(i + 1, before[i]),
                    color=BLUE
                )
                after_dot = Dot(
                    axes.coords_to_point(i + 1, after[i]),
                    color=RED
                )
                connection = Line(
                    before_dot.get_center(),
                    after_dot.get_center(),
                    color=GRAY,
                    stroke_width=1
                )
                
                self.play(
                    Create(before_dot),
                    Create(after_dot),
                    Create(connection),
                    run_time=0.1
                )
            
            # Legend
            legend = VGroup(
                VGroup(Dot(color=BLUE), Text("Before", font_size=20)),
                VGroup(Dot(color=RED), Text("After", font_size=20))
            )
            for item in legend:
                item.arrange(RIGHT, buff=0.2)
            legend.arrange(DOWN, buff=0.2)
            legend.to_corner(UR)
            
            self.play(Create(legend))
            
            if self.show_calculation:
                # Show differences
                diff_text = Text("Analyzing differences...", font_size=24)
                diff_text.to_edge(DOWN).shift(UP * 2)
                self.play(Write(diff_text))
                
                # t-test on differences
                t_stat, p_value = stats.ttest_1samp(differences, 0)
                
                results = VGroup(
                    Text(f"Mean difference: {np.mean(differences):.3f}", font_size=20),
                    Text(f"t-statistic: {t_stat:.3f}", font_size=20),
                    Text(f"p-value: {p_value:.4f}", font_size=20),
                    Text(
                        "Significant change" if p_value < 0.05 else "No significant change",
                        font_size=20,
                        color=RED if p_value < 0.05 else GREEN
                    )
                )
                results.arrange(DOWN, buff=0.2)
                results.next_to(diff_text, DOWN)
                
                self.play(Write(results))
        
        self.wait(2)


class ANOVAVisualization(Scene):
    def __init__(self, n_groups=3, samples_per_group=20, 
                 show_f_distribution=True, show_calculations=True, **kwargs):
        self.n_groups = n_groups
        self.samples_per_group = samples_per_group
        self.show_f_distribution = show_f_distribution
        self.show_calculations = show_calculations
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Analysis of Variance (ANOVA)", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate data for multiple groups
        np.random.seed(42)
        groups = []
        means = [0, 0.5, 1.2][:self.n_groups]  # Different means
        
        for i in range(self.n_groups):
            groups.append(np.random.normal(means[i], 1, self.samples_per_group))
        
        # Create axes for data visualization
        axes = Axes(
            x_range=[0, self.n_groups + 1, 1],
            y_range=[-3, 5, 1],
            x_length=8,
            y_length=5,
            axis_config={"include_numbers": True}
        )
        axes_labels = axes.get_axis_labels(x_label="Group", y_label="Value")
        axes.shift(LEFT * 2)
        
        self.play(Create(axes), Write(axes_labels))
        
        # Plot data points and means
        all_points = VGroup()
        group_means = []
        colors = [BLUE, RED, GREEN, YELLOW, PURPLE][:self.n_groups]
        
        for i, (group_data, color) in enumerate(zip(groups, colors)):
            # Plot individual points
            for value in group_data[:10]:  # Limit points for visibility
                dot = Dot(
                    axes.coords_to_point(i + 1 + np.random.uniform(-0.2, 0.2), value),
                    color=color,
                    radius=0.05
                )
                all_points.add(dot)
            
            # Group mean
            mean_val = np.mean(group_data)
            group_means.append(mean_val)
            mean_line = Line(
                axes.coords_to_point(i + 0.7, mean_val),
                axes.coords_to_point(i + 1.3, mean_val),
                color=color,
                stroke_width=4
            )
            mean_label = Text(f"μ{i+1}", font_size=16, color=color)
            mean_label.next_to(mean_line, RIGHT)
            
            self.play(
                Create(all_points[-10:]),
                Create(mean_line),
                Write(mean_label),
                run_time=0.5
            )
        
        # Grand mean
        all_data = np.concatenate(groups)
        grand_mean = np.mean(all_data)
        grand_mean_line = DashedLine(
            axes.coords_to_point(0.5, grand_mean),
            axes.coords_to_point(self.n_groups + 0.5, grand_mean),
            color=WHITE,
            stroke_width=2
        )
        grand_mean_label = Text("Grand Mean", font_size=16)
        grand_mean_label.next_to(grand_mean_line, RIGHT)
        
        self.play(Create(grand_mean_line), Write(grand_mean_label))
        
        if self.show_calculations:
            # Show variance decomposition
            variance_text = VGroup(
                Text("Variance Decomposition:", font_size=24, color=YELLOW),
                MathTex(r"SS_{total} = SS_{between} + SS_{within}", font_size=20),
                Text("", font_size=16),  # Placeholder for values
            )
            variance_text.arrange(DOWN, buff=0.3)
            variance_text.to_edge(RIGHT).shift(UP)
            
            self.play(Write(variance_text[0]))
            self.play(Write(variance_text[1]))
            
            # Calculate actual values
            ss_total = np.sum((all_data - grand_mean) ** 2)
            ss_between = sum(len(group) * (mean - grand_mean) ** 2 
                           for group, mean in zip(groups, group_means))
            ss_within = sum(np.sum((group - mean) ** 2) 
                          for group, mean in zip(groups, group_means))
            
            # F-statistic
            df_between = self.n_groups - 1
            df_within = len(all_data) - self.n_groups
            ms_between = ss_between / df_between
            ms_within = ss_within / df_within
            f_stat = ms_between / ms_within
            p_value = 1 - stats.f.cdf(f_stat, df_between, df_within)
            
            # Display results
            results = VGroup(
                Text(f"F = {f_stat:.3f}", font_size=20),
                Text(f"df = ({df_between}, {df_within})", font_size=20),
                Text(f"p-value = {p_value:.4f}", font_size=20),
                Text(
                    "Reject H₀: Groups differ" if p_value < 0.05 else "Fail to reject H₀",
                    font_size=20,
                    color=RED if p_value < 0.05 else GREEN
                )
            )
            results.arrange(DOWN, buff=0.2)
            results.next_to(variance_text, DOWN, buff=0.5)
            
            self.play(Write(results))
        
        if self.show_f_distribution:
            # Show F-distribution
            f_axes = Axes(
                x_range=[0, 5, 1],
                y_range=[0, 1, 0.2],
                x_length=6,
                y_length=3,
                axis_config={"include_numbers": True}
            )
            f_axes.to_edge(DOWN).shift(RIGHT * 2)
            f_label = Text("F-distribution", font_size=16)
            f_label.next_to(f_axes, UP)
            
            self.play(Create(f_axes), Write(f_label))
            
            # Plot F-distribution
            x_vals = np.linspace(0.01, 5, 200)
            y_vals = stats.f.pdf(x_vals, df_between, df_within)
            
            f_curve = f_axes.plot_line_graph(
                x_values=x_vals,
                y_values=y_vals,
                line_color=PURPLE,
                stroke_width=2
            )
            
            self.play(Create(f_curve))
            
            # Mark critical value and observed F
            f_critical = stats.f.ppf(0.95, df_between, df_within)
            
            critical_line = DashedLine(
                f_axes.coords_to_point(f_critical, 0),
                f_axes.coords_to_point(f_critical, 0.8),
                color=RED
            )
            observed_line = DashedLine(
                f_axes.coords_to_point(f_stat, 0),
                f_axes.coords_to_point(f_stat, 0.8),
                color=GREEN
            )
            
            self.play(Create(critical_line), Create(observed_line))
            
            # Labels
            critical_label = Text("Critical", font_size=12, color=RED)
            critical_label.next_to(critical_line, UP)
            observed_label = Text("Observed", font_size=12, color=GREEN)
            observed_label.next_to(observed_line, UP)
            
            self.play(Write(critical_label), Write(observed_label))
        
        self.wait(2)


class ChiSquareTest(Scene):
    def __init__(self, contingency_table=[[50, 30], [20, 40]], 
                 categories=["A", "B"], groups=["Group 1", "Group 2"],
                 show_expected=True, **kwargs):
        self.observed = np.array(contingency_table)
        self.categories = categories
        self.groups = groups
        self.show_expected = show_expected
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Chi-Square Test of Independence", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create observed frequency table
        obs_table = Table(
            [[str(val) for val in row] for row in self.observed],
            row_labels=[Text(label, font_size=20) for label in self.groups],
            col_labels=[Text(label, font_size=20) for label in self.categories],
            include_outer_lines=True
        )
        obs_table.scale(0.8)
        obs_table.shift(LEFT * 3 + UP * 0.5)
        
        obs_label = Text("Observed Frequencies", font_size=24)
        obs_label.next_to(obs_table, UP)
        
        self.play(Write(obs_label), Create(obs_table))
        
        # Calculate expected frequencies
        row_totals = self.observed.sum(axis=1)
        col_totals = self.observed.sum(axis=0)
        total = self.observed.sum()
        
        expected = np.outer(row_totals, col_totals) / total
        
        if self.show_expected:
            # Create expected frequency table
            exp_table = Table(
                [[f"{val:.1f}" for val in row] for row in expected],
                row_labels=[Text(label, font_size=20) for label in self.groups],
                col_labels=[Text(label, font_size=20) for label in self.categories],
                include_outer_lines=True
            )
            exp_table.scale(0.8)
            exp_table.shift(RIGHT * 3 + UP * 0.5)
            
            exp_label = Text("Expected Frequencies", font_size=24)
            exp_label.next_to(exp_table, UP)
            
            self.play(Write(exp_label), Create(exp_table))
        
        # Chi-square formula
        formula = MathTex(
            r"\chi^2 = \sum_{i,j} \frac{(O_{ij} - E_{ij})^2}{E_{ij}}",
            font_size=30
        )
        formula.shift(DOWN * 2)
        
        self.play(Write(formula))
        
        # Calculate chi-square statistic
        chi2_stat = np.sum((self.observed - expected) ** 2 / expected)
        df = (self.observed.shape[0] - 1) * (self.observed.shape[1] - 1)
        p_value = 1 - stats.chi2.cdf(chi2_stat, df)
        
        # Display results
        results = VGroup(
            Text(f"χ² = {chi2_stat:.3f}", font_size=24),
            Text(f"df = {df}", font_size=24),
            Text(f"p-value = {p_value:.4f}", font_size=24),
            Text(
                "Variables are dependent" if p_value < 0.05 else "Variables are independent",
                font_size=24,
                color=RED if p_value < 0.05 else GREEN
            )
        )
        results.arrange(DOWN, buff=0.2)
        results.next_to(formula, DOWN, buff=0.5)
        
        self.play(Write(results))
        
        # Visualize with stacked bar chart
        self.wait()
        self.play(
            FadeOut(obs_table), FadeOut(exp_table),
            FadeOut(obs_label), FadeOut(exp_label)
        )
        
        # Create stacked bar chart
        chart_axes = Axes(
            x_range=[0, len(self.groups) + 1, 1],
            y_range=[0, max(row_totals) * 1.2, 20],
            x_length=6,
            y_length=4,
            axis_config={"include_numbers": True}
        )
        chart_axes.shift(UP * 0.5)
        
        self.play(Create(chart_axes))
        
        bar_width = 0.6
        colors = [BLUE, RED, GREEN, YELLOW]
        
        for i, group in enumerate(self.groups):
            bottom = 0
            for j, (value, color) in enumerate(zip(self.observed[i], colors)):
                bar = Rectangle(
                    width=bar_width,
                    height=value * chart_axes.y_length / (max(row_totals) * 1.2),
                    fill_color=color,
                    fill_opacity=0.7,
                    stroke_color=WHITE
                )
                bar.move_to(
                    chart_axes.coords_to_point(i + 1, bottom + value/2)
                )
                
                self.play(Create(bar), run_time=0.5)
                bottom += value
            
            # Group label
            group_label = Text(group, font_size=16)
            group_label.next_to(chart_axes.coords_to_point(i + 1, 0), DOWN)
            self.play(Write(group_label))
        
        # Legend
        legend = VGroup()
        for j, (category, color) in enumerate(zip(self.categories, colors)):
            item = VGroup(
                Square(side_length=0.3, color=color, fill_opacity=0.7),
                Text(category, font_size=16)
            )
            item.arrange(RIGHT, buff=0.2)
            legend.add(item)
        
        legend.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        legend.to_edge(RIGHT)
        
        self.play(Create(legend))
        
        self.wait(2)