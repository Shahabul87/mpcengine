from manim import *
import numpy as np
from scipy import stats


class NormalDistribution(Scene):
    def __init__(self, mean=0, std_dev=1, show_percentiles=True, 
                 animate_samples=True, sample_size=1000, **kwargs):
        self.mean = mean
        self.std_dev = std_dev
        self.show_percentiles = show_percentiles
        self.animate_samples = animate_samples
        self.sample_size = sample_size
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text(f"Normal Distribution (μ={self.mean}, σ={self.std_dev})", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create axes
        x_range = [self.mean - 4*self.std_dev, self.mean + 4*self.std_dev, self.std_dev]
        axes = Axes(
            x_range=x_range,
            y_range=[0, 0.5, 0.1],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": True, "decimal_number_config": {"num_decimal_places": 1}}
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        
        self.play(Create(axes), Write(axes_labels))
        
        # Create normal distribution curve
        x_vals = np.linspace(x_range[0], x_range[1], 200)
        y_vals = stats.norm.pdf(x_vals, self.mean, self.std_dev)
        
        # Scale y values to fit axes
        max_y = max(y_vals)
        scale_factor = 0.4 / max_y
        y_vals_scaled = y_vals * scale_factor
        
        curve = axes.plot_line_graph(
            x_values=x_vals,
            y_values=y_vals_scaled,
            line_color=BLUE,
            stroke_width=3
        )
        
        self.play(Create(curve))
        
        # Show standard deviations
        if self.show_percentiles:
            # 68-95-99.7 rule
            regions = [
                (self.mean - self.std_dev, self.mean + self.std_dev, GREEN, "68%"),
                (self.mean - 2*self.std_dev, self.mean + 2*self.std_dev, YELLOW, "95%"),
                (self.mean - 3*self.std_dev, self.mean + 3*self.std_dev, RED, "99.7%")
            ]
            
            for lower, upper, color, percentage in regions:
                # Create filled area
                x_area = np.linspace(lower, upper, 100)
                y_area = stats.norm.pdf(x_area, self.mean, self.std_dev) * scale_factor
                
                area = axes.plot_line_graph(
                    x_values=x_area,
                    y_values=y_area,
                    line_color=color,
                    fill_color=color,
                    fill_opacity=0.3,
                    stroke_width=0
                )
                
                # Add percentage label
                label = Text(percentage, font_size=20, color=color)
                label.next_to(axes.coords_to_point((lower + upper) / 2, 0), DOWN)
                
                self.play(Create(area), Write(label))
                self.wait(0.5)
        
        # Animate random samples
        if self.animate_samples:
            samples_text = Text(f"Random Samples (n={self.sample_size})", font_size=24)
            samples_text.to_edge(DOWN)
            self.play(Write(samples_text))
            
            # Generate samples
            samples = np.random.normal(self.mean, self.std_dev, self.sample_size)
            
            # Create histogram
            hist_vals, bins = np.histogram(samples, bins=30, density=True)
            hist_vals_scaled = hist_vals * scale_factor
            
            bars = VGroup()
            for i in range(len(hist_vals)):
                bar_height = hist_vals_scaled[i]
                bar_width = (bins[i+1] - bins[i]) * axes.x_length / (x_range[1] - x_range[0])
                bar = Rectangle(
                    width=bar_width,
                    height=bar_height * axes.y_length / 0.5,
                    stroke_width=0,
                    fill_color=ORANGE,
                    fill_opacity=0.5
                )
                bar.move_to(axes.coords_to_point((bins[i] + bins[i+1]) / 2, bar_height / 2))
                bars.add(bar)
            
            self.play(Create(bars), run_time=2)
            self.wait(1)
            
            # Show that histogram approximates the curve
            convergence_text = Text("Histogram converges to curve as n → ∞", font_size=20, color=ORANGE)
            convergence_text.next_to(samples_text, UP)
            self.play(Write(convergence_text))
        
        self.wait(2)


class BinomialDistribution(Scene):
    def __init__(self, n_trials=10, p_success=0.5, show_formula=True, 
                 animate_trials=True, **kwargs):
        self.n_trials = n_trials
        self.p_success = p_success
        self.show_formula = show_formula
        self.animate_trials = animate_trials
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text(f"Binomial Distribution (n={self.n_trials}, p={self.p_success})", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Show formula if requested
        if self.show_formula:
            formula = MathTex(
                r"P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}",
                font_size=30
            )
            formula.next_to(title, DOWN, buff=0.3)
            self.play(Write(formula))
            self.wait()
            self.play(formula.animate.scale(0.7).to_corner(UR))
        
        # Calculate probabilities
        k_values = np.arange(0, self.n_trials + 1)
        probabilities = [stats.binom.pmf(k, self.n_trials, self.p_success) for k in k_values]
        
        # Create bar chart
        chart = BarChart(
            values=probabilities,
            bar_names=[str(k) for k in k_values],
            y_range=[0, max(probabilities) * 1.2, 0.1],
            x_length=10,
            y_length=5,
            bar_colors=[BLUE]
        )
        chart.shift(DOWN * 0.5)
        
        self.play(Create(chart))
        
        # Add expected value and variance
        expected_value = self.n_trials * self.p_success
        variance = self.n_trials * self.p_success * (1 - self.p_success)
        
        stats_text = VGroup(
            Text(f"E[X] = np = {expected_value:.2f}", font_size=24),
            Text(f"Var(X) = np(1-p) = {variance:.2f}", font_size=24)
        )
        stats_text.arrange(DOWN, buff=0.2)
        stats_text.to_edge(LEFT)
        
        self.play(Write(stats_text))
        
        # Animate coin flips if requested
        if self.animate_trials:
            trial_text = Text("Simulating coin flips...", font_size=20)
            trial_text.to_edge(DOWN)
            self.play(Write(trial_text))
            
            # Create coins
            coins = VGroup()
            for i in range(min(self.n_trials, 10)):  # Limit to 10 for visibility
                coin = Circle(radius=0.3, color=YELLOW, fill_opacity=0.8)
                coin.shift(RIGHT * (i - 4.5) * 0.8)
                coins.add(coin)
            
            self.play(Create(coins))
            
            # Simulate flips
            successes = 0
            for i, coin in enumerate(coins):
                if np.random.random() < self.p_success:
                    self.play(coin.animate.set_color(GREEN), run_time=0.2)
                    successes += 1
                else:
                    self.play(coin.animate.set_color(RED), run_time=0.2)
            
            result_text = Text(f"Result: {successes} successes", font_size=20, color=GREEN)
            result_text.next_to(trial_text, UP)
            self.play(Write(result_text))
            
            # Highlight corresponding bar
            if successes < len(chart.bars):
                self.play(chart.bars[successes].animate.set_color(GREEN))
        
        self.wait(2)


class PoissonDistribution(Scene):
    def __init__(self, lambda_param=3, max_k=15, show_examples=True, **kwargs):
        self.lambda_param = lambda_param
        self.max_k = max_k
        self.show_examples = show_examples
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text(f"Poisson Distribution (λ={self.lambda_param})", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Show formula
        formula = MathTex(
            r"P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}",
            font_size=30
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(formula))
        self.wait()
        self.play(formula.animate.scale(0.7).to_corner(UR))
        
        # Calculate probabilities
        k_values = np.arange(0, self.max_k + 1)
        probabilities = [stats.poisson.pmf(k, self.lambda_param) for k in k_values]
        
        # Create bar chart
        chart = BarChart(
            values=probabilities,
            bar_names=[str(k) for k in k_values],
            y_range=[0, max(probabilities) * 1.2, 0.05],
            x_length=10,
            y_length=5,
            bar_colors=[PURPLE]
        )
        chart.shift(DOWN * 0.5)
        
        self.play(Create(chart))
        
        # Show mean and variance
        stats_text = VGroup(
            Text(f"E[X] = λ = {self.lambda_param}", font_size=24),
            Text(f"Var(X) = λ = {self.lambda_param}", font_size=24),
            Text("(Mean = Variance for Poisson)", font_size=18, color=GRAY)
        )
        stats_text.arrange(DOWN, buff=0.2)
        stats_text.to_edge(LEFT)
        
        self.play(Write(stats_text))
        
        # Show examples if requested
        if self.show_examples:
            examples = VGroup(
                Text("Common Applications:", font_size=20, color=YELLOW),
                Text("• Customers arriving per hour", font_size=16),
                Text("• Defects per product", font_size=16),
                Text("• Emails received per day", font_size=16),
                Text("• Accidents per month", font_size=16)
            )
            examples.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            examples.to_edge(RIGHT)
            
            self.play(Write(examples))
            
            # Animate example: customers arriving
            customer_dots = VGroup()
            time_line = Line(LEFT * 4, RIGHT * 4, color=GRAY)
            time_line.shift(DOWN * 2.5)
            self.play(Create(time_line))
            
            # Simulate arrivals
            arrival_times = np.sort(np.random.uniform(0, 1, 
                                   np.random.poisson(self.lambda_param)))
            
            for t in arrival_times:
                dot = Dot(
                    time_line.point_from_proportion(t),
                    color=GREEN,
                    radius=0.1
                )
                customer_dots.add(dot)
                self.play(Create(dot), run_time=0.2)
            
            count_text = Text(f"Arrivals: {len(arrival_times)}", font_size=20, color=GREEN)
            count_text.next_to(time_line, DOWN)
            self.play(Write(count_text))
        
        self.wait(2)


class ExponentialDistribution(Scene):
    def __init__(self, lambda_param=1, show_cdf=True, show_memoryless=True, **kwargs):
        self.lambda_param = lambda_param
        self.show_cdf = show_cdf
        self.show_memoryless = show_memoryless
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text(f"Exponential Distribution (λ={self.lambda_param})", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create axes
        axes = Axes(
            x_range=[0, 5/self.lambda_param, 0.5/self.lambda_param],
            y_range=[0, self.lambda_param * 1.2, 0.2],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": True}
        )
        axes_labels = axes.get_axis_labels(x_label="t", y_label="f(t)")
        
        self.play(Create(axes), Write(axes_labels))
        
        # PDF
        x_vals = np.linspace(0, 5/self.lambda_param, 200)
        pdf_vals = self.lambda_param * np.exp(-self.lambda_param * x_vals)
        
        pdf_curve = axes.plot_line_graph(
            x_values=x_vals,
            y_values=pdf_vals,
            line_color=BLUE,
            stroke_width=3
        )
        
        pdf_label = MathTex(
            f"f(t) = {self.lambda_param}e^{{-{self.lambda_param}t}}",
            font_size=24,
            color=BLUE
        )
        pdf_label.to_corner(UL)
        
        self.play(Create(pdf_curve), Write(pdf_label))
        
        # Show CDF if requested
        if self.show_cdf:
            cdf_vals = 1 - np.exp(-self.lambda_param * x_vals)
            
            # Create second axes for CDF
            cdf_axes = Axes(
                x_range=[0, 5/self.lambda_param, 0.5/self.lambda_param],
                y_range=[0, 1.2, 0.2],
                x_length=10,
                y_length=5,
                axis_config={"include_numbers": True}
            )
            cdf_axes.shift(DOWN * 3)
            
            cdf_curve = cdf_axes.plot_line_graph(
                x_values=x_vals,
                y_values=cdf_vals,
                line_color=GREEN,
                stroke_width=3
            )
            
            cdf_label = MathTex(
                f"F(t) = 1 - e^{{-{self.lambda_param}t}}",
                font_size=24,
                color=GREEN
            )
            cdf_label.next_to(pdf_label, DOWN)
            
            self.play(
                axes.animate.shift(UP * 1.5),
                pdf_curve.animate.shift(UP * 1.5),
                axes_labels.animate.shift(UP * 1.5)
            )
            
            cdf_axes_labels = cdf_axes.get_axis_labels(x_label="t", y_label="F(t)")
            self.play(Create(cdf_axes), Write(cdf_axes_labels))
            self.play(Create(cdf_curve), Write(cdf_label))
        
        # Show memoryless property
        if self.show_memoryless:
            memoryless_text = VGroup(
                Text("Memoryless Property:", font_size=24, color=YELLOW),
                MathTex(r"P(T > s + t | T > s) = P(T > t)", font_size=20)
            )
            memoryless_text.arrange(DOWN, buff=0.2)
            memoryless_text.to_edge(RIGHT)
            
            self.play(Write(memoryless_text))
            
            # Visual demonstration
            t1 = 1/self.lambda_param
            t2 = 2/self.lambda_param
            
            if self.show_cdf:
                target_axes = cdf_axes
            else:
                target_axes = axes
            
            v_line1 = DashedLine(
                target_axes.coords_to_point(t1, 0),
                target_axes.coords_to_point(t1, 1),
                color=YELLOW
            )
            v_line2 = DashedLine(
                target_axes.coords_to_point(t2, 0),
                target_axes.coords_to_point(t2, 1),
                color=YELLOW
            )
            
            self.play(Create(v_line1), Create(v_line2))
        
        # Show mean and variance
        stats_text = VGroup(
            Text(f"E[T] = 1/λ = {1/self.lambda_param:.2f}", font_size=20),
            Text(f"Var(T) = 1/λ² = {1/self.lambda_param**2:.2f}", font_size=20)
        )
        stats_text.arrange(DOWN, buff=0.2)
        stats_text.to_corner(DR)
        
        self.play(Write(stats_text))
        
        self.wait(2)