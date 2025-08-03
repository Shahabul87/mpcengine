from manim import *
import numpy as np


class InteractiveFourierSynthesis(Scene):
    def __init__(self, 
                 fundamental_freq=1,
                 harmonics=[1, 3, 5],
                 amplitudes=[1.0, 0.33, 0.2],
                 phases=[0, 0, 0],
                 show_components=True,
                 show_sum=True,
                 duration=8,
                 animation_speed=1,
                 **kwargs):
        self.fundamental_freq = fundamental_freq
        self.harmonics = harmonics
        self.amplitudes = amplitudes
        self.phases = phases
        self.show_components = show_components
        self.show_sum = show_sum
        self.duration = duration
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Create main axes for time domain
        main_axes = Axes(
            x_range=[0, 4*PI, PI/2],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [0, PI, 2*PI, 3*PI, 4*PI]},
            tips=False
        ).scale(0.7).to_edge(DOWN)
        
        main_labels = main_axes.get_axis_labels(x_label="t", y_label="f(t)")
        
        # Create frequency domain axes
        freq_axes = Axes(
            x_range=[0, max(self.harmonics) + 2, 1],
            y_range=[0, max(self.amplitudes) + 0.5, 0.5],
            axis_config={"color": GREEN},
            tips=False
        ).scale(0.5).to_corner(UR)
        
        freq_labels = freq_axes.get_axis_labels(x_label="f", y_label="|F(f)|")
        
        # Title
        title = Text("Interactive Fourier Synthesis", color=WHITE).to_edge(UP)
        
        # Component colors
        colors = [RED, GREEN, BLUE, YELLOW, PURPLE, ORANGE, PINK, CYAN]
        
        self.play(Create(main_axes), Create(main_labels), Create(freq_axes), 
                 Create(freq_labels), Write(title))
        
        # Create individual harmonic functions
        def harmonic_func(x, harmonic, amplitude, phase):
            return amplitude * np.sin(harmonic * self.fundamental_freq * x + phase * PI / 180)
        
        def combined_func(x):
            result = np.zeros_like(x)
            for h, a, p in zip(self.harmonics, self.amplitudes, self.phases):
                result += harmonic_func(x, h, a, p)
            return result
        
        # Show frequency spectrum
        freq_bars = VGroup()
        for i, (harmonic, amplitude) in enumerate(zip(self.harmonics, self.amplitudes)):
            if i < len(colors):
                color = colors[i]
                bar = Rectangle(
                    width=0.3,
                    height=amplitude,
                    fill_color=color,
                    fill_opacity=0.7,
                    stroke_color=color
                ).move_to(freq_axes.c2p(harmonic, amplitude/2))
                
                freq_bars.add(bar)
                
                # Add frequency label
                freq_label = MathTex(f"{harmonic}f_0", color=color, font_size=24).next_to(bar, DOWN, buff=0.1)
                freq_bars.add(freq_label)
        
        self.play(Create(freq_bars))
        
        # Create parameter display
        param_display = VGroup()
        param_bg = Rectangle(
            width=6, height=2.5,
            fill_color=BLACK, fill_opacity=0.8,
            stroke_color=WHITE, stroke_width=1
        ).to_corner(UL)
        param_display.add(param_bg)
        
        # Add parameter text
        param_title = Text("Parameters", color=WHITE, font_size=24).next_to(param_bg.get_top(), DOWN, buff=0.1)
        param_display.add(param_title)
        
        param_text = VGroup()
        for i, (h, a, p) in enumerate(zip(self.harmonics, self.amplitudes, self.phases)):
            if i < 4:  # Show first 4 harmonics to avoid overcrowding
                color = colors[i] if i < len(colors) else WHITE
                text = MathTex(f"H_{h}: A={a:.2f}, \\phi={p}°", color=color, font_size=20)
                text.next_to(param_title, DOWN, buff=0.3 + i*0.3)
                param_text.add(text)
        
        param_display.add(param_text)
        self.play(Create(param_display))
        
        # Show individual components if requested
        component_graphs = []
        component_labels = VGroup()
        
        if self.show_components:
            for i, (harmonic, amplitude, phase) in enumerate(zip(self.harmonics, self.amplitudes, self.phases)):
                if i < len(colors):
                    color = colors[i]
                    func = lambda x, h=harmonic, a=amplitude, p=phase: harmonic_func(x, h, a, p)
                    graph = main_axes.plot(func, color=color, stroke_width=2)
                    component_graphs.append(graph)
                    
                    # Add component label
                    label = MathTex(f"{amplitude:.2f}\\sin({harmonic}\\omega t + {phase}°)", 
                                  color=color, font_size=18)
                    label.to_edge(LEFT).shift(UP * (2 - i * 0.5))
                    component_labels.add(label)
            
            # Animate components one by one
            for graph, label in zip(component_graphs, component_labels):
                self.play(Create(graph), Write(label), run_time=0.8)
                self.wait(0.3)
        
        # Show combined result if requested
        if self.show_sum:
            combined_graph = main_axes.plot(combined_func, color=YELLOW, stroke_width=4)
            combined_label = Text("Combined Signal", color=YELLOW, font_size=20).to_edge(LEFT).shift(DOWN * 2)
            
            self.play(Create(combined_graph), Write(combined_label), run_time=1.5)
            
            # Highlight the combined result
            if self.show_components:
                self.play(*[FadeOut(graph, scale=0.8) for graph in component_graphs], 
                         FadeOut(component_labels), run_time=1.5)
        
        # Add educational annotations
        if len(self.harmonics) > 1:
            if 3 in self.harmonics and 5 in self.harmonics:
                annotation = Text("Building a Square Wave", color=YELLOW, font_size=18).next_to(main_axes, DOWN)
                self.play(Write(annotation))
            elif all(h % 2 == 1 for h in self.harmonics):
                annotation = Text("Odd Harmonics Only", color=YELLOW, font_size=18).next_to(main_axes, DOWN)
                self.play(Write(annotation))
            else:
                annotation = Text(f"Custom Harmonic Series ({len(self.harmonics)} terms)", 
                                color=YELLOW, font_size=18).next_to(main_axes, DOWN)
                self.play(Write(annotation))
        
        self.wait(2)


class InteractiveFourierEpicycles(Scene):
    def __init__(self, 
                 coefficients=None,
                 speed=1,
                 trace_length=100,
                 duration=8,
                 **kwargs):
        if coefficients is None:
            # Default square wave coefficients
            self.coefficients = [
                {"magnitude": 4/(PI*1), "frequency": 1, "phase": 0},
                {"magnitude": 4/(PI*3), "frequency": 3, "phase": 0},
                {"magnitude": 4/(PI*5), "frequency": 5, "phase": 0},
                {"magnitude": 4/(PI*7), "frequency": 7, "phase": 0}
            ]
        else:
            self.coefficients = coefficients
        
        self.speed = speed
        self.trace_length = trace_length
        self.duration = duration
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Fourier Epicycles", color=WHITE).to_edge(UP)
        self.play(Write(title))
        
        # Set up coordinate system
        center = ORIGIN + LEFT * 3
        
        # Create static elements
        center_dot = Dot(center, color=WHITE, radius=0.05)
        self.add(center_dot)
        
        # Animation objects that will be updated
        circles = VGroup()
        radius_lines = VGroup()
        dots = VGroup()
        traced_points = []
        
        # Time tracker
        time_tracker = ValueTracker(0)
        
        # Create traced curve
        traced_curve = VMobject()
        traced_curve.set_stroke(RED, width=3)
        
        def update_epicycles(mob):
            nonlocal traced_points
            t = time_tracker.get_value() * self.speed
            current_center = center
            
            # Clear previous frame
            circles.clear()
            radius_lines.clear()
            dots.clear()
            
            # Build epicycle chain
            colors = [BLUE, GREEN, YELLOW, PURPLE, ORANGE, PINK, CYAN]
            
            for i, coeff in enumerate(self.coefficients):
                magnitude = coeff["magnitude"]
                frequency = coeff["frequency"]
                phase = coeff["phase"]
                color = colors[i % len(colors)]
                
                # Create circle
                circle = Circle(radius=magnitude, color=color, stroke_width=1.5, stroke_opacity=0.6)
                circle.move_to(current_center)
                circles.add(circle)
                
                # Calculate next center position
                angle = frequency * t + phase
                next_center = current_center + magnitude * np.array([np.cos(angle), np.sin(angle), 0])
                
                # Create radius line
                radius_line = Line(current_center, next_center, color=color, stroke_width=2)
                radius_lines.add(radius_line)
                
                # Create dot at end of radius
                dot = Dot(next_center, color=color, radius=0.04)
                dots.add(dot)
                
                # Update center for next circle
                current_center = next_center
            
            # Add final tracing dot
            final_dot = Dot(current_center, color=RED, radius=0.06)
            dots.add(final_dot)
            
            # Update traced path
            traced_points.append(current_center.copy())
            if len(traced_points) > self.trace_length:
                traced_points.pop(0)
            
            # Update traced curve
            if len(traced_points) > 1:
                traced_curve.clear_points()
                traced_curve.set_points_smoothly(traced_points)
        
        # Add updater
        epicycles_group = VGroup()
        epicycles_group.add_updater(update_epicycles)
        self.add(epicycles_group, circles, radius_lines, dots, traced_curve)
        
        # Add frequency display
        freq_display = VGroup()
        freq_bg = Rectangle(width=4, height=2, fill_color=BLACK, fill_opacity=0.8, 
                          stroke_color=WHITE).to_corner(UR)
        freq_display.add(freq_bg)
        
        freq_title = Text("Frequencies", color=WHITE, font_size=20).next_to(freq_bg.get_top(), DOWN, buff=0.1)
        freq_display.add(freq_title)
        
        for i, coeff in enumerate(self.coefficients[:4]):  # Show first 4
            color = [BLUE, GREEN, YELLOW, PURPLE][i]
            freq_text = MathTex(f"f_{coeff['frequency']}: {coeff['magnitude']:.3f}", 
                              color=color, font_size=16)
            freq_text.next_to(freq_title, DOWN, buff=0.2 + i*0.3)
            freq_display.add(freq_text)
        
        self.play(Create(freq_display))
        
        # Add instructions
        instruction = Text("Watch the circles trace the waveform!", 
                         color=YELLOW, font_size=18).to_edge(DOWN)
        self.play(Write(instruction))
        
        # Run animation
        self.play(
            time_tracker.animate.set_value(4 * PI / self.speed), 
            run_time=self.duration, 
            rate_func=linear
        )
        
        self.wait(1)


class FourierSpectrumAnalyzer(Scene):
    def __init__(self,
                 fundamental_freq=1,
                 harmonics=[1, 3, 5, 7],
                 amplitudes=[1.0, 0.33, 0.2, 0.14],
                 show_phase=True,
                 duration=8,
                 **kwargs):
        self.fundamental_freq = fundamental_freq
        self.harmonics = harmonics
        self.amplitudes = amplitudes
        self.show_phase = show_phase
        self.duration = duration
        super().__init__(**kwargs)
    
    def construct(self):
        # Create time domain axes
        time_axes = Axes(
            x_range=[0, 4*PI, PI],
            y_range=[-2, 2, 1],
            axis_config={"color": BLUE},
            tips=False
        ).scale(0.6).to_corner(UL)
        
        time_labels = time_axes.get_axis_labels(x_label="t", y_label="f(t)")
        
        # Create frequency domain axes
        freq_axes = Axes(
            x_range=[0, max(self.harmonics) + 2, 1],
            y_range=[0, max(self.amplitudes) + 0.2, 0.2],
            axis_config={"color": GREEN},
            tips=False
        ).scale(0.6).to_corner(UR)
        
        freq_labels = freq_axes.get_axis_labels(x_label="f/f₀", y_label="|F(f)|")
        
        # Title
        title = Text("Frequency Spectrum Analysis", color=WHITE).to_edge(UP)
        
        self.play(Create(time_axes), Create(time_labels), 
                 Create(freq_axes), Create(freq_labels), Write(title))
        
        # Create combined signal function
        def combined_signal(t):
            result = np.zeros_like(t)
            for h, a in zip(self.harmonics, self.amplitudes):
                result += a * np.sin(h * self.fundamental_freq * t)
            return result
        
        # Show time domain signal
        time_graph = time_axes.plot(combined_signal, color=YELLOW, stroke_width=3)
        time_title = Text("Time Domain", color=YELLOW, font_size=18).next_to(time_axes, DOWN)
        
        self.play(Create(time_graph), Write(time_title))
        
        # Show frequency domain representation
        freq_bars = VGroup()
        colors = [RED, GREEN, BLUE, PURPLE, ORANGE, PINK]
        
        for i, (harmonic, amplitude) in enumerate(zip(self.harmonics, self.amplitudes)):
            color = colors[i % len(colors)]
            
            # Create magnitude bar
            bar = Rectangle(
                width=0.2,
                height=amplitude,
                fill_color=color,
                fill_opacity=0.8,
                stroke_color=color,
                stroke_width=2
            ).align_to(freq_axes.c2p(harmonic, 0), DOWN).shift(freq_axes.c2p(0, amplitude/2) - freq_axes.c2p(0, 0))
            
            freq_bars.add(bar)
            
            # Add frequency label
            freq_label = MathTex(f"{harmonic}", color=color, font_size=16).next_to(bar, DOWN, buff=0.05)
            freq_bars.add(freq_label)
        
        freq_title = Text("Frequency Domain", color=RED, font_size=18).next_to(freq_axes, DOWN)
        
        self.play(Create(freq_bars), Write(freq_title))
        
        # Add transformation arrow
        arrow = Arrow(
            time_axes.get_corner(DR) + RIGHT * 0.2,
            freq_axes.get_corner(DL) + LEFT * 0.2,
            color=WHITE,
            stroke_width=3
        )
        arrow_label = Text("FFT", color=WHITE, font_size=16).next_to(arrow, UP)
        
        self.play(Create(arrow), Write(arrow_label))
        
        # Add spectrum analysis info
        info_box = Rectangle(width=6, height=2, fill_color=BLACK, fill_opacity=0.8,
                           stroke_color=WHITE).to_edge(DOWN)
        
        info_title = Text("Spectrum Analysis", color=WHITE, font_size=18).next_to(info_box.get_top(), DOWN, buff=0.1)
        
        info_text = VGroup()
        info_lines = [
            f"Fundamental: {self.fundamental_freq} Hz",
            f"Harmonics: {', '.join(map(str, self.harmonics))}",
            f"Dominant: {self.harmonics[np.argmax(self.amplitudes)]} (A={max(self.amplitudes):.2f})"
        ]
        
        for i, line in enumerate(info_lines):
            text = Text(line, color=GRAY, font_size=14).next_to(info_title, DOWN, buff=0.3 + i*0.3)
            info_text.add(text)
        
        self.play(Create(info_box), Write(info_title), Write(info_text))
        
        self.wait(2)


class FourierTransformPairsInteractive(Scene):
    def __init__(self, signal_components=None, duration=8, **kwargs):
        if signal_components is None:
            self.signal_components = [
                {"frequency": 2, "amplitude": 1.0, "phase": 0},
                {"frequency": 4, "amplitude": 0.5, "phase": 90}
            ]
        else:
            self.signal_components = signal_components
        
        self.duration = duration
        super().__init__(**kwargs)
    
    def construct(self):
        # Create split view
        time_axes = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-2, 2, 1],
            axis_config={"color": BLUE},
            tips=False
        ).scale(0.7).to_corner(UL)
        
        freq_axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 1.5, 0.5],
            axis_config={"color": GREEN},
            tips=False
        ).scale(0.7).to_corner(UR)
        
        time_labels = time_axes.get_axis_labels(x_label="t", y_label="s(t)")
        freq_labels = freq_axes.get_axis_labels(x_label="f", y_label="|S(f)|")
        
        title = Text("Interactive Transform Pairs", color=WHITE).to_edge(UP)
        
        self.play(Create(time_axes), Create(time_labels),
                 Create(freq_axes), Create(freq_labels), Write(title))
        
        # Build composite signal
        def composite_signal(t):
            result = np.zeros_like(t)
            for comp in self.signal_components:
                freq = comp["frequency"]
                amp = comp["amplitude"]
                phase = comp["phase"] * PI / 180
                result += amp * np.sin(2 * PI * freq * t + phase)
            return result
        
        # Show time domain
        time_graph = time_axes.plot(composite_signal, color=YELLOW, stroke_width=3)
        time_title = Text("Time Domain", color=YELLOW, font_size=16).next_to(time_axes, DOWN)
        
        self.play(Create(time_graph), Write(time_title))
        
        # Show frequency domain
        freq_spikes = VGroup()
        colors = [RED, GREEN, BLUE, PURPLE]
        
        for i, comp in enumerate(self.signal_components):
            color = colors[i % len(colors)]
            freq = comp["frequency"]
            amp = comp["amplitude"]
            
            spike = Line(
                freq_axes.c2p(freq, 0),
                freq_axes.c2p(freq, amp),
                color=color,
                stroke_width=4
            )
            freq_spikes.add(spike)
            
            # Add component label
            label = MathTex(f"{amp:.1f}e^{{j2\\pi {freq}t}}", color=color, font_size=14)
            label.next_to(spike, UP, buff=0.1)
            freq_spikes.add(label)
        
        freq_title = Text("Frequency Domain", color=RED, font_size=16).next_to(freq_axes, DOWN)
        
        self.play(Create(freq_spikes), Write(freq_title))
        
        # Add bidirectional arrow
        arrow = DoubleArrow(
            time_axes.get_right() + RIGHT * 0.3,
            freq_axes.get_left() + LEFT * 0.3,
            color=WHITE
        )
        arrow_label = Text("⇄", color=WHITE, font_size=20).next_to(arrow, UP)
        
        self.play(Create(arrow), Write(arrow_label))
        
        # Add component breakdown
        breakdown = VGroup()
        breakdown_bg = Rectangle(width=8, height=2.5, fill_color=BLACK, fill_opacity=0.8,
                                stroke_color=WHITE).to_edge(DOWN)
        breakdown.add(breakdown_bg)
        
        breakdown_title = Text("Signal Components", color=WHITE, font_size=18).next_to(breakdown_bg.get_top(), DOWN, buff=0.1)
        breakdown.add(breakdown_title)
        
        for i, comp in enumerate(self.signal_components):
            color = colors[i % len(colors)]
            comp_text = MathTex(
                f"{comp['amplitude']:.1f}\\sin(2\\pi \\cdot {comp['frequency']}t + {comp['phase']}°)",
                color=color, font_size=16
            ).next_to(breakdown_title, DOWN, buff=0.3 + i*0.4)
            breakdown.add(comp_text)
        
        self.play(Create(breakdown))
        
        self.wait(2)