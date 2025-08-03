"""
Educational Physics Animations
Comprehensive physics simulations for school to university level
"""

from manim import *
import numpy as np
from ...physics_engine import (
    PhysicsEngine, MechanicsEngine, WaveEngine, ElectromagneticsEngine,
    ThermodynamicsEngine, OpticsEngine, Vector3D, PhysicsConstants,
    Projectile, Pendulum, Spring, WaveSource, ChargedParticle, Ray
)


class ProjectileMotion(Scene):
    """Projectile motion with customizable parameters"""
    
    def construct(self):
        # Get parameters
        initial_velocity = self.camera.frame_width * 2  # Scale with scene
        launch_angle = 45  # degrees
        gravity = 9.81
        show_vectors = True
        show_trajectory = True
        
        # Create physics engine
        engine = MechanicsEngine(time_step=0.01)
        
        # Add projectile
        projectile = engine.add_projectile(
            name="Ball",
            initial_velocity=initial_velocity,
            launch_angle=launch_angle,
            position=Vector3D(-self.camera.frame_width/2 + 1, -self.camera.frame_height/2 + 1, 0)
        )
        
        # Add gravity
        engine.add_global_force(engine.gravity_force(gravity))
        
        # Create visual elements
        ball = Circle(radius=0.2, color=BLUE, fill_opacity=1)
        ball.move_to(np.array([projectile.position.x, projectile.position.y, 0]))
        
        # Velocity vector
        velocity_arrow = Arrow(ORIGIN, RIGHT, color=GREEN)
        
        # Trajectory path
        trajectory = VMobject(color=YELLOW)
        trajectory.set_points_as_corners([ball.get_center()])
        
        # Info text
        info = VGroup(
            Text(f"Launch angle: {launch_angle}°", font_size=24),
            Text(f"Initial velocity: {initial_velocity:.1f} m/s", font_size=24),
            Text(f"Range: {projectile.range():.1f} m", font_size=24),
            Text(f"Max height: {projectile.max_height():.1f} m", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UL)
        
        # Add to scene
        self.add(ball, info)
        if show_vectors:
            self.add(velocity_arrow)
        if show_trajectory:
            self.add(trajectory)
        
        # Animation loop
        dt = 0.01
        while projectile.position.y >= -self.camera.frame_height/2 + 1:
            engine.step()
            
            # Update ball position
            ball.move_to(np.array([projectile.position.x, projectile.position.y, 0]))
            
            # Update velocity vector
            if show_vectors:
                velocity_arrow.put_start_and_end_on(
                    ball.get_center(),
                    ball.get_center() + np.array([
                        projectile.velocity.x * 0.1,
                        projectile.velocity.y * 0.1,
                        0
                    ])
                )
            
            # Update trajectory
            if show_trajectory:
                trajectory.add_points_as_corners([ball.get_center()])
            
            self.wait(dt)


class SimplePendulum(Scene):
    """Simple pendulum with small angle approximation comparison"""
    
    def construct(self):
        # Parameters
        length = 3.0
        initial_angle = 30  # degrees
        damping = 0.0
        small_angle_approx = False
        
        # Create physics engine
        engine = MechanicsEngine(time_step=0.001)
        
        # Add pendulum
        pendulum = engine.add_pendulum(
            name="Pendulum",
            length=length,
            initial_angle=initial_angle,
            damping=damping
        )
        pendulum.small_angle_approx = small_angle_approx
        
        # Visual elements
        pivot = Dot(ORIGIN, color=WHITE)
        bob = Circle(radius=0.2, color=RED, fill_opacity=1)
        string = Line(ORIGIN, bob.get_center(), color=WHITE)
        
        # Period text
        period_text = Text(f"Period: {pendulum.period():.3f} s", font_size=24).to_corner(UR)
        
        # Energy display
        energy_text = VGroup(
            Text("Kinetic Energy:", font_size=20),
            Text("Potential Energy:", font_size=20),
            Text("Total Energy:", font_size=20)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(period_text, DOWN)
        
        self.add(pivot, string, bob, period_text, energy_text)
        
        # Animation
        dt = 0.01
        for _ in range(500):
            engine.step()
            
            # Update visuals
            bob_pos = np.array([pendulum.position.x, pendulum.position.y, 0])
            bob.move_to(bob_pos)
            string.put_start_and_end_on(ORIGIN, bob_pos)
            
            # Update energy display
            ke = pendulum.kinetic_energy()
            pe = pendulum.mass * 9.81 * (length - pendulum.position.y)
            total_e = ke + pe
            
            energy_text[0].become(Text(f"KE: {ke:.3f} J", font_size=20))
            energy_text[1].become(Text(f"PE: {pe:.3f} J", font_size=20))
            energy_text[2].become(Text(f"Total: {total_e:.3f} J", font_size=20))
            energy_text.arrange(DOWN, aligned_edge=LEFT).next_to(period_text, DOWN)
            
            self.wait(dt)


class WaveInterference(Scene):
    """Double slit interference pattern"""
    
    def construct(self):
        # Parameters
        wavelength = 0.5
        slit_separation = 2.0
        screen_distance = 10.0
        
        # Create wave engine
        engine = WaveEngine(time_step=0.01)
        medium = engine.create_ripple_tank(size=100, wave_speed=2.0)
        
        # Add double slit
        source1, source2 = engine.add_double_slit(
            medium,
            slit_separation=slit_separation,
            slit_width=0.5,
            barrier_position=20.0
        )
        
        # Create visualization grid
        grid_size = 50
        pixels = VGroup()
        for i in range(grid_size):
            for j in range(grid_size):
                pixel = Square(side_length=0.1, stroke_width=0)
                pixel.move_to(np.array([
                    i * 0.12 - 3,
                    j * 0.12 - 3,
                    0
                ]))
                pixels.add(pixel)
        
        self.add(pixels)
        
        # Animation
        for _ in range(200):
            engine.step()
            
            # Update visualization
            for idx, pixel in enumerate(pixels):
                i = idx // grid_size
                j = idx % grid_size
                
                # Map to medium coordinates
                x = int(i * medium.size_x / grid_size)
                y = int(j * medium.size_y / grid_size)
                
                # Get amplitude and map to color
                amplitude = medium.amplitude[y, x]
                intensity = abs(amplitude)
                color = interpolate_color(BLUE, RED, intensity)
                pixel.set_fill(color, opacity=0.8)
            
            self.wait(0.05)


class ElectricFieldVisualization(Scene):
    """Electric field lines and equipotential surfaces"""
    
    def construct(self):
        # Create electromagnetics engine
        engine = ElectromagneticsEngine()
        
        # Add charges
        charge1 = engine.add_charge(
            charge=1e-9,  # 1 nC
            position=Vector3D(-2, 0, 0)
        )
        charge2 = engine.add_charge(
            charge=-1e-9,  # -1 nC
            position=Vector3D(2, 0, 0)
        )
        
        # Visual representations
        pos_charge = Circle(radius=0.3, color=RED, fill_opacity=1).shift(LEFT * 2)
        neg_charge = Circle(radius=0.3, color=BLUE, fill_opacity=1).shift(RIGHT * 2)
        
        # Create field lines
        field_lines = VGroup()
        num_lines = 12
        
        for i in range(num_lines):
            angle = i * 2 * PI / num_lines
            start_point = np.array([-2 + 0.3 * np.cos(angle), 0.3 * np.sin(angle), 0])
            
            # Trace field line
            points = [start_point]
            current_pos = Vector3D(start_point[0], start_point[1], 0)
            
            for _ in range(100):
                E_field = charge1.electric_field_at(current_pos) + charge2.electric_field_at(current_pos)
                if E_field.magnitude() < 0.1:
                    break
                
                step = E_field.normalize() * 0.1
                current_pos = current_pos + step
                points.append(np.array([current_pos.x, current_pos.y, 0]))
                
                # Check if near negative charge
                if (current_pos - charge2.position).magnitude() < 0.3:
                    break
            
            if len(points) > 2:
                line = VMobject(color=YELLOW)
                line.set_points_as_corners(points)
                field_lines.add(line)
        
        # Add equipotential lines
        equipotentials = VGroup()
        potentials = [0.5, 1.0, 2.0, 5.0]  # Volts
        
        for V in potentials:
            points = []
            for x in np.linspace(-4, 4, 100):
                for y in np.linspace(-3, 3, 100):
                    point = Vector3D(x, y, 0)
                    potential = charge1.electric_potential_at(point) + charge2.electric_potential_at(point)
                    
                    if abs(potential - V) < 0.05:
                        points.append(np.array([x, y, 0]))
            
            if points:
                equipotential = VMobject(color=GREEN, stroke_width=1)
                equipotential.set_points_as_corners(points)
                equipotentials.add(equipotential)
        
        # Labels
        pos_label = Text("+", font_size=24).move_to(pos_charge)
        neg_label = Text("−", font_size=24).move_to(neg_charge)
        
        self.add(pos_charge, neg_charge, pos_label, neg_label)
        self.play(Create(field_lines), run_time=3)
        self.play(Create(equipotentials), run_time=2)
        self.wait(2)


class IdealGasSimulation(Scene):
    """Kinetic theory of gases visualization"""
    
    def construct(self):
        # Create thermodynamics engine
        engine = ThermodynamicsEngine(time_step=0.001)
        
        # Create container
        container = IdealGasContainer(
            width=6, height=4, depth=1,
            temperature=300,
            num_particles=50
        )
        
        # Add particles
        particles = engine.create_ideal_gas(container)
        
        # Visual container
        box = Rectangle(width=6, height=4, color=WHITE)
        
        # Particle visuals
        particle_dots = VGroup()
        for particle in particles:
            dot = Dot(
                point=np.array([
                    particle.position.x - 3,
                    particle.position.y - 2,
                    0
                ]),
                radius=0.05,
                color=BLUE
            )
            particle_dots.add(dot)
        
        # Temperature and pressure display
        info_text = VGroup(
            Text(f"Temperature: {container.temperature:.1f} K", font_size=20),
            Text(f"Pressure: {container.pressure:.0f} Pa", font_size=20),
            Text(f"Volume: {container.volume:.1f} m³", font_size=20)
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UR)
        
        self.add(box, particle_dots, info_text)
        
        # Animation
        for _ in range(500):
            engine.step()
            
            # Update particle positions
            for i, (particle, dot) in enumerate(zip(particles, particle_dots)):
                dot.move_to(np.array([
                    particle.position.x - 3,
                    particle.position.y - 2,
                    0
                ]))
            
            # Update info
            info_text[0].become(Text(f"Temperature: {container.temperature:.1f} K", font_size=20))
            info_text[1].become(Text(f"Pressure: {container.pressure:.0f} Pa", font_size=20))
            info_text.arrange(DOWN, aligned_edge=LEFT).to_corner(UR)
            
            self.wait(0.02)


class RayOptics(Scene):
    """Ray tracing through lenses"""
    
    def construct(self):
        # Create optics engine
        engine = OpticsEngine()
        
        # Create converging lens
        lens = Lens(
            position=Vector3D(0, 0, 0),
            normal=Vector3D(1, 0, 0),
            focal_length=2.0,
            lens_type="convex"
        )
        engine.add_optical_element(lens)
        
        # Visual lens
        lens_visual = VGroup(
            Arc(start_angle=-PI/3, angle=2*PI/3, radius=2),
            Arc(start_angle=2*PI/3, angle=2*PI/3, radius=2)
        ).set_stroke(BLUE, width=3)
        
        # Focal points
        f1 = Dot(LEFT * 2, color=YELLOW)
        f2 = Dot(RIGHT * 2, color=YELLOW)
        
        # Create rays
        rays = []
        for y in np.linspace(-1.5, 1.5, 5):
            ray = Ray(
                origin=Vector3D(-4, y, 0),
                direction=Vector3D(1, 0, 0),
                wavelength=550e-9
            )
            rays.append(ray)
            engine.add_ray(ray)
        
        # Trace rays
        ray_paths = VGroup()
        for ray in rays:
            path = engine.trace_ray(ray)
            
            # Convert to visual path
            points = [np.array([p.x, p.y, 0]) for p in path]
            ray_visual = VMobject(color=RED)
            ray_visual.set_points_as_corners(points)
            ray_paths.add(ray_visual)
        
        # Labels
        focal_label = Text("F", font_size=20).next_to(f2, DOWN)
        
        self.add(lens_visual, f1, f2, focal_label)
        self.play(Create(ray_paths), run_time=3)
        self.wait(2)


# Register all physics scenes
PHYSICS_SCENES = {
    "projectile_motion": {
        "class": ProjectileMotion,
        "name": "Projectile Motion",
        "description": "Customizable projectile motion with vectors and trajectory",
        "parameters": [
            {"name": "initial_velocity", "type": "float", "default": 20.0, "min": 5, "max": 50, "description": "Initial velocity (m/s)"},
            {"name": "launch_angle", "type": "float", "default": 45.0, "min": 0, "max": 90, "description": "Launch angle (degrees)"},
            {"name": "gravity", "type": "float", "default": 9.81, "min": 0.1, "max": 20, "description": "Gravitational acceleration (m/s²)"},
            {"name": "show_vectors", "type": "boolean", "default": True, "description": "Show velocity vectors"},
            {"name": "show_trajectory", "type": "boolean", "default": True, "description": "Show trajectory path"}
        ]
    },
    "simple_pendulum": {
        "class": SimplePendulum,
        "name": "Simple Pendulum",
        "description": "Pendulum motion with energy visualization",
        "parameters": [
            {"name": "length", "type": "float", "default": 3.0, "min": 0.5, "max": 5, "description": "Pendulum length (m)"},
            {"name": "initial_angle", "type": "float", "default": 30.0, "min": 5, "max": 90, "description": "Initial angle (degrees)"},
            {"name": "damping", "type": "float", "default": 0.0, "min": 0, "max": 0.5, "description": "Damping coefficient"},
            {"name": "small_angle_approx", "type": "boolean", "default": False, "description": "Use small angle approximation"}
        ]
    },
    "wave_interference": {
        "class": WaveInterference,
        "name": "Wave Interference",
        "description": "Double slit interference pattern",
        "parameters": [
            {"name": "wavelength", "type": "float", "default": 0.5, "min": 0.1, "max": 2, "description": "Wavelength (m)"},
            {"name": "slit_separation", "type": "float", "default": 2.0, "min": 0.5, "max": 5, "description": "Slit separation (m)"},
            {"name": "screen_distance", "type": "float", "default": 10.0, "min": 5, "max": 20, "description": "Screen distance (m)"}
        ]
    },
    "electric_field": {
        "class": ElectricFieldVisualization,
        "name": "Electric Field",
        "description": "Electric field lines and equipotentials",
        "parameters": [
            {"name": "charge1", "type": "float", "default": 1.0, "min": -5, "max": 5, "description": "First charge (nC)"},
            {"name": "charge2", "type": "float", "default": -1.0, "min": -5, "max": 5, "description": "Second charge (nC)"},
            {"name": "separation", "type": "float", "default": 4.0, "min": 2, "max": 8, "description": "Charge separation (m)"}
        ]
    },
    "ideal_gas": {
        "class": IdealGasSimulation,
        "name": "Ideal Gas",
        "description": "Kinetic theory of gases visualization",
        "parameters": [
            {"name": "temperature", "type": "float", "default": 300, "min": 100, "max": 600, "description": "Temperature (K)"},
            {"name": "num_particles", "type": "number", "default": 50, "min": 10, "max": 200, "description": "Number of particles"},
            {"name": "container_volume", "type": "float", "default": 24.0, "min": 10, "max": 100, "description": "Container volume (m³)"}
        ]
    },
    "ray_optics": {
        "class": RayOptics,
        "name": "Ray Optics",
        "description": "Ray tracing through optical elements",
        "parameters": [
            {"name": "lens_type", "type": "string", "default": "convex", "description": "Type of lens (convex/concave)"},
            {"name": "focal_length", "type": "float", "default": 2.0, "min": 0.5, "max": 5, "description": "Focal length (m)"},
            {"name": "num_rays", "type": "number", "default": 5, "min": 1, "max": 10, "description": "Number of rays"}
        ]
    }
}