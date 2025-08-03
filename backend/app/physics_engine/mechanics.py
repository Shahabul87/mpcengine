"""
Mechanics Module - Kinematics, Dynamics, and Collisions
Educational simulations for school to university level
"""

import numpy as np
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from .core import PhysicsEngine, PhysicsObject, Vector3D, PhysicsConstants
import math


@dataclass
class Projectile(PhysicsObject):
    """Projectile motion object with educational features"""
    initial_velocity: float = 0.0
    launch_angle: float = 45.0  # degrees
    show_trajectory: bool = True
    
    def __post_init__(self):
        # Convert launch angle to radians and set initial velocity
        angle_rad = math.radians(self.launch_angle)
        self.velocity = Vector3D(
            self.initial_velocity * math.cos(angle_rad),
            self.initial_velocity * math.sin(angle_rad),
            0
        )
        self.trail = True
    
    def range(self, g: float = 9.81) -> float:
        """Calculate theoretical range for projectile motion"""
        angle_rad = math.radians(self.launch_angle)
        return (self.initial_velocity**2 * math.sin(2 * angle_rad)) / g
    
    def max_height(self, g: float = 9.81) -> float:
        """Calculate theoretical maximum height"""
        angle_rad = math.radians(self.launch_angle)
        return (self.initial_velocity**2 * math.sin(angle_rad)**2) / (2 * g)
    
    def time_of_flight(self, g: float = 9.81) -> float:
        """Calculate theoretical time of flight"""
        angle_rad = math.radians(self.launch_angle)
        return (2 * self.initial_velocity * math.sin(angle_rad)) / g


@dataclass
class Pendulum(PhysicsObject):
    """Simple pendulum with small angle approximation option"""
    length: float = 1.0  # meters
    angle: float = 30.0  # degrees from vertical
    angular_velocity: float = 0.0  # rad/s
    damping: float = 0.0  # damping coefficient
    small_angle_approx: bool = False
    
    def __post_init__(self):
        # Set initial position based on angle
        angle_rad = math.radians(self.angle)
        self.position = Vector3D(
            self.length * math.sin(angle_rad),
            -self.length * math.cos(angle_rad),
            0
        )
        self.trail = True
    
    def period(self, g: float = 9.81) -> float:
        """Calculate theoretical period"""
        if self.small_angle_approx:
            return 2 * math.pi * math.sqrt(self.length / g)
        else:
            # More accurate for large angles (using elliptic integral approximation)
            angle_rad = math.radians(self.angle)
            correction = 1 + (1/16) * angle_rad**2 + (11/3072) * angle_rad**4
            return 2 * math.pi * math.sqrt(self.length / g) * correction
    
    def update_position(self):
        """Update position based on current angle"""
        self.position = Vector3D(
            self.length * math.sin(self.angle),
            -self.length * math.cos(self.angle),
            0
        )


@dataclass
class Spring(PhysicsObject):
    """Mass-spring system for oscillation studies"""
    spring_constant: float = 10.0  # N/m
    rest_length: float = 1.0  # meters
    equilibrium_position: Vector3D = field(default_factory=lambda: Vector3D(0, 0, 0))
    orientation: str = "vertical"  # "vertical" or "horizontal"
    
    def frequency(self) -> float:
        """Natural frequency of oscillation"""
        return math.sqrt(self.spring_constant / self.mass) / (2 * math.pi)
    
    def period(self) -> float:
        """Period of oscillation"""
        return 2 * math.pi * math.sqrt(self.mass / self.spring_constant)
    
    def potential_energy(self) -> float:
        """Elastic potential energy"""
        displacement = (self.position - self.equilibrium_position).magnitude()
        return 0.5 * self.spring_constant * displacement**2


@dataclass
class RigidBody(PhysicsObject):
    """Rigid body with rotational dynamics"""
    angle: float = 0.0  # radians
    angular_velocity: float = 0.0  # rad/s
    angular_acceleration: float = 0.0  # rad/s²
    moment_of_inertia: float = 1.0  # kg⋅m²
    torques: List[float] = field(default_factory=list)
    shape: str = "rectangle"  # "rectangle", "circle", "custom"
    dimensions: Dict[str, float] = field(default_factory=lambda: {"width": 1.0, "height": 1.0})
    
    def apply_torque(self, torque: float):
        """Apply a torque to the rigid body"""
        self.torques.append(torque)
    
    def net_torque(self) -> float:
        """Calculate net torque"""
        return sum(self.torques)
    
    def rotational_kinetic_energy(self) -> float:
        """Calculate rotational kinetic energy"""
        return 0.5 * self.moment_of_inertia * self.angular_velocity**2
    
    def angular_momentum(self) -> float:
        """Calculate angular momentum"""
        return self.moment_of_inertia * self.angular_velocity
    
    def update_rotation(self, dt: float):
        """Update rotational motion"""
        # τ = I⋅α
        net_torque = self.net_torque()
        self.angular_acceleration = net_torque / self.moment_of_inertia
        
        # Update angular velocity and angle
        self.angular_velocity += self.angular_acceleration * dt
        self.angle += self.angular_velocity * dt
        
        # Clear torques for next step
        self.torques.clear()


class MechanicsEngine(PhysicsEngine):
    """Extended physics engine for mechanics simulations"""
    
    def __init__(self, time_step: float = 0.01):
        super().__init__(time_step)
        self.friction_enabled = True
        self.air_resistance_enabled = True
        
    def add_projectile(self, name: str, initial_velocity: float, 
                      launch_angle: float, position: Vector3D = None) -> Projectile:
        """Add a projectile to the simulation"""
        if position is None:
            position = Vector3D(0, 0, 0)
        
        projectile = Projectile(
            name=name,
            mass=1.0,
            position=position,
            initial_velocity=initial_velocity,
            launch_angle=launch_angle
        )
        self.add_object(projectile)
        return projectile
    
    def add_pendulum(self, name: str, length: float, initial_angle: float,
                    mass: float = 1.0, damping: float = 0.0) -> Pendulum:
        """Add a pendulum to the simulation"""
        pendulum = Pendulum(
            name=name,
            mass=mass,
            length=length,
            angle=initial_angle,
            damping=damping
        )
        self.add_object(pendulum)
        return pendulum
    
    def add_spring(self, name: str, spring_constant: float,
                  mass: float = 1.0, initial_displacement: float = 0.1) -> Spring:
        """Add a mass-spring system"""
        spring = Spring(
            name=name,
            mass=mass,
            spring_constant=spring_constant,
            position=Vector3D(0, -initial_displacement, 0)
        )
        self.add_object(spring)
        return spring
    
    def add_collision_demo(self, num_objects: int = 2):
        """Add objects for collision demonstration"""
        spacing = 3.0
        for i in range(num_objects):
            obj = PhysicsObject(
                name=f"Ball {i+1}",
                mass=1.0 + i * 0.5,
                position=Vector3D(i * spacing - (num_objects-1) * spacing/2, 0, 0),
                velocity=Vector3D((-1)**i * 2, 0, 0),
                size=0.5
            )
            self.add_object(obj)
    
    def step(self):
        """Enhanced step function for mechanics simulations"""
        if self.paused:
            return
        
        # Handle special mechanics objects
        for obj in self.objects:
            if isinstance(obj, Pendulum):
                self._update_pendulum(obj)
            elif isinstance(obj, Spring):
                self._update_spring(obj)
            elif isinstance(obj, RigidBody):
                obj.update_rotation(self.time_step)
        
        # Call parent step
        super().step()
    
    def _update_pendulum(self, pendulum: Pendulum):
        """Update pendulum physics"""
        g = PhysicsConstants.EARTH_GRAVITY
        
        if pendulum.small_angle_approx:
            # Simple harmonic motion approximation
            angular_acceleration = -(g / pendulum.length) * pendulum.angle
        else:
            # Full nonlinear equation
            angular_acceleration = -(g / pendulum.length) * math.sin(pendulum.angle)
        
        # Add damping
        angular_acceleration -= pendulum.damping * pendulum.angular_velocity
        
        # Update angular motion
        pendulum.angular_velocity += angular_acceleration * self.time_step
        pendulum.angle += pendulum.angular_velocity * self.time_step
        
        # Update cartesian position
        pendulum.position = Vector3D(
            pendulum.length * math.sin(pendulum.angle),
            -pendulum.length * math.cos(pendulum.angle),
            0
        )
        
        # Update velocity for kinetic energy calculations
        pendulum.velocity = Vector3D(
            pendulum.length * pendulum.angular_velocity * math.cos(pendulum.angle),
            pendulum.length * pendulum.angular_velocity * math.sin(pendulum.angle),
            0
        )
    
    def _update_spring(self, spring: Spring):
        """Update spring physics"""
        # Hooke's law: F = -kx
        displacement = spring.position - spring.equilibrium_position
        spring_force = displacement * (-spring.spring_constant)
        spring.apply_force(spring_force)
        
        # Add damping if needed
        if hasattr(spring, 'damping') and spring.damping > 0:
            damping_force = spring.velocity * (-spring.damping)
            spring.apply_force(damping_force)
    
    def analyze_collision(self, obj1: PhysicsObject, obj2: PhysicsObject) -> Dict[str, float]:
        """Analyze collision between two objects"""
        # Initial values
        p1_initial = obj1.momentum()
        p2_initial = obj2.momentum()
        ke1_initial = obj1.kinetic_energy()
        ke2_initial = obj2.kinetic_energy()
        
        # Total initial values
        total_p_initial = p1_initial + p2_initial
        total_ke_initial = ke1_initial + ke2_initial
        
        return {
            "object1_momentum_initial": p1_initial.magnitude(),
            "object2_momentum_initial": p2_initial.magnitude(),
            "total_momentum_initial": total_p_initial.magnitude(),
            "object1_ke_initial": ke1_initial,
            "object2_ke_initial": ke2_initial,
            "total_ke_initial": total_ke_initial,
            "coefficient_of_restitution": 1.0  # Elastic collision
        }


# Educational helper functions
def calculate_trajectory(v0: float, angle: float, g: float = 9.81, 
                        num_points: int = 100) -> List[Tuple[float, float]]:
    """Calculate projectile trajectory points for visualization"""
    angle_rad = math.radians(angle)
    vx = v0 * math.cos(angle_rad)
    vy = v0 * math.sin(angle_rad)
    
    # Time of flight
    t_max = 2 * vy / g
    
    points = []
    for i in range(num_points):
        t = i * t_max / (num_points - 1)
        x = vx * t
        y = vy * t - 0.5 * g * t**2
        if y >= 0:  # Only points above ground
            points.append((x, y))
    
    return points


def moment_of_inertia(shape: str, mass: float, **dimensions) -> float:
    """Calculate moment of inertia for common shapes"""
    if shape == "disk":
        radius = dimensions.get("radius", 1.0)
        return 0.5 * mass * radius**2
    elif shape == "sphere":
        radius = dimensions.get("radius", 1.0)
        return (2/5) * mass * radius**2
    elif shape == "rod_center":
        length = dimensions.get("length", 1.0)
        return (1/12) * mass * length**2
    elif shape == "rod_end":
        length = dimensions.get("length", 1.0)
        return (1/3) * mass * length**2
    elif shape == "rectangle":
        width = dimensions.get("width", 1.0)
        height = dimensions.get("height", 1.0)
        return (1/12) * mass * (width**2 + height**2)
    else:
        return mass  # Default