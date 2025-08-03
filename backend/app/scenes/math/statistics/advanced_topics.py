from manim import *
import numpy as np
from scipy import stats, special
from scipy.stats import multivariate_normal
import pandas as pd


class BayesianInference(Scene):
    def __init__(self, prior_params=(2, 2), data_size=10, 
                 show_sequential_update=True, **kwargs):
        self.prior_params = prior_params  # Beta distribution parameters
        self.data_size = data_size
        self.show_sequential_update = show_sequential_update
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Bayesian Inference: Beta-Binomial Model", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create axes
        axes = Axes(
            x_range=[0, 1, 0.2],
            y_range=[0, 4, 1],
            x_length=8,
            y_length=5,
            axis_config={"include_numbers": True, "decimal_number_config": {"num_decimal_places": 1}}
        )
        axes_labels = axes.get_axis_labels(x_label="θ", y_label="Density")
        
        self.play(Create(axes), Write(axes_labels))
        
        # Prior distribution
        alpha, beta_param = self.prior_params
        x_vals = np.linspace(0.001, 0.999, 200)
        prior_vals = stats.beta.pdf(x_vals, alpha, beta_param)
        
        prior_curve = axes.plot_line_graph(
            x_values=x_vals,
            y_values=prior_vals,
            line_color=BLUE,
            stroke_width=3
        )
        
        prior_label = VGroup(
            Text("Prior: ", font_size=20),
            MathTex(f"Beta({alpha}, {beta_param})", font_size=20, color=BLUE)
        )
        prior_label.arrange(RIGHT)
        prior_label.to_corner(UR)
        
        self.play(Create(prior_curve), Write(prior_label))
        
        # Generate data
        true_theta = 0.7
        np.random.seed(42)
        data = np.random.binomial(1, true_theta, self.data_size)
        successes = sum(data)
        failures = len(data) - successes
        
        # Data display
        data_text = VGroup(
            Text(f"Data: {self.data_size} trials", font_size=20),
            Text(f"Successes: {successes}", font_size=20, color=GREEN),
            Text(f"Failures: {failures}", font_size=20, color=RED)
        )
        data_text.arrange(DOWN, buff=0.2)
        data_text.to_edge(LEFT)
        
        self.play(Write(data_text))
        
        if self.show_sequential_update:
            # Show sequential updates
            current_alpha = alpha
            current_beta = beta_param
            
            for i in range(min(5, len(data))):  # Show first 5 updates
                # Update parameters
                if data[i] == 1:
                    current_alpha += 1
                    update_text = Text(f"Success → α + 1", font_size=16, color=GREEN)
                else:
                    current_beta += 1
                    update_text = Text(f"Failure → β + 1", font_size=16, color=RED)
                
                update_text.next_to(data_text, DOWN)
                self.play(Write(update_text))
                
                # New posterior
                posterior_vals = stats.beta.pdf(x_vals, current_alpha, current_beta)
                
                new_curve = axes.plot_line_graph(
                    x_values=x_vals,
                    y_values=posterior_vals,
                    line_color=PURPLE,
                    stroke_width=2
                )
                
                self.play(
                    Transform(prior_curve, new_curve),
                    FadeOut(update_text),
                    run_time=0.5
                )
            
            # Jump to final posterior
            self.wait()
            final_text = Text("Final posterior after all data...", font_size=20)
            final_text.next_to(data_text, DOWN)
            self.play(Write(final_text))
        
        # Final posterior
        posterior_alpha = alpha + successes
        posterior_beta = beta_param + failures
        posterior_vals = stats.beta.pdf(x_vals, posterior_alpha, posterior_beta)
        
        posterior_curve = axes.plot_line_graph(
            x_values=x_vals,
            y_values=posterior_vals,
            line_color=RED,
            stroke_width=3
        )
        
        posterior_label = VGroup(
            Text("Posterior: ", font_size=20),
            MathTex(f"Beta({posterior_alpha}, {posterior_beta})", font_size=20, color=RED)
        )
        posterior_label.arrange(RIGHT)
        posterior_label.next_to(prior_label, DOWN)
        
        self.play(
            Transform(prior_curve, posterior_curve) if self.show_sequential_update else Create(posterior_curve),
            Write(posterior_label),
            FadeOut(final_text) if self.show_sequential_update else Wait(0)
        )
        
        # Show credible interval
        ci_lower = stats.beta.ppf(0.025, posterior_alpha, posterior_beta)
        ci_upper = stats.beta.ppf(0.975, posterior_alpha, posterior_beta)
        
        ci_region_x = x_vals[(x_vals >= ci_lower) & (x_vals <= ci_upper)]
        ci_region_y = stats.beta.pdf(ci_region_x, posterior_alpha, posterior_beta)
        
        ci_area = axes.plot_line_graph(
            x_values=ci_region_x,
            y_values=ci_region_y,
            line_color=YELLOW,
            fill_color=YELLOW,
            fill_opacity=0.3,
            stroke_width=0
        )
        
        ci_text = Text(
            f"95% Credible Interval: [{ci_lower:.3f}, {ci_upper:.3f}]",
            font_size=20,
            color=YELLOW
        )
        ci_text.to_edge(DOWN)
        
        self.play(Create(ci_area), Write(ci_text))
        
        # Compare with frequentist
        freq_estimate = successes / self.data_size
        freq_se = np.sqrt(freq_estimate * (1 - freq_estimate) / self.data_size)
        freq_ci = [freq_estimate - 1.96 * freq_se, freq_estimate + 1.96 * freq_se]
        
        comparison = VGroup(
            Text("Frequentist:", font_size=18),
            Text(f"p̂ = {freq_estimate:.3f}", font_size=18),
            Text(f"95% CI: [{freq_ci[0]:.3f}, {freq_ci[1]:.3f}]", font_size=18)
        )
        comparison.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        comparison.next_to(ci_text, UP).shift(RIGHT * 3)
        
        self.play(Write(comparison))
        
        self.wait(2)


class MarkovChains(Scene):
    def __init__(self, transition_matrix=[[0.8, 0.2], [0.3, 0.7]], 
                 n_steps=20, show_stationary=True, **kwargs):
        self.transition_matrix = np.array(transition_matrix)
        self.n_steps = n_steps
        self.show_stationary = show_stationary
        self.n_states = len(transition_matrix)
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Markov Chain Dynamics", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create state diagram
        if self.n_states == 2:
            states = VGroup()
            state_labels = ["State 0", "State 1"]
            positions = [LEFT * 3, RIGHT * 3]
            
            for i, (label, pos) in enumerate(zip(state_labels, positions)):
                circle = Circle(radius=0.8, color=BLUE)
                circle.move_to(pos + UP)
                text = Text(label, font_size=24)
                text.move_to(circle.get_center())
                states.add(VGroup(circle, text))
            
            self.play(Create(states))
            
            # Add transition arrows
            arrows = VGroup()
            
            # Self loops
            for i in range(2):
                if self.transition_matrix[i, i] > 0:
                    angle = PI/4 if i == 0 else 3*PI/4
                    arc = Arc(
                        radius=0.8,
                        start_angle=angle - PI/6,
                        angle=PI/3,
                        color=YELLOW
                    )
                    arc.shift(states[i][0].get_center() + 
                             0.8 * np.array([np.cos(angle), np.sin(angle), 0]))
                    
                    prob_text = Text(
                        f"{self.transition_matrix[i, i]:.1f}",
                        font_size=18,
                        color=YELLOW
                    )
                    prob_text.next_to(arc, UP if i == 0 else DOWN)
                    
                    arrows.add(VGroup(arc, prob_text))
            
            # Cross transitions
            if self.transition_matrix[0, 1] > 0:
                arrow_01 = Arrow(
                    states[0][0].get_right() + UP * 0.2,
                    states[1][0].get_left() + UP * 0.2,
                    color=GREEN
                )
                prob_01 = Text(
                    f"{self.transition_matrix[0, 1]:.1f}",
                    font_size=18,
                    color=GREEN
                )
                prob_01.next_to(arrow_01, UP)
                arrows.add(VGroup(arrow_01, prob_01))
            
            if self.transition_matrix[1, 0] > 0:
                arrow_10 = Arrow(
                    states[1][0].get_left() + DOWN * 0.2,
                    states[0][0].get_right() + DOWN * 0.2,
                    color=RED
                )
                prob_10 = Text(
                    f"{self.transition_matrix[1, 0]:.1f}",
                    font_size=18,
                    color=RED
                )
                prob_10.next_to(arrow_10, DOWN)
                arrows.add(VGroup(arrow_10, prob_10))
            
            self.play(Create(arrows))
        
        # Show transition matrix
        matrix_label = Text("Transition Matrix P:", font_size=20)
        matrix_label.to_edge(LEFT).shift(DOWN * 2)
        
        P_matrix = Matrix(
            [[f"{val:.1f}" for val in row] for row in self.transition_matrix],
            bracket_h_buff=0.1
        )
        P_matrix.scale(0.7)
        P_matrix.next_to(matrix_label, RIGHT)
        
        self.play(Write(matrix_label), Create(P_matrix))
        
        # Simulate chain
        current_state = 0
        path = [current_state]
        
        for _ in range(self.n_steps - 1):
            probs = self.transition_matrix[current_state]
            current_state = np.random.choice(self.n_states, p=probs)
            path.append(current_state)
        
        # Plot state evolution
        path_axes = Axes(
            x_range=[0, self.n_steps, 5],
            y_range=[-0.5, self.n_states - 0.5, 1],
            x_length=8,
            y_length=3,
            axis_config={"include_numbers": True}
        )
        path_axes.to_edge(DOWN).shift(RIGHT)
        path_label = Text("State Path", font_size=20)
        path_label.next_to(path_axes, UP)
        
        self.play(Create(path_axes), Write(path_label))
        
        # Animate path
        path_graph = VGroup()
        for i in range(len(path) - 1):
            line = Line(
                path_axes.coords_to_point(i, path[i]),
                path_axes.coords_to_point(i + 1, path[i + 1]),
                color=BLUE,
                stroke_width=2
            )
            dot = Dot(
                path_axes.coords_to_point(i, path[i]),
                color=BLUE,
                radius=0.05
            )
            path_graph.add(line, dot)
            self.play(Create(line), Create(dot), run_time=0.1)
        
        # Add final dot
        final_dot = Dot(
            path_axes.coords_to_point(self.n_steps - 1, path[-1]),
            color=BLUE,
            radius=0.05
        )
        self.play(Create(final_dot))
        
        # Show stationary distribution
        if self.show_stationary:
            # Calculate stationary distribution
            eigenvals, eigenvecs = np.linalg.eig(self.transition_matrix.T)
            stationary_idx = np.argmax(np.abs(eigenvals))
            stationary = np.real(eigenvecs[:, stationary_idx])
            stationary = stationary / stationary.sum()
            
            stat_text = VGroup(
                Text("Stationary Distribution:", font_size=20, color=YELLOW),
                MathTex(f"\\pi = [{stationary[0]:.3f}, {stationary[1]:.3f}]", 
                       font_size=20, color=YELLOW)
            )
            stat_text.arrange(DOWN, buff=0.2)
            stat_text.to_corner(DR)
            
            self.play(Write(stat_text))
            
            # Show convergence
            if self.n_states == 2:
                # Highlight states according to stationary distribution
                for i, (state, prob) in enumerate(zip(states, stationary)):
                    self.play(
                        state[0].animate.set_fill(YELLOW, opacity=prob),
                        run_time=0.5
                    )
        
        self.wait(2)


class MaximumLikelihoodEstimation(Scene):
    def __init__(self, distribution="normal", sample_size=50, 
                 show_log_likelihood=True, show_optimization=True, **kwargs):
        self.distribution = distribution
        self.sample_size = sample_size
        self.show_log_likelihood = show_log_likelihood
        self.show_optimization = show_optimization
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Maximum Likelihood Estimation", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate data
        np.random.seed(42)
        if self.distribution == "normal":
            true_mu, true_sigma = 2, 1.5
            data = np.random.normal(true_mu, true_sigma, self.sample_size)
            param_names = ["μ", "σ"]
        elif self.distribution == "exponential":
            true_lambda = 0.5
            data = np.random.exponential(1/true_lambda, self.sample_size)
            param_names = ["λ"]
        
        # Display data histogram
        hist_axes = Axes(
            x_range=[min(data) - 1, max(data) + 1, 1],
            y_range=[0, 0.5, 0.1],
            x_length=6,
            y_length=3,
            axis_config={"include_numbers": True}
        )
        hist_axes.to_edge(LEFT).shift(UP * 0.5)
        
        self.play(Create(hist_axes))
        
        # Create histogram
        hist_vals, bins = np.histogram(data, bins=15, density=True)
        bars = VGroup()
        
        for i in range(len(hist_vals)):
            bar_height = hist_vals[i]
            bar_width = bins[i+1] - bins[i]
            bar = Rectangle(
                width=bar_width * hist_axes.x_length / (hist_axes.x_range[1] - hist_axes.x_range[0]),
                height=bar_height * hist_axes.y_length / hist_axes.y_range[1],
                stroke_width=0,
                fill_color=BLUE,
                fill_opacity=0.5
            )
            bar.move_to(
                hist_axes.coords_to_point((bins[i] + bins[i+1])/2, bar_height/2)
            )
            bars.add(bar)
        
        data_label = Text("Sample Data", font_size=20)
        data_label.next_to(hist_axes, UP)
        
        self.play(Create(bars), Write(data_label))
        
        # Likelihood function
        likelihood_text = VGroup(
            Text("Likelihood Function:", font_size=24),
            MathTex(
                r"L(\theta | x) = \prod_{i=1}^n f(x_i | \theta)",
                font_size=20
            )
        )
        likelihood_text.arrange(DOWN, buff=0.2)
        likelihood_text.to_edge(RIGHT).shift(UP)
        
        self.play(Write(likelihood_text))
        
        if self.show_log_likelihood:
            log_likelihood_text = VGroup(
                Text("Log-Likelihood:", font_size=24),
                MathTex(
                    r"\ell(\theta) = \sum_{i=1}^n \log f(x_i | \theta)",
                    font_size=20
                )
            )
            log_likelihood_text.arrange(DOWN, buff=0.2)
            log_likelihood_text.next_to(likelihood_text, DOWN, buff=0.5)
            
            self.play(Write(log_likelihood_text))
        
        if self.show_optimization and self.distribution == "normal":
            # Show optimization surface for normal distribution
            mu_range = np.linspace(0, 4, 50)
            sigma_range = np.linspace(0.5, 3, 50)
            
            # Calculate log-likelihood surface
            log_lik_surface = np.zeros((len(mu_range), len(sigma_range)))
            
            for i, mu in enumerate(mu_range):
                for j, sigma in enumerate(sigma_range):
                    log_lik = -self.sample_size * np.log(sigma) - \
                             np.sum((data - mu)**2) / (2 * sigma**2)
                    log_lik_surface[i, j] = log_lik
            
            # Create contour plot
            contour_axes = Axes(
                x_range=[0, 4, 1],
                y_range=[0.5, 3, 0.5],
                x_length=5,
                y_length=4,
                axis_config={"include_numbers": True}
            )
            contour_axes.to_edge(DOWN).shift(RIGHT * 2)
            contour_labels = contour_axes.get_axis_labels(
                x_label="μ", 
                y_label="σ"
            )
            
            self.play(Create(contour_axes), Write(contour_labels))
            
            # MLE point
            mle_mu = np.mean(data)
            mle_sigma = np.std(data, ddof=0)
            
            mle_dot = Dot(
                contour_axes.coords_to_point(mle_mu, mle_sigma),
                color=RED,
                radius=0.1
            )
            mle_label = Text("MLE", font_size=16, color=RED)
            mle_label.next_to(mle_dot, UR)
            
            # True parameters
            true_dot = Dot(
                contour_axes.coords_to_point(true_mu, true_sigma),
                color=GREEN,
                radius=0.1
            )
            true_label = Text("True", font_size=16, color=GREEN)
            true_label.next_to(true_dot, DL)
            
            self.play(
                Create(mle_dot), Write(mle_label),
                Create(true_dot), Write(true_label)
            )
            
            # Display estimates
            estimates = VGroup(
                Text("MLE Estimates:", font_size=20, color=RED),
                MathTex(f"\\hat{{\\mu}} = {mle_mu:.3f}", font_size=18),
                MathTex(f"\\hat{{\\sigma}} = {mle_sigma:.3f}", font_size=18)
            )
            estimates.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            estimates.to_edge(DOWN).shift(LEFT * 3)
            
            self.play(Write(estimates))
        
        self.wait(2)


class MonteCarloMethods(Scene):
    def __init__(self, target_function="pi", n_samples=1000, 
                 show_convergence=True, method="rejection", **kwargs):
        self.target_function = target_function
        self.n_samples = n_samples
        self.show_convergence = show_convergence
        self.method = method
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text(f"Monte Carlo {self.method.capitalize()} Sampling", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        if self.target_function == "pi" and self.method == "rejection":
            # Estimate π using rejection sampling
            axes = Axes(
                x_range=[-1.2, 1.2, 0.5],
                y_range=[-1.2, 1.2, 0.5],
                x_length=6,
                y_length=6,
                axis_config={"include_numbers": True}
            )
            self.play(Create(axes))
            
            # Draw unit circle
            circle = Circle(radius=3, color=BLUE)
            square = Square(side_length=6, color=WHITE)
            
            self.play(Create(square), Create(circle))
            
            # Generate random points
            np.random.seed(42)
            points_in = 0
            points_total = 0
            dots = VGroup()
            
            # Animate sampling
            for i in range(min(200, self.n_samples)):
                x, y = np.random.uniform(-1, 1, 2)
                point = axes.coords_to_point(x, y)
                
                if x**2 + y**2 <= 1:
                    dot = Dot(point, color=GREEN, radius=0.03)
                    points_in += 1
                else:
                    dot = Dot(point, color=RED, radius=0.03)
                
                points_total += 1
                dots.add(dot)
                
                if i < 50:  # Animate first 50 points
                    self.play(Create(dot), run_time=0.05)
                elif i == 50:
                    remaining = VGroup(*[dots[j] for j in range(50, len(dots))])
                    self.play(Create(remaining), run_time=1)
            
            # Calculate estimate
            pi_estimate = 4 * points_in / points_total
            
            estimate_text = VGroup(
                Text(f"Points: {points_total}", font_size=20),
                Text(f"Inside circle: {points_in}", font_size=20, color=GREEN),
                Text(f"π estimate: {pi_estimate:.4f}", font_size=24, color=YELLOW),
                Text(f"Error: {abs(np.pi - pi_estimate):.4f}", font_size=20)
            )
            estimate_text.arrange(DOWN, buff=0.2)
            estimate_text.to_edge(RIGHT)
            
            self.play(Write(estimate_text))
            
            if self.show_convergence:
                # Show convergence plot
                self.wait()
                self.play(
                    FadeOut(dots), FadeOut(circle), FadeOut(square),
                    axes.animate.shift(LEFT * 3).scale(0.7)
                )
                
                # Convergence plot
                conv_axes = Axes(
                    x_range=[0, self.n_samples, self.n_samples/4],
                    y_range=[2.5, 3.5, 0.2],
                    x_length=6,
                    y_length=4,
                    axis_config={"include_numbers": True}
                )
                conv_axes.shift(RIGHT * 2)
                conv_labels = conv_axes.get_axis_labels(
                    x_label="Samples", 
                    y_label="π estimate"
                )
                
                self.play(Create(conv_axes), Write(conv_labels))
                
                # Calculate convergence
                estimates = []
                points_in = 0
                
                for i in range(1, self.n_samples + 1):
                    x, y = np.random.uniform(-1, 1, 2)
                    if x**2 + y**2 <= 1:
                        points_in += 1
                    if i % 10 == 0:  # Record every 10th
                        estimates.append((i, 4 * points_in / i))
                
                # Plot convergence
                conv_graph = VGroup()
                for i in range(len(estimates) - 1):
                    line = Line(
                        conv_axes.coords_to_point(estimates[i][0], estimates[i][1]),
                        conv_axes.coords_to_point(estimates[i+1][0], estimates[i+1][1]),
                        color=BLUE,
                        stroke_width=2
                    )
                    conv_graph.add(line)
                
                # True value line
                true_line = DashedLine(
                    conv_axes.coords_to_point(0, np.pi),
                    conv_axes.coords_to_point(self.n_samples, np.pi),
                    color=GREEN,
                    stroke_width=2
                )
                true_label = Text("π = 3.14159...", font_size=16, color=GREEN)
                true_label.next_to(true_line, RIGHT)
                
                self.play(Create(conv_graph), Create(true_line), Write(true_label))
        
        elif self.method == "importance":
            # Importance sampling example
            target_text = VGroup(
                Text("Target: Heavy-tailed distribution", font_size=24),
                MathTex(r"p(x) \propto \frac{1}{1 + x^2}", font_size=20)
            )
            target_text.arrange(DOWN)
            target_text.to_edge(LEFT).shift(UP)
            
            self.play(Write(target_text))
            
            # Create axes
            axes = Axes(
                x_range=[-5, 5, 1],
                y_range=[0, 0.5, 0.1],
                x_length=8,
                y_length=4,
                axis_config={"include_numbers": True}
            )
            axes.shift(DOWN)
            
            self.play(Create(axes))
            
            # Plot target (Cauchy) and proposal (Normal) distributions
            x_vals = np.linspace(-5, 5, 200)
            
            # Cauchy (normalized)
            cauchy_vals = 1 / (np.pi * (1 + x_vals**2))
            target_curve = axes.plot_line_graph(
                x_values=x_vals,
                y_values=cauchy_vals,
                line_color=BLUE,
                stroke_width=3
            )
            
            # Normal proposal
            normal_vals = stats.norm.pdf(x_vals, 0, 2)
            proposal_curve = axes.plot_line_graph(
                x_values=x_vals,
                y_values=normal_vals,
                line_color=RED,
                stroke_width=2
            )
            
            # Labels
            curves_label = VGroup(
                VGroup(
                    Text("Target", font_size=16, color=BLUE),
                    Text("(Cauchy)", font_size=14, color=BLUE)
                ).arrange(DOWN, buff=0.1),
                VGroup(
                    Text("Proposal", font_size=16, color=RED),
                    Text("(Normal)", font_size=14, color=RED)
                ).arrange(DOWN, buff=0.1)
            )
            curves_label.arrange(RIGHT, buff=1)
            curves_label.next_to(axes, UP)
            
            self.play(
                Create(target_curve), 
                Create(proposal_curve),
                Write(curves_label)
            )
            
            # Show importance weights
            weights_text = VGroup(
                Text("Importance weights:", font_size=20),
                MathTex(r"w(x) = \frac{p(x)}{q(x)}", font_size=20)
            )
            weights_text.arrange(DOWN)
            weights_text.to_edge(RIGHT).shift(UP)
            
            self.play(Write(weights_text))
            
            # Sample and show weights
            samples = np.random.normal(0, 2, 20)
            weights = (1 / (np.pi * (1 + samples**2))) / stats.norm.pdf(samples, 0, 2)
            
            # Visualize samples with weights
            for i in range(min(10, len(samples))):
                x = samples[i]
                w = weights[i]
                
                dot = Dot(
                    axes.coords_to_point(x, 0),
                    color=YELLOW,
                    radius=0.05 * min(w, 3)  # Size proportional to weight
                )
                
                weight_line = Line(
                    axes.coords_to_point(x, 0),
                    axes.coords_to_point(x, min(0.4, w * 0.1)),
                    color=YELLOW,
                    stroke_width=2
                )
                
                self.play(Create(dot), Create(weight_line), run_time=0.2)
        
        self.wait(2)


class KernelDensityEstimation(Scene):
    def __init__(self, sample_size=30, bandwidth=0.5, 
                 kernel_type="gaussian", show_individual_kernels=True, **kwargs):
        self.sample_size = sample_size
        self.bandwidth = bandwidth
        self.kernel_type = kernel_type
        self.show_individual_kernels = show_individual_kernels
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Kernel Density Estimation", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate bimodal data
        np.random.seed(42)
        data1 = np.random.normal(-2, 0.5, self.sample_size // 2)
        data2 = np.random.normal(2, 0.8, self.sample_size // 2)
        data = np.concatenate([data1, data2])
        
        # Create axes
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[0, 0.5, 0.1],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": True}
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="Density")
        
        self.play(Create(axes), Write(axes_labels))
        
        # Plot data points
        data_dots = VGroup()
        for x in data:
            dot = Dot(
                axes.coords_to_point(x, 0),
                color=BLUE,
                radius=0.05
            )
            data_dots.add(dot)
        
        self.play(Create(data_dots))
        
        # Show individual kernels
        if self.show_individual_kernels:
            kernel_curves = VGroup()
            x_vals = np.linspace(-5, 5, 100)
            
            for i, xi in enumerate(data[:5]):  # Show first 5 kernels
                if self.kernel_type == "gaussian":
                    kernel_vals = stats.norm.pdf(x_vals, xi, self.bandwidth)
                
                kernel_curve = axes.plot_line_graph(
                    x_values=x_vals,
                    y_values=kernel_vals / len(data),  # Scale by 1/n
                    line_color=GRAY,
                    stroke_width=1,
                    stroke_opacity=0.5
                )
                kernel_curves.add(kernel_curve)
            
            kernel_label = Text(f"Individual kernels (h={self.bandwidth})", 
                              font_size=16, color=GRAY)
            kernel_label.to_corner(UR)
            
            self.play(Create(kernel_curves), Write(kernel_label))
        
        # Calculate and plot KDE
        x_vals = np.linspace(-5, 5, 200)
        kde_vals = np.zeros_like(x_vals)
        
        for xi in data:
            if self.kernel_type == "gaussian":
                kde_vals += stats.norm.pdf(x_vals, xi, self.bandwidth)
        
        kde_vals /= len(data)
        
        kde_curve = axes.plot_line_graph(
            x_values=x_vals,
            y_values=kde_vals,
            line_color=RED,
            stroke_width=3
        )
        
        kde_label = Text("KDE", font_size=20, color=RED)
        kde_label.next_to(kde_curve, UP)
        
        self.play(Create(kde_curve), Write(kde_label))
        
        # Show effect of bandwidth
        bandwidth_text = Text("Bandwidth effect:", font_size=20)
        bandwidth_text.to_edge(LEFT).shift(DOWN * 2)
        self.play(Write(bandwidth_text))
        
        # Animate different bandwidths
        bandwidths = [0.2, 0.5, 1.0, 2.0]
        colors = [PURPLE, RED, ORANGE, GREEN]
        
        bandwidth_curves = VGroup()
        for h, color in zip(bandwidths, colors):
            kde_h = np.zeros_like(x_vals)
            for xi in data:
                kde_h += stats.norm.pdf(x_vals, xi, h)
            kde_h /= len(data)
            
            curve = axes.plot_line_graph(
                x_values=x_vals,
                y_values=kde_h,
                line_color=color,
                stroke_width=2 if h != self.bandwidth else 3
            )
            
            label = Text(f"h = {h}", font_size=16, color=color)
            bandwidth_curves.add(VGroup(curve, label))
        
        # Arrange labels
        labels = VGroup(*[bc[1] for bc in bandwidth_curves])
        labels.arrange(DOWN, buff=0.2)
        labels.next_to(bandwidth_text, DOWN)
        
        # Transform between bandwidths
        current_curve = kde_curve
        for i, (curve, label) in enumerate(bandwidth_curves):
            if i == 0:
                self.play(
                    Transform(current_curve, curve),
                    Write(label)
                )
            else:
                self.play(
                    Transform(current_curve, curve),
                    Write(label),
                    run_time=0.8
                )
            self.wait(0.5)
        
        self.wait(2)


class BootstrapConfidenceIntervals(Scene):
    def __init__(self, sample_size=30, n_bootstrap=1000, 
                 statistic="mean", show_distribution=True, **kwargs):
        self.sample_size = sample_size
        self.n_bootstrap = n_bootstrap
        self.statistic = statistic
        self.show_distribution = show_distribution
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Bootstrap Confidence Intervals", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate original sample
        np.random.seed(42)
        original_data = np.random.exponential(2, self.sample_size)
        
        # Display original data
        data_text = VGroup(
            Text(f"Original sample (n={self.sample_size}):", font_size=20),
            Text(f"Sample {self.statistic}: {np.mean(original_data):.3f}", font_size=18)
        )
        data_text.arrange(DOWN, buff=0.2)
        data_text.to_edge(LEFT).shift(UP)
        
        self.play(Write(data_text))
        
        # Create histogram of original data
        hist_axes = Axes(
            x_range=[0, max(original_data) * 1.2, 1],
            y_range=[0, 0.3, 0.1],
            x_length=5,
            y_length=3,
            axis_config={"include_numbers": True}
        )
        hist_axes.to_edge(LEFT).shift(DOWN * 0.5)
        
        self.play(Create(hist_axes))
        
        # Plot histogram
        hist_vals, bins = np.histogram(original_data, bins=10, density=True)
        bars = VGroup()
        
        for i in range(len(hist_vals)):
            bar_height = hist_vals[i]
            bar_width = bins[i+1] - bins[i]
            bar = Rectangle(
                width=bar_width * hist_axes.x_length / (hist_axes.x_range[1] - hist_axes.x_range[0]),
                height=bar_height * hist_axes.y_length / hist_axes.y_range[1],
                stroke_width=0,
                fill_color=BLUE,
                fill_opacity=0.5
            )
            bar.move_to(
                hist_axes.coords_to_point((bins[i] + bins[i+1])/2, bar_height/2)
            )
            bars.add(bar)
        
        self.play(Create(bars))
        
        # Bootstrap process
        bootstrap_text = VGroup(
            Text("Bootstrap Process:", font_size=24, color=YELLOW),
            Text("1. Resample with replacement", font_size=16),
            Text(f"2. Calculate {self.statistic}", font_size=16),
            Text(f"3. Repeat {self.n_bootstrap} times", font_size=16)
        )
        bootstrap_text.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        bootstrap_text.to_edge(RIGHT).shift(UP)
        
        self.play(Write(bootstrap_text))
        
        # Perform bootstrap
        bootstrap_stats = []
        
        # Animate first few bootstrap samples
        for i in range(min(5, self.n_bootstrap)):
            # Resample
            resample = np.random.choice(original_data, 
                                      size=self.sample_size, 
                                      replace=True)
            
            if self.statistic == "mean":
                stat = np.mean(resample)
            elif self.statistic == "median":
                stat = np.median(resample)
            
            bootstrap_stats.append(stat)
            
            # Show resampling animation
            sample_dots = VGroup()
            for j in range(min(10, self.sample_size)):
                dot = Dot(
                    hist_axes.coords_to_point(resample[j], 0.02),
                    color=YELLOW,
                    radius=0.03
                )
                sample_dots.add(dot)
            
            stat_text = Text(f"Bootstrap {i+1}: {stat:.3f}", 
                           font_size=16, color=YELLOW)
            stat_text.next_to(bootstrap_text, DOWN).shift(DOWN * 0.5 * i)
            
            self.play(
                Create(sample_dots),
                Write(stat_text),
                run_time=0.5
            )
            self.play(
                FadeOut(sample_dots),
                run_time=0.3
            )
        
        # Complete remaining bootstrap samples
        remaining_text = Text(f"Computing remaining {self.n_bootstrap - 5} samples...", 
                            font_size=16)
        remaining_text.next_to(bootstrap_text, DOWN).shift(DOWN * 3)
        self.play(Write(remaining_text))
        
        for i in range(5, self.n_bootstrap):
            resample = np.random.choice(original_data, 
                                      size=self.sample_size, 
                                      replace=True)
            if self.statistic == "mean":
                stat = np.mean(resample)
            elif self.statistic == "median":
                stat = np.median(resample)
            bootstrap_stats.append(stat)
        
        self.play(FadeOut(remaining_text))
        
        # Show bootstrap distribution
        if self.show_distribution:
            boot_axes = Axes(
                x_range=[min(bootstrap_stats) * 0.9, 
                        max(bootstrap_stats) * 1.1, 
                        (max(bootstrap_stats) - min(bootstrap_stats)) / 5],
                y_range=[0, 0.5, 0.1],
                x_length=6,
                y_length=4,
                axis_config={"include_numbers": True, 
                           "decimal_number_config": {"num_decimal_places": 2}}
            )
            boot_axes.to_edge(DOWN).shift(RIGHT * 2)
            boot_label = Text(f"Bootstrap Distribution of {self.statistic.capitalize()}", 
                            font_size=20)
            boot_label.next_to(boot_axes, UP)
            
            self.play(Create(boot_axes), Write(boot_label))
            
            # Plot bootstrap distribution
            boot_hist_vals, boot_bins = np.histogram(bootstrap_stats, 
                                                    bins=30, density=True)
            boot_bars = VGroup()
            
            for i in range(len(boot_hist_vals)):
                bar_height = boot_hist_vals[i]
                bar_width = boot_bins[i+1] - boot_bins[i]
                bar = Rectangle(
                    width=bar_width * boot_axes.x_length / 
                          (boot_axes.x_range[1] - boot_axes.x_range[0]),
                    height=bar_height * boot_axes.y_length / boot_axes.y_range[1],
                    stroke_width=0,
                    fill_color=GREEN,
                    fill_opacity=0.5
                )
                bar.move_to(
                    boot_axes.coords_to_point(
                        (boot_bins[i] + boot_bins[i+1])/2, 
                        bar_height/2
                    )
                )
                boot_bars.add(bar)
            
            self.play(Create(boot_bars))
            
            # Calculate and show confidence interval
            ci_lower = np.percentile(bootstrap_stats, 2.5)
            ci_upper = np.percentile(bootstrap_stats, 97.5)
            
            # Mark CI on distribution
            ci_lower_line = DashedLine(
                boot_axes.coords_to_point(ci_lower, 0),
                boot_axes.coords_to_point(ci_lower, 0.4),
                color=RED,
                stroke_width=2
            )
            ci_upper_line = DashedLine(
                boot_axes.coords_to_point(ci_upper, 0),
                boot_axes.coords_to_point(ci_upper, 0.4),
                color=RED,
                stroke_width=2
            )
            
            self.play(Create(ci_lower_line), Create(ci_upper_line))
            
            # CI text
            ci_text = Text(
                f"95% Bootstrap CI: [{ci_lower:.3f}, {ci_upper:.3f}]",
                font_size=22,
                color=RED
            )
            ci_text.to_edge(DOWN)
            
            self.play(Write(ci_text))
        
        self.wait(2)