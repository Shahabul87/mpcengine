from manim import *
import numpy as np


class FourierSeriesSquareWave(Scene):
    def __init__(self, num_terms=5, frequency=1, amplitude=1, duration=8, show_components=True, **kwargs):
        self.num_terms = num_terms
        self.frequency = frequency
        self.amplitude = amplitude
        self.duration = duration
        self.show_components = show_components
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-PI, PI, PI/2],
            y_range=[-2, 2, 0.5],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [-PI, -PI/2, 0, PI/2, PI]},
            tips=False
        )
        
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Fourier series approximation for square wave
        def fourier_square_wave(x, n_terms):
            result = np.zeros_like(x)
            for n in range(1, n_terms + 1, 2):
                result += (4 / (n * PI)) * np.sin(n * self.frequency * x)
            return self.amplitude * result
        
        # Target square wave
        def square_wave(x):
            return self.amplitude * np.sign(np.sin(self.frequency * x))
        
        # Create graphs
        target_graph = axes.plot(square_wave, color=RED, discontinuities=[-PI, 0, PI], dt=0.01)
        
        # Animate building up the series
        self.play(Create(axes), Create(labels))
        
        # Show target function
        target_label = Text("Target: Square Wave", color=RED).to_corner(UR)
        self.play(Create(target_graph), Write(target_label))
        
        # Build up Fourier series term by term
        fourier_graphs = []
        component_graphs = []
        
        for n_terms in range(1, self.num_terms + 1, 2):
            # Current approximation
            current_func = lambda x: fourier_square_wave(x, n_terms)
            current_graph = axes.plot(current_func, color=YELLOW)
            
            # Individual component (if showing components)
            if self.show_components and n_terms <= 5:
                component_func = lambda x, n=n_terms: (4 / (n * PI)) * np.sin(n * self.frequency * x)
                component_graph = axes.plot(component_func, color=GREEN, stroke_width=2)
                component_graphs.append(component_graph)
                
                # Show the component briefly
                self.play(Create(component_graph), run_time=0.5)
                self.wait(0.5)
                self.play(FadeOut(component_graph), run_time=0.3)
            
            # Update the approximation
            if fourier_graphs:
                self.play(Transform(fourier_graphs[-1], current_graph))
            else:
                fourier_graphs.append(current_graph)
                self.play(Create(current_graph))
            
            # Update label
            series_label = MathTex(f"n = {n_terms} \\text{{ terms}}", color=YELLOW).next_to(target_label, DOWN)
            if n_terms > 1:
                self.play(Transform(prev_label, series_label))
            else:
                self.play(Write(series_label))
            prev_label = series_label
            
            self.wait(0.5)
        
        self.wait(2)


class FourierSeriesSawtoothWave(Scene):
    def __init__(self, num_terms=8, frequency=1, amplitude=1, duration=8, **kwargs):
        self.num_terms = num_terms
        self.frequency = frequency
        self.amplitude = amplitude
        self.duration = duration
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-PI, PI, PI/2],
            y_range=[-2, 2, 0.5],
            axis_config={"color": BLUE},
            tips=False
        )
        
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Fourier series for sawtooth wave
        def fourier_sawtooth(x, n_terms):
            result = np.zeros_like(x)
            for n in range(1, n_terms + 1):
                result += (2 / (n * PI)) * (-1)**(n+1) * np.sin(n * self.frequency * x)
            return self.amplitude * result
        
        # Target sawtooth wave
        def sawtooth_wave(x):
            return self.amplitude * (2 * (x / (2 * PI) - np.floor(x / (2 * PI) + 0.5)))
        
        # Animate
        self.play(Create(axes), Create(labels))
        
        # Show target
        target_graph = axes.plot(sawtooth_wave, color=RED, x_range=[-PI, PI])
        target_label = Text("Target: Sawtooth Wave", color=RED).to_corner(UR)
        self.play(Create(target_graph), Write(target_label))
        
        # Build series progressively
        for n_terms in range(1, self.num_terms + 1):
            current_func = lambda x: fourier_sawtooth(x, n_terms)
            current_graph = axes.plot(current_func, color=YELLOW)
            
            if n_terms == 1:
                fourier_graph = current_graph
                self.play(Create(fourier_graph))
            else:
                self.play(Transform(fourier_graph, current_graph))
            
            # Update term count
            terms_label = MathTex(f"n = {n_terms}", color=YELLOW).next_to(target_label, DOWN)
            if n_terms > 1:
                self.play(Transform(prev_terms, terms_label))
            else:
                self.play(Write(terms_label))
            prev_terms = terms_label
            
            self.wait(0.3)
        
        self.wait(2)


class FourierTransformVisualization(Scene):
    def __init__(self, signal_type="sine", frequency=2, show_phase=True, show_magnitude=True, **kwargs):
        self.signal_type = signal_type
        self.frequency = frequency
        self.show_phase = show_phase
        self.show_magnitude = show_magnitude
        super().__init__(**kwargs)
    
    def construct(self):
        # Create time domain axes
        time_axes = Axes(
            x_range=[0, 4, 1],
            y_range=[-2, 2, 1],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [0, 1, 2, 3, 4]},
        ).scale(0.7).to_corner(UL)
        
        time_labels = time_axes.get_axis_labels(x_label="t", y_label="f(t)")
        
        # Create frequency domain axes
        freq_axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 2, 0.5],
            axis_config={"color": GREEN},
            x_axis_config={"numbers_to_include": [0, 2, 4, 6, 8, 10]},
        ).scale(0.7).to_corner(UR)
        
        freq_labels = freq_axes.get_axis_labels(x_label="f", y_label="|F(f)|")
        
        # Define signal functions
        if self.signal_type == "sine":
            time_func = lambda t: np.sin(2 * PI * self.frequency * t)
            freq_spikes = [(self.frequency, 1)]
        elif self.signal_type == "cosine":
            time_func = lambda t: np.cos(2 * PI * self.frequency * t)
            freq_spikes = [(self.frequency, 1)]
        elif self.signal_type == "square":
            time_func = lambda t: np.sign(np.sin(2 * PI * self.frequency * t))
            # Approximate with first few harmonics
            freq_spikes = [(self.frequency * (2*n-1), 4/(PI*(2*n-1))) for n in range(1, 4)]
        elif self.signal_type == "pulse":
            time_func = lambda t: np.where((t % (1/self.frequency)) < 0.1/self.frequency, 1, 0)
            # Sinc function envelope
            freq_spikes = [(f, abs(np.sinc(f * 0.1/self.frequency))) for f in range(0, 10, 1)]
        
        # Create time domain plot
        time_graph = time_axes.plot(time_func, color=YELLOW, x_range=[0, 4])
        
        # Create frequency domain representation
        freq_graphs = []
        for freq, magnitude in freq_spikes:
            if freq <= 10:  # Within our frequency range
                line = Line(
                    freq_axes.c2p(freq, 0),
                    freq_axes.c2p(freq, magnitude),
                    color=RED,
                    stroke_width=4
                )
                freq_graphs.append(line)
        
        # Animate
        self.play(Create(time_axes), Create(time_labels))
        self.play(Create(freq_axes), Create(freq_labels))
        
        # Show signal title
        signal_title = Text(f"Signal: {self.signal_type.title()} Wave", color=YELLOW).to_corner(DL)
        transform_title = Text("Fourier Transform", color=RED).to_corner(DR)
        
        self.play(Write(signal_title))
        self.play(Create(time_graph))
        
        self.wait(1)
        
        self.play(Write(transform_title))
        for freq_graph in freq_graphs:
            self.play(Create(freq_graph), run_time=0.5)
        
        # Add arrow showing transformation
        arrow = Arrow(
            time_axes.get_corner(DR) + RIGHT * 0.5,
            freq_axes.get_corner(DL) + LEFT * 0.5,
            color=WHITE
        )
        arrow_label = Text("FFT", color=WHITE).next_to(arrow, UP)
        
        self.play(Create(arrow), Write(arrow_label))
        self.wait(2)


class FourierEpicycles(Scene):
    def __init__(self, num_circles=5, speed=1, trace_length=100, **kwargs):
        self.num_circles = num_circles
        self.speed = speed
        self.trace_length = trace_length
        super().__init__(**kwargs)
    
    def construct(self):
        # Set up for square wave epicycles
        coefficients = []
        for n in range(1, self.num_circles + 1, 2):
            magnitude = 4 / (n * PI)
            frequency = n
            phase = 0
            coefficients.append((magnitude, frequency, phase))
        
        # Create center point
        center = ORIGIN
        
        # Animation objects
        circles = []
        radius_lines = []
        dots = []
        traced_path = []
        
        # Time tracker
        time_tracker = ValueTracker(0)
        
        def update_epicycles(mob):
            t = time_tracker.get_value() * self.speed
            current_center = center
            
            # Clear previous objects
            for circle in circles:
                circle.clear_updaters()
            for line in radius_lines:
                line.clear_updaters()
            for dot in dots:
                dot.clear_updaters()
            
            circles.clear()
            radius_lines.clear()
            dots.clear()
            
            # Build epicycles
            for i, (magnitude, frequency, phase) in enumerate(coefficients):
                # Create circle
                circle = Circle(radius=magnitude, color=BLUE, stroke_width=1)
                circle.move_to(current_center)
                circles.append(circle)
                
                # Calculate next center
                angle = frequency * t + phase
                next_center = current_center + magnitude * np.array([np.cos(angle), np.sin(angle), 0])
                
                # Create radius line
                radius_line = Line(current_center, next_center, color=WHITE, stroke_width=2)
                radius_lines.append(radius_line)
                
                # Create dot at end of radius
                dot = Dot(next_center, color=YELLOW, radius=0.05)
                dots.append(dot)
                
                current_center = next_center
            
            # Add final drawing point
            final_dot = Dot(current_center, color=RED, radius=0.08)
            dots.append(final_dot)
            
            # Update traced path
            traced_path.append(current_center)
            if len(traced_path) > self.trace_length:
                traced_path.pop(0)
        
        # Create updater group
        epicycle_group = VGroup()
        epicycle_group.add_updater(update_epicycles)
        self.add(epicycle_group)
        
        # Create traced curve
        def get_traced_curve():
            if len(traced_path) < 2:
                return VMobject()
            points = np.array(traced_path)
            curve = VMobject()
            curve.set_points_smoothly(points)
            curve.set_color(RED)
            curve.set_stroke_width(3)
            return curve
        
        traced_curve = always_redraw(get_traced_curve)
        self.add(traced_curve)
        
        # Animate
        self.play(time_tracker.animate.set_value(4 * PI), run_time=8, rate_func=linear)
        self.wait(1)


class InteractiveFourierSynthesis(Scene):
    def __init__(self, fundamental_freq=1, harmonics=[1, 3, 5, 7], amplitudes=[1, 0.33, 0.2, 0.14], **kwargs):
        self.fundamental_freq = fundamental_freq
        self.harmonics = harmonics
        self.amplitudes = amplitudes
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[0, 4*PI, PI],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
            tips=False
        ).scale(0.8)
        
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Create individual harmonic functions
        def harmonic_func(x, harmonic, amplitude):
            return amplitude * np.sin(harmonic * self.fundamental_freq * x)
        
        def combined_func(x):
            result = np.zeros_like(x)
            for h, a in zip(self.harmonics, self.amplitudes):
                result += harmonic_func(x, h, a)
            return result
        
        # Show axes
        self.play(Create(axes), Create(labels))
        
        # Show individual harmonics first
        harmonic_graphs = []
        colors = [RED, GREEN, BLUE, PURPLE, ORANGE]
        
        for i, (harmonic, amplitude) in enumerate(zip(self.harmonics, self.amplitudes)):
            color = colors[i % len(colors)]
            func = lambda x, h=harmonic, a=amplitude: harmonic_func(x, h, a)
            graph = axes.plot(func, color=color, stroke_width=2)
            harmonic_graphs.append(graph)
            
            # Label
            label = MathTex(f"{amplitude:.2f}\\sin({harmonic}x)", color=color).to_corner(UR).shift(DOWN * i * 0.5)
            self.play(Create(graph), Write(label), run_time=0.8)
            self.wait(0.3)
        
        self.wait(1)
        
        # Show combined result
        combined_graph = axes.plot(combined_func, color=YELLOW, stroke_width=4)
        combined_label = Text("Combined Signal", color=YELLOW).to_corner(DL)
        
        self.play(Create(combined_graph), Write(combined_label))
        
        # Fade out individual harmonics to highlight the sum
        self.play(*[FadeOut(graph) for graph in harmonic_graphs], run_time=2)
        
        self.wait(2)


class FourierTransformPairs(Scene):
    def __init__(self, transform_type="gaussian", **kwargs):
        self.transform_type = transform_type
        super().__init__(**kwargs)
    
    def construct(self):
        # Create split screen
        time_axes = Axes(
            x_range=[-5, 5, 2],
            y_range=[0, 2, 0.5],
            axis_config={"color": BLUE},
        ).scale(0.6).to_corner(UL)
        
        freq_axes = Axes(
            x_range=[-5, 5, 2],
            y_range=[0, 2, 0.5],
            axis_config={"color": GREEN},
        ).scale(0.6).to_corner(UR)
        
        time_labels = time_axes.get_axis_labels(x_label="t", y_label="f(t)")
        freq_labels = freq_axes.get_axis_labels(x_label="ω", y_label="|F(ω)|")
        
        # Define transform pairs
        if self.transform_type == "gaussian":
            time_func = lambda t: np.exp(-t**2)
            freq_func = lambda w: np.sqrt(PI) * np.exp(-w**2/4)
            title = "Gaussian ↔ Gaussian"
        elif self.transform_type == "rect":
            time_func = lambda t: np.where(np.abs(t) <= 1, 1, 0)
            freq_func = lambda w: 2 * np.sinc(w/PI)
            title = "Rectangle ↔ Sinc"
        elif self.transform_type == "delta":
            time_func = lambda t: np.where(np.abs(t) < 0.1, 10, 0)
            freq_func = lambda w: np.ones_like(w)
            title = "Delta ↔ Constant"
        
        # Create graphs
        time_graph = time_axes.plot(time_func, color=YELLOW)
        freq_graph = freq_axes.plot(freq_func, color=RED)
        
        # Animate
        self.play(Create(time_axes), Create(time_labels))
        self.play(Create(freq_axes), Create(freq_labels))
        
        # Title
        main_title = Text(title, color=WHITE).to_edge(UP)
        self.play(Write(main_title))
        
        # Show time domain
        time_title = Text("Time Domain", color=YELLOW).next_to(time_axes, DOWN)
        self.play(Create(time_graph), Write(time_title))
        
        # Show frequency domain
        freq_title = Text("Frequency Domain", color=RED).next_to(freq_axes, DOWN)
        self.play(Create(freq_graph), Write(freq_title))
        
        # Add bidirectional arrow
        arrow = DoubleArrow(
            time_axes.get_right() + RIGHT * 0.3,
            freq_axes.get_left() + LEFT * 0.3,
            color=WHITE
        )
        
        self.play(Create(arrow))
        self.wait(2)