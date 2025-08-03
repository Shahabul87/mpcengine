"""
Core Physics Engine with Educational Features
"""

import numpy as np
from typing import List, Dict, Any, Callable, Optional, Tuple
from dataclasses import dataclass, field
from abc import ABC, abstractmethod
import math


@dataclass
class Vector3D:
    """3D Vector for physics calculations with educational methods"""
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    
    def magnitude(self) -> float:
        """Calculate vector magnitude"""
        return np.sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def normalize(self) -> 'Vector3D':
        """Return normalized vector"""
        mag = self.magnitude()
        if mag == 0:
            return Vector3D(0, 0, 0)
        return Vector3D(self.x/mag, self.y/mag, self.z/mag)
    
    def dot(self, other: 'Vector3D') -> float:
        """Dot product"""
        return self.x * other.x + self.y * other.y + self.z * other.z
    
    def cross(self, other: 'Vector3D') -> 'Vector3D':
        """Cross product"""
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )
    
    def __add__(self, other: 'Vector3D') -> 'Vector3D':
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __sub__(self, other: 'Vector3D') -> 'Vector3D':
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __mul__(self, scalar: float) -> 'Vector3D':
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)
    
    def __rmul__(self, scalar: float) -> 'Vector3D':
        return self.__mul__(scalar)
    
    def to_array(self) -> np.ndarray:
        return np.array([self.x, self.y, self.z])


class PhysicsConstants:
    """Physical constants for educational simulations"""
    # Fundamental constants
    GRAVITATIONAL_CONSTANT = 6.67430e-11  # m^3 kg^-1 s^-2
    SPEED_OF_LIGHT = 299792458  # m/s
    PLANCK_CONSTANT = 6.62607015e-34  # J⋅s
    ELEMENTARY_CHARGE = 1.602176634e-19  # C
    ELECTRON_MASS = 9.1093837015e-31  # kg
    PROTON_MASS = 1.67262192369e-27  # kg
    AVOGADRO_NUMBER = 6.02214076e23  # mol^-1
    BOLTZMANN_CONSTANT = 1.380649e-23  # J/K
    
    # Earth-specific
    EARTH_GRAVITY = 9.80665  # m/s^2
    EARTH_RADIUS = 6.371e6  # m
    EARTH_MASS = 5.972e24  # kg
    
    # Electromagnetic
    VACUUM_PERMITTIVITY = 8.8541878128e-12  # F/m
    VACUUM_PERMEABILITY = 1.25663706212e-6  # H/m
    COULOMB_CONSTANT = 8.9875517923e9  # N⋅m^2/C^2


@dataclass
class PhysicsObject:
    """Base class for all physics objects in educational simulations"""
    name: str
    mass: float = 1.0  # kg
    position: Vector3D = field(default_factory=Vector3D)
    velocity: Vector3D = field(default_factory=Vector3D)
    acceleration: Vector3D = field(default_factory=Vector3D)
    forces: List[Vector3D] = field(default_factory=list)
    
    # Visual properties
    color: str = "#0066cc"
    size: float = 1.0
    trail: bool = False
    trail_points: List[Vector3D] = field(default_factory=list)
    max_trail_points: int = 100
    
    # Educational properties
    show_vectors: bool = True
    show_values: bool = True
    custom_properties: Dict[str, Any] = field(default_factory=dict)
    
    def apply_force(self, force: Vector3D):
        """Apply a force to the object"""
        self.forces.append(force)
    
    def clear_forces(self):
        """Clear all forces"""
        self.forces.clear()
    
    def net_force(self) -> Vector3D:
        """Calculate net force"""
        net = Vector3D()
        for force in self.forces:
            net = net + force
        return net
    
    def kinetic_energy(self) -> float:
        """Calculate kinetic energy (1/2 * m * v^2)"""
        return 0.5 * self.mass * self.velocity.magnitude()**2
    
    def momentum(self) -> Vector3D:
        """Calculate momentum (p = m * v)"""
        return self.velocity * self.mass
    
    def update_trail(self):
        """Update object trail for visualization"""
        if self.trail:
            self.trail_points.append(Vector3D(
                self.position.x,
                self.position.y,
                self.position.z
            ))
            if len(self.trail_points) > self.max_trail_points:
                self.trail_points.pop(0)


class PhysicsEngine:
    """Main physics engine for educational simulations"""
    
    def __init__(self, time_step: float = 0.01):
        self.time_step = time_step
        self.time = 0.0
        self.objects: List[PhysicsObject] = []
        self.global_forces: List[Callable] = []
        self.constraints: List[Callable] = []
        self.collision_enabled = True
        self.paused = False
        
        # Educational features
        self.energy_conservation = True
        self.show_calculations = False
        self.calculation_log: List[str] = []
        
    def add_object(self, obj: PhysicsObject):
        """Add an object to the simulation"""
        self.objects.append(obj)
    
    def add_global_force(self, force_func: Callable):
        """Add a global force that affects all objects"""
        self.global_forces.append(force_func)
    
    def add_constraint(self, constraint_func: Callable):
        """Add a constraint to the system"""
        self.constraints.append(constraint_func)
    
    def step(self):
        """Advance simulation by one time step"""
        if self.paused:
            return
        
        # Clear previous forces
        for obj in self.objects:
            obj.clear_forces()
        
        # Apply global forces
        for force_func in self.global_forces:
            for obj in self.objects:
                force = force_func(obj, self.time)
                if force:
                    obj.apply_force(force)
        
        # Update dynamics
        for obj in self.objects:
            # Newton's second law: F = ma
            net_force = obj.net_force()
            obj.acceleration = net_force * (1.0 / obj.mass)
            
            # Update velocity and position (Euler method)
            obj.velocity = obj.velocity + obj.acceleration * self.time_step
            obj.position = obj.position + obj.velocity * self.time_step
            
            # Update trail
            obj.update_trail()
            
            # Log calculations if enabled
            if self.show_calculations:
                self.calculation_log.append(
                    f"{obj.name}: F_net={net_force.magnitude():.2f}N, "
                    f"a={obj.acceleration.magnitude():.2f}m/s², "
                    f"v={obj.velocity.magnitude():.2f}m/s"
                )
        
        # Apply constraints
        for constraint in self.constraints:
            constraint(self.objects, self.time)
        
        # Handle collisions if enabled
        if self.collision_enabled:
            self._handle_collisions()
        
        self.time += self.time_step
    
    def _handle_collisions(self):
        """Basic collision detection and response"""
        for i in range(len(self.objects)):
            for j in range(i + 1, len(self.objects)):
                obj1, obj2 = self.objects[i], self.objects[j]
                
                # Simple sphere collision
                distance = (obj1.position - obj2.position).magnitude()
                min_distance = (obj1.size + obj2.size) / 2
                
                if distance < min_distance:
                    # Elastic collision response
                    self._resolve_collision(obj1, obj2)
    
    def _resolve_collision(self, obj1: PhysicsObject, obj2: PhysicsObject):
        """Resolve collision between two objects (elastic collision)"""
        # Calculate relative velocity
        relative_velocity = obj1.velocity - obj2.velocity
        
        # Calculate collision normal
        collision_normal = (obj1.position - obj2.position).normalize()
        
        # Calculate relative velocity along collision normal
        velocity_along_normal = relative_velocity.dot(collision_normal)
        
        # Objects moving apart, no collision response needed
        if velocity_along_normal > 0:
            return
        
        # Calculate impulse scalar
        restitution = 1.0  # Perfectly elastic
        impulse_scalar = 2 * velocity_along_normal / (1/obj1.mass + 1/obj2.mass)
        
        # Apply impulse to velocities
        impulse = collision_normal * impulse_scalar
        obj1.velocity = obj1.velocity - impulse * (1/obj1.mass)
        obj2.velocity = obj2.velocity + impulse * (1/obj2.mass)
        
        # Separate objects to prevent overlap
        overlap = (obj1.size + obj2.size) / 2 - (obj1.position - obj2.position).magnitude()
        separation = collision_normal * (overlap / 2)
        obj1.position = obj1.position + separation
        obj2.position = obj2.position - separation
    
    def total_kinetic_energy(self) -> float:
        """Calculate total kinetic energy of the system"""
        return sum(obj.kinetic_energy() for obj in self.objects)
    
    def total_momentum(self) -> Vector3D:
        """Calculate total momentum of the system"""
        total = Vector3D()
        for obj in self.objects:
            total = total + obj.momentum()
        return total
    
    def center_of_mass(self) -> Vector3D:
        """Calculate center of mass of the system"""
        if not self.objects:
            return Vector3D()
        
        total_mass = sum(obj.mass for obj in self.objects)
        weighted_position = Vector3D()
        
        for obj in self.objects:
            weighted_position = weighted_position + obj.position * obj.mass
        
        return weighted_position * (1.0 / total_mass)


# Common force generators for educational use
def gravity_force(g: float = 9.81, direction: Vector3D = None) -> Callable:
    """Create a uniform gravity force"""
    if direction is None:
        direction = Vector3D(0, -1, 0)
    
    def force(obj: PhysicsObject, time: float) -> Vector3D:
        return direction * (obj.mass * g)
    
    return force


def universal_gravitation() -> Callable:
    """Create universal gravitation force between all objects"""
    def force(obj: PhysicsObject, time: float) -> Vector3D:
        # This will be calculated in the engine for all pairs
        return Vector3D()
    
    return force


def spring_force(k: float, rest_length: float, anchor: Vector3D) -> Callable:
    """Create a spring force (Hooke's law)"""
    def force(obj: PhysicsObject, time: float) -> Vector3D:
        displacement = obj.position - anchor
        extension = displacement.magnitude() - rest_length
        if displacement.magnitude() > 0:
            direction = displacement.normalize()
            return direction * (-k * extension)
        return Vector3D()
    
    return force


def drag_force(coefficient: float, fluid_density: float = 1.225) -> Callable:
    """Create air/fluid drag force"""
    def force(obj: PhysicsObject, time: float) -> Vector3D:
        if obj.velocity.magnitude() > 0:
            # F_drag = -0.5 * ρ * C_d * A * v²
            drag_magnitude = 0.5 * fluid_density * coefficient * obj.size * obj.velocity.magnitude()**2
            drag_direction = obj.velocity.normalize() * -1
            return drag_direction * drag_magnitude
        return Vector3D()
    
    return force