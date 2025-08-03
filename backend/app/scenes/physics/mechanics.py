from manim import *
import numpy as np


class ProjectileMotion(Scene):
    def __init__(self, v0=10, angle=45, g=9.81, show_trajectory=True, show_vectors=True, **kwargs):
        self.v0 = v0  # Initial velocity (m/s)
        self.angle = angle * PI / 180  # Convert to radians
        self.g = g  # Gravity (m/s²)
        self.show_trajectory = show_trajectory
        self.show_vectors = show_vectors
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[0, 20, 2],
            y_range=[0, 10, 2],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": np.arange(0, 21, 4)},
            y_axis_config={"numbers_to_include": np.arange(0, 11, 2)},
        ).shift(DOWN * 2 + LEFT * 3)
        
        labels = axes.get_axis_labels(x_label="x (m)", y_label="y (m)")
        
        # Calculate trajectory
        vx = self.v0 * np.cos(self.angle)
        vy = self.v0 * np.sin(self.angle)
        
        # Time of flight
        t_flight = 2 * vy / self.g
        
        # Create projectile
        projectile = Dot(axes.c2p(0, 0), color=RED)
        
        # Create trajectory if requested
        if self.show_trajectory:
            trajectory_func = lambda t: axes.c2p(
                vx * t,
                vy * t - 0.5 * self.g * t**2
            )
            
            trajectory = ParametricFunction(
                trajectory_func,
                t_range=[0, t_flight],
                color=YELLOW
            )
        
        # Create velocity vectors if requested
        if self.show_vectors:
            v_scale = 0.2
            v_initial = Arrow(
                axes.c2p(0, 0),
                axes.c2p(vx * v_scale, vy * v_scale),
                color=GREEN,
                buff=0
            )
            v_label = MathTex(f"v_0 = {self.v0} m/s").next_to(v_initial, UP)
        
        # Info display
        info = VGroup(
            MathTex(f"v_0 = {self.v0} m/s"),
            MathTex(f"\\theta = {self.angle * 180 / PI:.1f}°"),
            MathTex(f"g = {self.g} m/s^2"),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UR)
        
        # Animate
        self.play(Create(axes), Create(labels))
        self.play(Write(info))
        
        if self.show_vectors:
            self.play(Create(v_initial), Write(v_label))
        
        if self.show_trajectory:
            self.play(Create(trajectory))
        
        # Animate projectile motion
        self.play(
            projectile.animate.move_to(axes.c2p(vx * t_flight, 0)),
            rate_func=lambda t: t,
            run_time=3
        )
        
        self.wait(1)


class SimplePendulum(Scene):
    def __init__(self, length=3, angle_max=30, damping=0, num_periods=3, **kwargs):
        self.length = length
        self.angle_max = angle_max * PI / 180  # Convert to radians
        self.damping = damping
        self.num_periods = num_periods
        super().__init__(**kwargs)
    
    def construct(self):
        # Pivot point
        pivot = Dot(ORIGIN + UP * 2, color=WHITE)
        
        # Calculate period
        g = 9.81
        period = 2 * PI * np.sqrt(self.length / g)
        
        # Create pendulum
        def get_pendulum_position(t):
            if self.damping > 0:
                amplitude = self.angle_max * np.exp(-self.damping * t)
            else:
                amplitude = self.angle_max
            
            angle = amplitude * np.cos(2 * PI * t / period)
            x = self.length * np.sin(angle)
            y = -self.length * np.cos(angle)
            return pivot.get_center() + np.array([x, y, 0])
        
        # Initial position
        bob = Dot(get_pendulum_position(0), color=RED)
        string = Line(pivot.get_center(), bob.get_center())
        
        # Create angle arc and label
        angle_arc = Arc(
            radius=0.5,
            start_angle=-PI/2,
            angle=self.angle_max,
            arc_center=pivot.get_center()
        )
        angle_label = MathTex(f"\\theta_{{max}} = {self.angle_max * 180 / PI:.1f}°").next_to(angle_arc, RIGHT)
        
        # Info display
        info = VGroup(
            MathTex(f"L = {self.length} m"),
            MathTex(f"T = {period:.2f} s"),
            MathTex(f"\\gamma = {self.damping}"),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UL)
        
        # Create pendulum group
        pendulum = VGroup(string, bob)
        
        # Animate
        self.play(Create(pivot), Create(pendulum))
        self.play(Create(angle_arc), Write(angle_label))
        self.play(Write(info))
        self.wait(0.5)
        self.play(FadeOut(angle_arc), FadeOut(angle_label))
        
        # Animate pendulum motion
        def update_pendulum(mob, dt):
            t = self.renderer.time
            new_pos = get_pendulum_position(t)
            bob.move_to(new_pos)
            string.become(Line(pivot.get_center(), bob.get_center()))
        
        pendulum.add_updater(update_pendulum)
        self.wait(self.num_periods * period)
        pendulum.remove_updater(update_pendulum)
        
        self.wait(1)


class SpringMassSystem(Scene):
    def __init__(self, mass=1, k=10, amplitude=2, damping=0, **kwargs):
        self.mass = mass
        self.k = k  # Spring constant
        self.amplitude = amplitude
        self.damping = damping
        super().__init__(**kwargs)
    
    def construct(self):
        # Calculate angular frequency
        omega = np.sqrt(self.k / self.mass)
        
        # Create wall
        wall = Line(LEFT * 4 + UP * 2, LEFT * 4 + DOWN * 2, color=GRAY)
        wall_pattern = VGroup(*[
            Line(
                LEFT * 4 + UP * (2 - i * 0.3),
                LEFT * 4.3 + UP * (2 - i * 0.3) + DOWN * 0.3,
                color=GRAY
            )
            for i in range(14)
        ])
        
        # Equilibrium position
        eq_pos = ORIGIN
        
        # Create mass
        mass_block = Square(side_length=0.8, color=BLUE, fill_opacity=0.8)
        mass_block.move_to(eq_pos + RIGHT * self.amplitude)
        mass_label = MathTex(f"m = {self.mass} kg").scale(0.5)
        mass_label.move_to(mass_block.get_center())
        
        # Create spring
        def create_spring(start, end, coils=10):
            spring_points = []
            length = np.linalg.norm(end - start)
            direction = (end - start) / length
            perpendicular = np.array([-direction[1], direction[0], 0])
            
            for i in range(coils * 4):
                t = i / (coils * 4 - 1)
                base_point = start + t * (end - start)
                offset = 0.2 * perpendicular * (1 if i % 2 == 0 else -1)
                spring_points.append(base_point + offset)
            
            return Polyline(*spring_points, color=GREEN)
        
        spring = create_spring(wall.get_center(), mass_block.get_left())
        
        # Info display
        info = VGroup(
            MathTex(f"m = {self.mass} kg"),
            MathTex(f"k = {self.k} N/m"),
            MathTex(f"A = {self.amplitude} m"),
            MathTex(f"\\omega = {omega:.2f} rad/s"),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UR)
        
        # Animate
        self.play(
            Create(wall),
            Create(wall_pattern),
            Create(spring),
            Create(mass_block),
            Write(mass_label),
        )
        self.play(Write(info))
        
        # Animate oscillation
        def update_system(mob, dt):
            t = self.renderer.time
            if self.damping > 0:
                x = self.amplitude * np.exp(-self.damping * t) * np.cos(omega * t)
            else:
                x = self.amplitude * np.cos(omega * t)
            
            mass_block.move_to(eq_pos + RIGHT * x)
            mass_label.move_to(mass_block.get_center())
            spring.become(create_spring(wall.get_center(), mass_block.get_left()))
        
        system = VGroup(mass_block, mass_label, spring)
        system.add_updater(update_system)
        
        self.wait(5)
        system.remove_updater(update_system)
        
        self.wait(1)