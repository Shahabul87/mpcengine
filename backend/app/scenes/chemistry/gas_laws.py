from manim import *
import numpy as np


class KineticMolecularTheory(Scene):
    """Visualizes the kinetic molecular theory of gases"""
    
    def __init__(self, temperature=300, num_particles=20, show_distribution=True,
                 show_collisions=True, container_size=4, **kwargs):
        self.temperature = temperature
        self.num_particles = num_particles
        self.show_distribution = show_distribution
        self.show_collisions = show_collisions
        self.container_size = container_size
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Kinetic Molecular Theory", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create container
        container = self.create_container()
        self.play(Create(container))
        
        # Create gas particles
        particles = self.create_gas_particles()
        self.play(Create(particles))
        
        # Animate particle motion
        self.animate_particle_motion(particles, container)
        
        # Show KMT postulates
        self.show_kmt_postulates()
        
        if self.show_distribution:
            self.show_speed_distribution()
        
        self.wait(2)
    
    def create_container(self):
        """Create gas container"""
        container = Rectangle(
            width=self.container_size * 2,
            height=self.container_size * 1.5,
            color=WHITE,
            stroke_width=3
        )
        return container
    
    def create_gas_particles(self):
        """Create gas particles with random positions and velocities"""
        particles = VGroup()
        
        for i in range(self.num_particles):
            # Random position within container
            x = np.random.uniform(-self.container_size + 0.2, self.container_size - 0.2)
            y = np.random.uniform(-self.container_size * 0.75 + 0.2, self.container_size * 0.75 - 0.2)
            
            particle = Dot(radius=0.1, color=BLUE)
            particle.move_to([x, y, 0])
            
            # Store velocity based on temperature
            speed = np.sqrt(self.temperature / 300) * np.random.normal(1, 0.3)
            angle = np.random.uniform(0, 2 * PI)
            particle.velocity = speed * np.array([np.cos(angle), np.sin(angle), 0])
            
            particles.add(particle)
        
        return particles
    
    def animate_particle_motion(self, particles, container):
        """Animate gas particle motion with collisions"""
        def update_particles(mob, dt):
            for particle in mob:
                # Update position
                particle.shift(particle.velocity * dt)
                
                # Check wall collisions
                pos = particle.get_center()
                
                # Horizontal walls
                if abs(pos[0]) > self.container_size - 0.15:
                    particle.velocity[0] *= -1
                    if pos[0] > 0:
                        particle.move_to([self.container_size - 0.15, pos[1], 0])
                    else:
                        particle.move_to([-self.container_size + 0.15, pos[1], 0])
                
                # Vertical walls
                if abs(pos[1]) > self.container_size * 0.75 - 0.15:
                    particle.velocity[1] *= -1
                    if pos[1] > 0:
                        particle.move_to([pos[0], self.container_size * 0.75 - 0.15, 0])
                    else:
                        particle.move_to([pos[0], -self.container_size * 0.75 + 0.15, 0])
                
                # Particle collisions (simplified)
                if self.show_collisions:
                    for other in mob:
                        if particle != other:
                            dist = np.linalg.norm(particle.get_center() - other.get_center())
                            if dist < 0.2:  # Collision threshold
                                # Simple elastic collision
                                temp = particle.velocity.copy()
                                particle.velocity = other.velocity.copy()
                                other.velocity = temp
        
        particles.add_updater(update_particles)
        self.wait(5)
        particles.remove_updater(update_particles)
    
    def show_kmt_postulates(self):
        """Display KMT postulates"""
        postulates = VGroup(
            Text("KMT Postulates:", font_size=20, color=YELLOW),
            Text("1. Gases consist of tiny particles", font_size=16),
            Text("2. Particles are in constant random motion", font_size=16),
            Text("3. Collisions are perfectly elastic", font_size=16),
            Text("4. No forces between particles", font_size=16),
            Text("5. Average KE ∝ Temperature", font_size=16, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT)
        
        postulates.to_corner(UR).shift(LEFT)
        self.play(Write(postulates))
    
    def show_speed_distribution(self):
        """Show Maxwell-Boltzmann speed distribution"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[1:]])  # Keep title
        
        dist_title = Text("Maxwell-Boltzmann Speed Distribution", font_size=28)
        dist_title.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(dist_title))
        
        # Create axes
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 1, 0.2],
            x_length=8,
            y_length=4,
            axis_config={"include_tip": True, "include_numbers": True}
        )
        axes.shift(DOWN * 0.5)
        
        x_label = Text("Speed (m/s × 100)", font_size=16)
        x_label.next_to(axes.x_axis, DOWN)
        y_label = Text("Fraction of molecules", font_size=16)
        y_label.next_to(axes.y_axis, LEFT).rotate(PI/2)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        
        # Plot distributions for different temperatures
        temps = [200, 300, 400]
        colors = [BLUE, GREEN, RED]
        
        for temp, color in zip(temps, colors):
            # Maxwell-Boltzmann distribution
            a = np.sqrt(2 / (PI * temp / 300))
            curve = axes.plot(
                lambda x: a * x**2 * np.exp(-x**2 / (2 * temp / 300)),
                x_range=[0, 5],
                color=color
            )
            
            label = Text(f"T = {temp} K", font_size=14, color=color)
            label.next_to(curve.get_end(), UP)
            
            self.play(Create(curve), Write(label))


class IdealGasLaw(Scene):
    """Visualizes the ideal gas law PV = nRT"""
    
    def __init__(self, initial_conditions=None, show_relationships=True,
                 show_calculations=True, **kwargs):
        self.initial_conditions = initial_conditions or {
            "P": 1.0, "V": 22.4, "n": 1.0, "T": 273
        }
        self.show_relationships = show_relationships
        self.show_calculations = show_calculations
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Ideal Gas Law: PV = nRT", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Display equation
        equation = MathTex(r"PV = nRT", font_size=48)
        equation.shift(UP * 2)
        self.play(Write(equation))
        
        # Variable meanings
        variables = VGroup(
            Text("P = Pressure (atm)", font_size=18),
            Text("V = Volume (L)", font_size=18),
            Text("n = Moles of gas", font_size=18),
            Text("R = 0.0821 L·atm/(mol·K)", font_size=18),
            Text("T = Temperature (K)", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT)
        variables.to_corner(UL).shift(DOWN)
        self.play(Write(variables))
        
        if self.show_relationships:
            self.demonstrate_relationships()
        
        if self.show_calculations:
            self.show_sample_calculation()
        
        self.wait(2)
    
    def demonstrate_relationships(self):
        """Show relationships between variables"""
        # Create visual representation
        gas_container = self.create_interactive_container()
        gas_container.shift(DOWN)
        self.play(Create(gas_container))
        
        # Show different relationships
        relationships = [
            ("P-V: Inverse (Boyle's Law)", self.show_boyles_law),
            ("V-T: Direct (Charles's Law)", self.show_charles_law),
            ("P-T: Direct (Gay-Lussac's Law)", self.show_gay_lussacs_law)
        ]
        
        for label, demo_func in relationships:
            rel_text = Text(label, font_size=20, color=YELLOW)
            rel_text.to_corner(UR)
            self.play(Write(rel_text))
            
            demo_func(gas_container)
            
            self.play(FadeOut(rel_text))
    
    def create_interactive_container(self):
        """Create container with piston for demonstrations"""
        container = VGroup()
        
        # Container walls
        left_wall = Line(DOWN * 2, UP * 2, stroke_width=4)
        left_wall.shift(LEFT * 3)
        
        right_wall = Line(DOWN * 2, UP * 2, stroke_width=4)
        right_wall.shift(RIGHT * 3)
        
        bottom = Line(LEFT * 3 + DOWN * 2, RIGHT * 3 + DOWN * 2, stroke_width=4)
        
        # Movable piston
        piston = Rectangle(width=0.3, height=4, color=GRAY, fill_opacity=0.8)
        piston.move_to(UP * 0)
        
        # Gas particles
        particles = VGroup()
        for _ in range(10):
            particle = Dot(radius=0.08, color=BLUE)
            x = np.random.uniform(-2.5, 2.5)
            y = np.random.uniform(-1.5, -0.5)
            particle.move_to([x, y, 0])
            particles.add(particle)
        
        container.add(left_wall, right_wall, bottom, piston, particles)
        return container
    
    def show_boyles_law(self, container):
        """Demonstrate Boyle's Law (P₁V₁ = P₂V₂)"""
        # Initial state
        p1_text = Text("P₁ = 1 atm", font_size=16)
        v1_text = Text("V₁ = 2 L", font_size=16)
        state1 = VGroup(p1_text, v1_text).arrange(DOWN)
        state1.to_corner(DL)
        self.play(Write(state1))
        
        # Compress gas (increase pressure)
        piston = container[3]
        particles = container[4]
        
        self.play(
            piston.animate.shift(LEFT * 1.5),
            particles.animate.scale([0.5, 1, 1]),
            run_time=2
        )
        
        # Final state
        p2_text = Text("P₂ = 2 atm", font_size=16, color=RED)
        v2_text = Text("V₂ = 1 L", font_size=16, color=GREEN)
        state2 = VGroup(p2_text, v2_text).arrange(DOWN)
        state2.to_corner(DR)
        self.play(Write(state2))
        
        # Show relationship
        boyles_eq = MathTex(r"P_1V_1 = P_2V_2")
        boyles_eq.shift(DOWN * 3)
        calc = MathTex(r"1 \times 2 = 2 \times 1")
        calc.next_to(boyles_eq, DOWN)
        
        self.play(Write(boyles_eq), Write(calc))
        self.wait(2)
        
        # Reset
        self.play(
            FadeOut(state1), FadeOut(state2), FadeOut(boyles_eq), FadeOut(calc),
            piston.animate.shift(RIGHT * 1.5),
            particles.animate.scale([2, 1, 1])
        )
    
    def show_charles_law(self, container):
        """Demonstrate Charles's Law (V₁/T₁ = V₂/T₂)"""
        # Show temperature effect
        t1_text = Text("T₁ = 273 K", font_size=16)
        v1_text = Text("V₁ = 1 L", font_size=16)
        state1 = VGroup(t1_text, v1_text).arrange(DOWN)
        state1.to_corner(DL)
        self.play(Write(state1))
        
        # Heat gas (expand)
        piston = container[3]
        particles = container[4]
        
        # Change particle color to show heating
        self.play(
            particles.animate.set_color(RED),
            piston.animate.shift(UP * 1),
            run_time=2
        )
        
        # Final state
        t2_text = Text("T₂ = 546 K", font_size=16, color=RED)
        v2_text = Text("V₂ = 2 L", font_size=16, color=GREEN)
        state2 = VGroup(t2_text, v2_text).arrange(DOWN)
        state2.to_corner(DR)
        self.play(Write(state2))
        
        # Show relationship
        charles_eq = MathTex(r"\frac{V_1}{T_1} = \frac{V_2}{T_2}")
        charles_eq.shift(DOWN * 3)
        calc = MathTex(r"\frac{1}{273} = \frac{2}{546}")
        calc.next_to(charles_eq, DOWN)
        
        self.play(Write(charles_eq), Write(calc))
        self.wait(2)
        
        # Reset
        self.play(
            FadeOut(state1), FadeOut(state2), FadeOut(charles_eq), FadeOut(calc),
            particles.animate.set_color(BLUE),
            piston.animate.shift(DOWN * 1)
        )
    
    def show_gay_lussacs_law(self, container):
        """Demonstrate Gay-Lussac's Law (P₁/T₁ = P₂/T₂)"""
        # Fixed volume demonstration
        volume_text = Text("Volume = constant", font_size=18, color=YELLOW)
        volume_text.to_edge(RIGHT)
        self.play(Write(volume_text))
        
        # Initial state
        p1_text = Text("P₁ = 1 atm", font_size=16)
        t1_text = Text("T₁ = 300 K", font_size=16)
        state1 = VGroup(p1_text, t1_text).arrange(DOWN)
        state1.to_corner(DL)
        self.play(Write(state1))
        
        # Show pressure gauge
        gauge = self.create_pressure_gauge()
        gauge.to_corner(UR).shift(DOWN)
        self.play(Create(gauge))
        
        # Heat at constant volume
        particles = container[4]
        self.play(
            particles.animate.set_color(ORANGE),
            gauge[1].animate.rotate(PI/3, about_point=gauge[0].get_center()),
            run_time=2
        )
        
        # Final state
        p2_text = Text("P₂ = 2 atm", font_size=16, color=RED)
        t2_text = Text("T₂ = 600 K", font_size=16, color=ORANGE)
        state2 = VGroup(p2_text, t2_text).arrange(DOWN)
        state2.next_to(state1, RIGHT, buff=1)
        self.play(Write(state2))
        
        self.wait(2)
        
        # Reset
        self.play(
            FadeOut(state1), FadeOut(state2), FadeOut(volume_text), FadeOut(gauge),
            particles.animate.set_color(BLUE)
        )
    
    def create_pressure_gauge(self):
        """Create a pressure gauge visualization"""
        gauge = VGroup()
        
        # Gauge circle
        circle = Circle(radius=0.8, color=WHITE)
        
        # Needle
        needle = Arrow(
            ORIGIN,
            UP * 0.7,
            color=RED,
            stroke_width=3
        )
        
        # Scale markings
        for i in range(8):
            angle = PI - i * PI / 4
            mark = Line(
                0.7 * np.array([np.cos(angle), np.sin(angle), 0]),
                0.8 * np.array([np.cos(angle), np.sin(angle), 0]),
                stroke_width=2
            )
            gauge.add(mark)
        
        gauge.add(circle, needle)
        return gauge
    
    def show_sample_calculation(self):
        """Show a sample ideal gas law calculation"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[2:]])  # Keep title and equation
        
        problem_title = Text("Sample Calculation", font_size=24, color=GREEN)
        problem_title.shift(UP * 0.5)
        self.play(Write(problem_title))
        
        # Problem statement
        problem = VGroup(
            Text("A gas occupies 2.5 L at 1.2 atm and 25°C.", font_size=18),
            Text("What is the volume at 2.0 atm and 50°C?", font_size=18)
        ).arrange(DOWN)
        problem.shift(UP * -0.5)
        self.play(Write(problem))
        
        # Solution steps
        solution = VGroup(
            Text("Given:", font_size=16, color=YELLOW),
            Text("P₁ = 1.2 atm, V₁ = 2.5 L, T₁ = 298 K", font_size=16),
            Text("P₂ = 2.0 atm, T₂ = 323 K, V₂ = ?", font_size=16),
            Text("Using combined gas law:", font_size=16, color=YELLOW),
            MathTex(r"\frac{P_1V_1}{T_1} = \frac{P_2V_2}{T_2}"),
            MathTex(r"V_2 = \frac{P_1V_1T_2}{P_2T_1}"),
            MathTex(r"V_2 = \frac{1.2 \times 2.5 \times 323}{2.0 \times 298}"),
            MathTex(r"V_2 = 1.62 \text{ L}", color=GREEN)
        ).arrange(DOWN, buff=0.3)
        solution.shift(DOWN * 1.5)
        
        for step in solution:
            self.play(Write(step), run_time=0.8)
            self.wait(0.5)


class GrahamLawDiffusion(Scene):
    """Visualizes Graham's Law of Diffusion"""
    
    def __init__(self, gas1="NH3", gas2="HCl", show_calculation=True,
                 show_experiment=True, **kwargs):
        self.gas1 = gas1
        self.gas2 = gas2
        self.show_calculation = show_calculation
        self.show_experiment = show_experiment
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Graham's Law of Diffusion", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Display Graham's Law equation
        equation = MathTex(r"\frac{r_1}{r_2} = \sqrt{\frac{M_2}{M_1}}")
        equation.shift(UP * 2)
        equation_label = Text("r = rate of diffusion, M = molar mass", font_size=16)
        equation_label.next_to(equation, DOWN)
        
        self.play(Write(equation), Write(equation_label))
        
        if self.show_experiment:
            self.demonstrate_diffusion_experiment()
        
        if self.show_calculation:
            self.show_diffusion_calculation()
        
        self.wait(2)
    
    def demonstrate_diffusion_experiment(self):
        """Show classic NH₃ and HCl diffusion experiment"""
        # Create glass tube
        tube = Rectangle(width=10, height=0.8, color=WHITE, stroke_width=2)
        tube.shift(DOWN)
        self.play(Create(tube))
        
        # Labels for gases
        nh3_label = Text(f"{self.gas1} (M = 17 g/mol)", font_size=16, color=BLUE)
        nh3_label.next_to(tube.get_left(), UP)
        
        hcl_label = Text(f"{self.gas2} (M = 36.5 g/mol)", font_size=16, color=RED)
        hcl_label.next_to(tube.get_right(), UP)
        
        self.play(Write(nh3_label), Write(hcl_label))
        
        # Create gas particles
        nh3_particles = VGroup()
        hcl_particles = VGroup()
        
        # NH₃ particles (lighter, faster)
        for i in range(5):
            particle = Dot(radius=0.08, color=BLUE)
            particle.move_to(tube.get_left() + RIGHT * 0.5 + UP * np.random.uniform(-0.3, 0.3))
            particle.velocity = 2.0  # Faster
            nh3_particles.add(particle)
        
        # HCl particles (heavier, slower)
        for i in range(5):
            particle = Dot(radius=0.12, color=RED)
            particle.move_to(tube.get_right() + LEFT * 0.5 + UP * np.random.uniform(-0.3, 0.3))
            particle.velocity = 1.0  # Slower
            hcl_particles.add(particle)
        
        self.play(Create(nh3_particles), Create(hcl_particles))
        
        # Animate diffusion
        def update_nh3(mob, dt):
            for particle in mob:
                particle.shift(RIGHT * particle.velocity * dt)
        
        def update_hcl(mob, dt):
            for particle in mob:
                particle.shift(LEFT * particle.velocity * dt)
        
        nh3_particles.add_updater(update_nh3)
        hcl_particles.add_updater(update_hcl)
        
        self.wait(2)
        
        nh3_particles.remove_updater(update_nh3)
        hcl_particles.remove_updater(update_hcl)
        
        # Show white smoke formation (NH₄Cl)
        smoke_position = tube.get_center() + LEFT * 1.5  # Closer to HCl source
        smoke = Circle(radius=0.5, color=WHITE, fill_opacity=0.7)
        smoke.move_to(smoke_position)
        
        smoke_label = Text("NH₄Cl (white smoke)", font_size=16)
        smoke_label.next_to(smoke, DOWN)
        
        self.play(
            FadeIn(smoke),
            Write(smoke_label),
            FadeOut(nh3_particles),
            FadeOut(hcl_particles)
        )
        
        # Show distance traveled
        nh3_distance = Line(
            tube.get_left() + RIGHT * 0.5,
            smoke_position,
            color=BLUE,
            stroke_width=3
        )
        nh3_distance.shift(DOWN * 0.6)
        
        hcl_distance = Line(
            smoke_position,
            tube.get_right() + LEFT * 0.5,
            color=RED,
            stroke_width=3
        )
        hcl_distance.shift(DOWN * 0.6)
        
        d1_label = Text("d₁", font_size=16, color=BLUE)
        d1_label.next_to(nh3_distance, DOWN)
        
        d2_label = Text("d₂", font_size=16, color=RED)
        d2_label.next_to(hcl_distance, DOWN)
        
        self.play(
            Create(nh3_distance), Write(d1_label),
            Create(hcl_distance), Write(d2_label)
        )
        
        # Show ratio
        ratio_text = MathTex(r"\frac{d_1}{d_2} = \frac{r_1}{r_2} = 1.46")
        ratio_text.to_corner(DR)
        self.play(Write(ratio_text))
    
    def show_diffusion_calculation(self):
        """Show calculation using Graham's Law"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[3:]])  # Keep title and equation
        
        calc_title = Text("Calculation Example", font_size=24, color=GREEN)
        calc_title.shift(UP * 0.5)
        self.play(Write(calc_title))
        
        # Set up problem
        problem = VGroup(
            Text(f"Compare diffusion rates of {self.gas1} and {self.gas2}", font_size=18),
            Text(f"M({self.gas1}) = 17.0 g/mol", font_size=16),
            Text(f"M({self.gas2}) = 36.5 g/mol", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        problem.shift(LEFT * 2)
        self.play(Write(problem))
        
        # Solution
        solution = VGroup(
            MathTex(r"\frac{r_{NH_3}}{r_{HCl}} = \sqrt{\frac{36.5}{17.0}}"),
            MathTex(r"= \sqrt{2.147}"),
            MathTex(r"= 1.47"),
            Text("NH₃ diffuses 1.47 times faster than HCl", font_size=16, color=BLUE)
        ).arrange(DOWN)
        solution.shift(RIGHT * 2)
        
        for step in solution:
            self.play(Write(step))
            self.wait(0.5)


class DaltonLawPartialPressures(Scene):
    """Visualizes Dalton's Law of Partial Pressures"""
    
    def __init__(self, gases=None, show_mixing=True, show_calculation=True, **kwargs):
        self.gases = gases or [
            {"name": "N₂", "moles": 0.79, "color": BLUE},
            {"name": "O₂", "moles": 0.21, "color": RED}
        ]
        self.show_mixing = show_mixing
        self.show_calculation = show_calculation
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Dalton's Law of Partial Pressures", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Display law
        law = MathTex(r"P_{total} = P_1 + P_2 + P_3 + ...")
        law.shift(UP * 2)
        self.play(Write(law))
        
        if self.show_mixing:
            self.demonstrate_gas_mixing()
        
        if self.show_calculation:
            self.calculate_partial_pressures()
        
        self.wait(2)
    
    def demonstrate_gas_mixing(self):
        """Show gas mixing visualization"""
        # Create separate containers
        containers = VGroup()
        
        for i, gas in enumerate(self.gases):
            container = self.create_gas_container(gas["name"], gas["color"])
            container.shift(LEFT * 4 + RIGHT * i * 4)
            containers.add(container)
        
        self.play(Create(containers))
        
        # Show individual pressures
        pressure_labels = VGroup()
        for i, gas in enumerate(self.gases):
            p_label = Text(f"P = {gas['moles']} atm", font_size=16)
            p_label.next_to(containers[i], DOWN)
            pressure_labels.add(p_label)
        
        self.play(Write(pressure_labels))
        
        # Animate mixing
        mixed_container = self.create_mixed_container()
        mixed_container.shift(DOWN * 2)
        
        arrow1 = Arrow(containers[0].get_bottom(), mixed_container.get_top() + LEFT)
        arrow2 = Arrow(containers[1].get_bottom(), mixed_container.get_top() + RIGHT)
        
        self.play(Create(arrow1), Create(arrow2))
        self.play(Create(mixed_container))
        
        # Show total pressure
        total_p = sum(gas["moles"] for gas in self.gases)
        total_label = Text(f"P_total = {total_p} atm", font_size=20, color=GREEN)
        total_label.next_to(mixed_container, DOWN)
        self.play(Write(total_label))
    
    def create_gas_container(self, name, color):
        """Create container with gas"""
        container = VGroup()
        
        # Box
        box = Rectangle(width=2, height=2, color=WHITE)
        
        # Gas particles
        particles = VGroup()
        for _ in range(8):
            particle = Dot(
                radius=0.08,
                color=color,
                fill_opacity=0.8
            )
            x = np.random.uniform(-0.8, 0.8)
            y = np.random.uniform(-0.8, 0.8)
            particle.move_to([x, y, 0])
            particles.add(particle)
        
        # Label
        label = Text(name, font_size=18, color=color)
        label.next_to(box, UP)
        
        container.add(box, particles, label)
        return container
    
    def create_mixed_container(self):
        """Create container with mixed gases"""
        container = VGroup()
        
        # Larger box
        box = Rectangle(width=3, height=3, color=WHITE)
        
        # Mixed gas particles
        particles = VGroup()
        for gas in self.gases:
            num_particles = int(gas["moles"] * 20)
            for _ in range(num_particles):
                particle = Dot(
                    radius=0.08,
                    color=gas["color"],
                    fill_opacity=0.8
                )
                x = np.random.uniform(-1.3, 1.3)
                y = np.random.uniform(-1.3, 1.3)
                particle.move_to([x, y, 0])
                particles.add(particle)
        
        # Label
        label = Text("Mixed Gases", font_size=18)
        label.next_to(box, UP)
        
        container.add(box, particles, label)
        return container
    
    def calculate_partial_pressures(self):
        """Show partial pressure calculations"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[2:]])  # Keep title and law
        
        calc_title = Text("Calculating Partial Pressures", font_size=24, color=GREEN)
        calc_title.shift(UP * 0.5)
        self.play(Write(calc_title))
        
        # Example problem
        problem = VGroup(
            Text("A mixture contains:", font_size=18),
            Text("• 2.0 mol N₂", font_size=16),
            Text("• 1.0 mol O₂", font_size=16),
            Text("• 0.5 mol CO₂", font_size=16),
            Text("Total pressure = 2.8 atm", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT)
        problem.to_edge(LEFT).shift(DOWN)
        self.play(Write(problem))
        
        # Solution using mole fractions
        solution = VGroup(
            Text("Using mole fractions:", font_size=18, color=YELLOW),
            MathTex(r"X_i = \frac{n_i}{n_{total}}"),
            MathTex(r"P_i = X_i \times P_{total}"),
            Text("", font_size=4),  # Spacer
            MathTex(r"P_{N_2} = \frac{2.0}{3.5} \times 2.8 = 1.6 \text{ atm}"),
            MathTex(r"P_{O_2} = \frac{1.0}{3.5} \times 2.8 = 0.8 \text{ atm}"),
            MathTex(r"P_{CO_2} = \frac{0.5}{3.5} \times 2.8 = 0.4 \text{ atm}")
        ).arrange(DOWN)
        solution.to_edge(RIGHT).shift(DOWN)
        
        for step in solution:
            self.play(Write(step), run_time=0.8)
            self.wait(0.3)
        
        # Verify
        verify = MathTex(r"1.6 + 0.8 + 0.4 = 2.8 \checkmark", color=GREEN)
        verify.to_edge(DOWN)
        self.play(Write(verify))


class RealGasDeviation(Scene):
    """Shows deviations from ideal gas behavior"""
    
    def __init__(self, show_van_der_waals=True, show_conditions=True, **kwargs):
        self.show_van_der_waals = show_van_der_waals
        self.show_conditions = show_conditions
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Real vs Ideal Gas Behavior", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Ideal gas law
        ideal_eq = MathTex(r"PV = nRT", font_size=36)
        ideal_eq.shift(UP * 2 + LEFT * 3)
        ideal_label = Text("Ideal Gas", font_size=20, color=BLUE)
        ideal_label.next_to(ideal_eq, UP)
        
        # Van der Waals equation
        vdw_eq = MathTex(r"\left(P + \frac{an^2}{V^2}\right)(V - nb) = nRT", font_size=28)
        vdw_eq.shift(UP * 2 + RIGHT * 2)
        vdw_label = Text("Real Gas", font_size=20, color=RED)
        vdw_label.next_to(vdw_eq, UP)
        
        self.play(Write(ideal_eq), Write(ideal_label))
        self.play(Write(vdw_eq), Write(vdw_label))
        
        if self.show_van_der_waals:
            self.explain_van_der_waals_corrections()
        
        if self.show_conditions:
            self.show_deviation_conditions()
        
        self.wait(2)
    
    def explain_van_der_waals_corrections(self):
        """Explain Van der Waals corrections"""
        corrections = VGroup(
            Text("Van der Waals Corrections:", font_size=20, color=YELLOW),
            Text("a: Intermolecular attraction correction", font_size=16),
            Text("b: Molecular volume correction", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        corrections.shift(DOWN * 0.5)
        
        self.play(Write(corrections))
        
        # Visual representation
        self.visualize_corrections()
    
    def visualize_corrections(self):
        """Visualize molecular interactions and volume"""
        # Ideal gas visualization
        ideal_box = Rectangle(width=3, height=2, color=BLUE)
        ideal_box.shift(LEFT * 3 + DOWN * 2)
        ideal_label = Text("Ideal: Point particles", font_size=14)
        ideal_label.next_to(ideal_box, DOWN)
        
        ideal_particles = VGroup()
        for _ in range(6):
            particle = Dot(radius=0.03, color=BLUE)
            x = np.random.uniform(-1.3, 1.3)
            y = np.random.uniform(-0.8, 0.8)
            particle.move_to(ideal_box.get_center() + [x, y, 0])
            ideal_particles.add(particle)
        
        # Real gas visualization
        real_box = Rectangle(width=3, height=2, color=RED)
        real_box.shift(RIGHT * 3 + DOWN * 2)
        real_label = Text("Real: Finite volume + forces", font_size=14)
        real_label.next_to(real_box, DOWN)
        
        real_particles = VGroup()
        for _ in range(6):
            particle = Circle(radius=0.15, color=RED, fill_opacity=0.5)
            x = np.random.uniform(-1.0, 1.0)
            y = np.random.uniform(-0.6, 0.6)
            particle.move_to(real_box.get_center() + [x, y, 0])
            real_particles.add(particle)
        
        # Add attraction forces
        forces = VGroup()
        for i in range(3):
            force = DashedLine(
                real_particles[i].get_center(),
                real_particles[i+3].get_center(),
                color=YELLOW,
                stroke_width=1
            )
            forces.add(force)
        
        self.play(
            Create(ideal_box), Create(ideal_particles), Write(ideal_label),
            Create(real_box), Create(real_particles), Write(real_label)
        )
        self.play(Create(forces))
    
    def show_deviation_conditions(self):
        """Show when real gases deviate from ideal behavior"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[5:]])  # Keep equations
        
        conditions_title = Text("When do gases deviate from ideal behavior?", 
                              font_size=24, color=GREEN)
        conditions_title.shift(DOWN * 0.5)
        self.play(Write(conditions_title))
        
        # Create comparison chart
        conditions = VGroup(
            Text("Ideal behavior:", font_size=18, color=BLUE),
            Text("• High temperature", font_size=16),
            Text("• Low pressure", font_size=16),
            Text("• Small molecules", font_size=16),
            Text("", font_size=8),  # Spacer
            Text("Non-ideal behavior:", font_size=18, color=RED),
            Text("• Low temperature", font_size=16),
            Text("• High pressure", font_size=16),
            Text("• Large/polar molecules", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        conditions.shift(DOWN * 2)
        
        self.play(Write(conditions))
        
        # Show Z factor graph
        self.show_compressibility_factor()