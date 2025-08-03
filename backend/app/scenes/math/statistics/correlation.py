from manim import *
import numpy as np
from scipy import stats
from sklearn.linear_model import LinearRegression


class CorrelationAndRegression(Scene):
    def __init__(self, correlation_strength=0.8, n_points=50, 
                 show_residuals=True, show_r_squared=True, **kwargs):
        self.correlation_strength = correlation_strength
        self.n_points = n_points
        self.show_residuals = show_residuals
        self.show_r_squared = show_r_squared
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Correlation and Linear Regression", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate correlated data
        np.random.seed(42)
        mean = [0, 0]
        cov = [[1, self.correlation_strength], 
               [self.correlation_strength, 1]]
        x, y = np.random.multivariate_normal(mean, cov, self.n_points).T
        
        # Create axes
        axes = Axes(
            x_range=[min(x) - 1, max(x) + 1, 1],
            y_range=[min(y) - 1, max(y) + 1, 1],
            x_length=8,
            y_length=6,
            axis_config={"include_numbers": True}
        )
        axes_labels = axes.get_axis_labels(x_label="X", y_label="Y")
        
        self.play(Create(axes), Write(axes_labels))
        
        # Plot scatter points
        dots = VGroup()
        for xi, yi in zip(x, y):
            dot = Dot(axes.coords_to_point(xi, yi), color=BLUE, radius=0.05)
            dots.add(dot)
        
        self.play(Create(dots))
        
        # Calculate and display correlation
        r = np.corrcoef(x, y)[0, 1]
        corr_text = Text(f"r = {r:.3f}", font_size=30, color=YELLOW)
        corr_text.to_corner(UR)
        self.play(Write(corr_text))
        
        # Fit linear regression
        X_reshape = x.reshape(-1, 1)
        reg = LinearRegression().fit(X_reshape, y)
        slope = reg.coef_[0]
        intercept = reg.intercept_
        
        # Create regression line
        x_line = np.array([min(x) - 0.5, max(x) + 0.5])
        y_line = slope * x_line + intercept
        
        regression_line = axes.plot_line_graph(
            x_values=x_line,
            y_values=y_line,
            line_color=RED,
            stroke_width=3
        )
        
        # Regression equation
        reg_eq = MathTex(
            f"\\hat{{y}} = {slope:.2f}x + {intercept:.2f}",
            font_size=24,
            color=RED
        )
        reg_eq.next_to(corr_text, DOWN)
        
        self.play(Create(regression_line), Write(reg_eq))
        
        # Show residuals
        if self.show_residuals:
            residuals = VGroup()
            y_pred = reg.predict(X_reshape)
            
            for xi, yi, yi_pred in zip(x, y, y_pred):
                residual_line = DashedLine(
                    axes.coords_to_point(xi, yi),
                    axes.coords_to_point(xi, yi_pred),
                    color=GREEN,
                    stroke_width=1
                )
                residuals.add(residual_line)
            
            residual_label = Text("Residuals", font_size=20, color=GREEN)
            residual_label.to_edge(LEFT)
            
            self.play(Create(residuals), Write(residual_label))
            
            # Calculate and show SSE
            sse = np.sum((y - y_pred) ** 2)
            sse_text = Text(f"SSE = {sse:.2f}", font_size=20)
            sse_text.next_to(residual_label, DOWN)
            self.play(Write(sse_text))
        
        # Show R-squared
        if self.show_r_squared:
            r_squared = r ** 2
            r2_text = Text(f"R² = {r_squared:.3f}", font_size=24, color=ORANGE)
            r2_text.next_to(reg_eq, DOWN)
            
            interpretation = Text(
                f"{r_squared*100:.1f}% of variance explained",
                font_size=18,
                color=ORANGE
            )
            interpretation.next_to(r2_text, DOWN)
            
            self.play(Write(r2_text), Write(interpretation))
        
        self.wait(2)


class MultipleRegression(Scene):
    def __init__(self, n_features=3, n_samples=100, 
                 show_3d=True, show_coefficients=True, **kwargs):
        self.n_features = n_features
        self.n_samples = n_samples
        self.show_3d = show_3d
        self.show_coefficients = show_coefficients
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Multiple Linear Regression", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate synthetic data
        np.random.seed(42)
        X = np.random.randn(self.n_samples, self.n_features)
        true_coef = np.array([2, -1.5, 0.5])[:self.n_features]
        y = X.dot(true_coef) + np.random.randn(self.n_samples) * 0.5
        
        # Fit model
        reg = LinearRegression().fit(X, y)
        
        # Display equation
        equation_parts = ["\\hat{y} = "]
        equation_parts.append(f"{reg.intercept_:.2f}")
        
        for i, coef in enumerate(reg.coef_):
            sign = "+" if coef >= 0 else ""
            equation_parts.append(f"{sign}{coef:.2f}x_{i+1}")
        
        equation = MathTex("".join(equation_parts), font_size=30)
        equation.next_to(title, DOWN)
        self.play(Write(equation))
        
        if self.show_3d and self.n_features == 2:
            # Create 3D visualization for 2 features
            axes = ThreeDAxes(
                x_range=[-3, 3, 1],
                y_range=[-3, 3, 1],
                z_range=[min(y) - 1, max(y) + 1, 2],
                x_length=6,
                y_length=6,
                z_length=4
            )
            axes.shift(DOWN * 0.5)
            
            self.play(Create(axes))
            
            # Plot data points
            points = VGroup()
            for i in range(min(50, self.n_samples)):  # Limit points for performance
                point = Dot3D(
                    axes.coords_to_point(X[i, 0], X[i, 1], y[i]),
                    color=BLUE,
                    radius=0.05
                )
                points.add(point)
            
            self.play(Create(points))
            
            # Create regression plane
            x1_range = np.linspace(-3, 3, 10)
            x2_range = np.linspace(-3, 3, 10)
            X1, X2 = np.meshgrid(x1_range, x2_range)
            Z = reg.intercept_ + reg.coef_[0] * X1 + reg.coef_[1] * X2
            
            surface = Surface(
                lambda u, v: axes.coords_to_point(u, v, 
                    reg.intercept_ + reg.coef_[0] * u + reg.coef_[1] * v),
                u_range=[-3, 3],
                v_range=[-3, 3],
                fill_opacity=0.3,
                checkerboard_colors=[RED, RED]
            )
            
            self.play(Create(surface))
            
            # Rotate for better view
            self.play(
                axes.animate.rotate(30 * DEGREES, axis=UP),
                points.animate.rotate(30 * DEGREES, axis=UP),
                surface.animate.rotate(30 * DEGREES, axis=UP)
            )
        
        # Show coefficient significance
        if self.show_coefficients:
            # Create coefficient table
            coef_data = [["Feature", "Coefficient", "Std Error", "t-stat"]]
            
            # Calculate standard errors (simplified)
            residuals = y - reg.predict(X)
            mse = np.mean(residuals ** 2)
            var_coef = mse * np.linalg.inv(X.T.dot(X)).diagonal()
            std_errors = np.sqrt(var_coef)
            t_stats = reg.coef_ / std_errors
            
            for i in range(self.n_features):
                coef_data.append([
                    f"X{i+1}",
                    f"{reg.coef_[i]:.3f}",
                    f"{std_errors[i]:.3f}",
                    f"{t_stats[i]:.2f}"
                ])
            
            coef_table = Table(
                coef_data[1:],
                col_labels=[Text(label, font_size=16) for label in coef_data[0]],
                include_outer_lines=True
            )
            coef_table.scale(0.6)
            coef_table.to_edge(DOWN)
            
            self.play(Create(coef_table))
            
            # Highlight significant coefficients
            for i in range(self.n_features):
                if abs(t_stats[i]) > 2:  # Approximate significance
                    self.play(
                        coef_table.get_cell((i + 1, 2)).animate.set_color(GREEN)
                    )
        
        # Model diagnostics
        r2 = reg.score(X, y)
        adj_r2 = 1 - (1 - r2) * (self.n_samples - 1) / (self.n_samples - self.n_features - 1)
        
        diagnostics = VGroup(
            Text(f"R² = {r2:.3f}", font_size=20),
            Text(f"Adjusted R² = {adj_r2:.3f}", font_size=20),
            Text(f"n = {self.n_samples}, p = {self.n_features}", font_size=20)
        )
        diagnostics.arrange(DOWN, buff=0.2)
        diagnostics.to_corner(DL)
        
        self.play(Write(diagnostics))
        
        self.wait(2)


class CovarianceMatrix(Scene):
    def __init__(self, n_variables=3, show_eigenvalues=True, 
                 show_correlation=True, **kwargs):
        self.n_variables = n_variables
        self.show_eigenvalues = show_eigenvalues
        self.show_correlation = show_correlation
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Covariance and Correlation Matrices", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate multivariate data
        np.random.seed(42)
        mean = np.zeros(self.n_variables)
        
        # Create positive definite covariance matrix
        A = np.random.randn(self.n_variables, self.n_variables)
        cov = A.dot(A.T)
        
        # Generate data
        data = np.random.multivariate_normal(mean, cov, 1000)
        
        # Calculate sample covariance
        sample_cov = np.cov(data.T)
        
        # Display covariance matrix
        cov_matrix = Matrix(
            [[f"{val:.2f}" for val in row] for row in sample_cov],
            bracket_h_buff=0.1,
            bracket_v_buff=0.1
        )
        cov_matrix.scale(0.8)
        cov_matrix.shift(LEFT * 3)
        
        cov_label = Text("Covariance Matrix", font_size=24)
        cov_label.next_to(cov_matrix, UP)
        
        self.play(Write(cov_label), Create(cov_matrix))
        
        # Calculate and display correlation matrix
        if self.show_correlation:
            corr_matrix_data = np.corrcoef(data.T)
            
            corr_matrix = Matrix(
                [[f"{val:.2f}" for val in row] for row in corr_matrix_data],
                bracket_h_buff=0.1,
                bracket_v_buff=0.1
            )
            corr_matrix.scale(0.8)
            corr_matrix.shift(RIGHT * 3)
            
            corr_label = Text("Correlation Matrix", font_size=24)
            corr_label.next_to(corr_matrix, UP)
            
            self.play(Write(corr_label), Create(corr_matrix))
            
            # Highlight diagonal elements (always 1 for correlation)
            for i in range(self.n_variables):
                self.play(
                    corr_matrix.get_entries()[i * self.n_variables + i].animate.set_color(YELLOW)
                )
        
        # Show eigenvalue decomposition
        if self.show_eigenvalues:
            eigenvalues, eigenvectors = np.linalg.eig(sample_cov)
            
            # Sort by eigenvalue magnitude
            idx = eigenvalues.argsort()[::-1]
            eigenvalues = eigenvalues[idx]
            eigenvectors = eigenvectors[:, idx]
            
            eigen_text = Text("Eigenvalue Decomposition", font_size=24, color=GREEN)
            eigen_text.shift(DOWN * 2)
            self.play(Write(eigen_text))
            
            # Display eigenvalues
            eigen_info = VGroup()
            for i, (eval, evec) in enumerate(zip(eigenvalues, eigenvectors.T)):
                info = Text(
                    f"λ{i+1} = {eval:.3f} ({eval/sum(eigenvalues)*100:.1f}% variance)",
                    font_size=18
                )
                eigen_info.add(info)
            
            eigen_info.arrange(DOWN, buff=0.2)
            eigen_info.next_to(eigen_text, DOWN)
            
            self.play(Write(eigen_info))
            
            # Visualize principal components (2D projection if applicable)
            if self.n_variables >= 2:
                # Project data onto first two principal components
                pc_data = data.dot(eigenvectors[:, :2])
                
                # Create small axes for PC plot
                pc_axes = Axes(
                    x_range=[pc_data[:, 0].min(), pc_data[:, 0].max(), 1],
                    y_range=[pc_data[:, 1].min(), pc_data[:, 1].max(), 1],
                    x_length=4,
                    y_length=3,
                    axis_config={"include_numbers": False}
                )
                pc_axes.to_edge(DOWN).shift(RIGHT * 2)
                pc_labels = pc_axes.get_axis_labels(
                    x_label="PC1", 
                    y_label="PC2"
                )
                
                self.play(Create(pc_axes), Write(pc_labels))
                
                # Plot projected points (subset)
                pc_dots = VGroup()
                for i in range(100):  # Plot subset
                    dot = Dot(
                        pc_axes.coords_to_point(pc_data[i, 0], pc_data[i, 1]),
                        color=BLUE,
                        radius=0.03
                    )
                    pc_dots.add(dot)
                
                self.play(Create(pc_dots))
        
        self.wait(2)


class TimeSeries(Scene):
    def __init__(self, n_points=100, show_trend=True, 
                 show_seasonality=True, show_acf=True, **kwargs):
        self.n_points = n_points
        self.show_trend = show_trend
        self.show_seasonality = show_seasonality
        self.show_acf = show_acf
        super().__init__(**kwargs)
    
    def construct(self):
        title = Text("Time Series Analysis", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Generate time series data
        t = np.arange(self.n_points)
        
        # Components
        trend = 0.02 * t
        seasonal = 2 * np.sin(2 * np.pi * t / 12)  # Monthly seasonality
        noise = np.random.normal(0, 0.5, self.n_points)
        
        # Combine components
        if self.show_trend and self.show_seasonality:
            y = trend + seasonal + noise
            components_text = "Trend + Seasonality + Noise"
        elif self.show_trend:
            y = trend + noise
            components_text = "Trend + Noise"
        elif self.show_seasonality:
            y = seasonal + noise
            components_text = "Seasonality + Noise"
        else:
            y = noise
            components_text = "White Noise"
        
        # Create main plot
        axes = Axes(
            x_range=[0, self.n_points, 20],
            y_range=[min(y) - 1, max(y) + 1, 2],
            x_length=10,
            y_length=4,
            axis_config={"include_numbers": True}
        )
        axes_labels = axes.get_axis_labels(x_label="Time", y_label="Value")
        axes.shift(UP * 0.5)
        
        self.play(Create(axes), Write(axes_labels))
        
        # Plot time series
        ts_graph = axes.plot_line_graph(
            x_values=t,
            y_values=y,
            line_color=BLUE,
            stroke_width=2
        )
        
        comp_label = Text(components_text, font_size=20)
        comp_label.next_to(axes, UP)
        
        self.play(Create(ts_graph), Write(comp_label))
        
        # Show decomposition
        if self.show_trend and self.show_seasonality:
            # Trend line
            trend_line = axes.plot_line_graph(
                x_values=t,
                y_values=trend,
                line_color=RED,
                stroke_width=3
            )
            
            # Seasonal pattern (show one period)
            seasonal_axes = Axes(
                x_range=[0, 12, 2],
                y_range=[-2.5, 2.5, 1],
                x_length=4,
                y_length=2,
                axis_config={"include_numbers": True}
            )
            seasonal_axes.to_edge(DOWN).shift(LEFT * 3)
            seasonal_label = Text("Seasonal Component", font_size=16)
            seasonal_label.next_to(seasonal_axes, UP)
            
            seasonal_graph = seasonal_axes.plot_line_graph(
                x_values=np.arange(12),
                y_values=seasonal[:12],
                line_color=GREEN,
                stroke_width=2
            )
            
            self.play(
                Create(trend_line),
                Create(seasonal_axes),
                Write(seasonal_label),
                Create(seasonal_graph)
            )
        
        # Show ACF
        if self.show_acf:
            # Calculate autocorrelation
            acf_values = []
            for lag in range(20):
                if lag == 0:
                    acf_values.append(1.0)
                else:
                    acf = np.corrcoef(y[:-lag], y[lag:])[0, 1]
                    acf_values.append(acf)
            
            # Create ACF plot
            acf_axes = Axes(
                x_range=[0, 20, 5],
                y_range=[-1, 1, 0.5],
                x_length=4,
                y_length=3,
                axis_config={"include_numbers": True}
            )
            acf_axes.to_edge(DOWN).shift(RIGHT * 3)
            acf_label = Text("Autocorrelation Function", font_size=16)
            acf_label.next_to(acf_axes, UP)
            
            self.play(Create(acf_axes), Write(acf_label))
            
            # Plot ACF bars
            acf_bars = VGroup()
            for lag, acf_val in enumerate(acf_values):
                bar = Line(
                    acf_axes.coords_to_point(lag, 0),
                    acf_axes.coords_to_point(lag, acf_val),
                    color=ORANGE,
                    stroke_width=3
                )
                acf_bars.add(bar)
            
            # Significance bounds
            sig_level = 1.96 / np.sqrt(self.n_points)
            upper_bound = DashedLine(
                acf_axes.coords_to_point(0, sig_level),
                acf_axes.coords_to_point(20, sig_level),
                color=GRAY
            )
            lower_bound = DashedLine(
                acf_axes.coords_to_point(0, -sig_level),
                acf_axes.coords_to_point(20, -sig_level),
                color=GRAY
            )
            
            self.play(
                Create(acf_bars),
                Create(upper_bound),
                Create(lower_bound)
            )
        
        self.wait(2)