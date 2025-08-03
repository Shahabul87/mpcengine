"""
Electromagnetics Module
Electric fields, magnetic fields, and electromagnetic waves
"""

import numpy as np
from typing import List, Tuple, Optional, Callable
from dataclasses import dataclass, field
from .core import PhysicsEngine, PhysicsObject, Vector3D, PhysicsConstants
import math


@dataclass
class ChargedParticle(PhysicsObject):
    """Charged particle for electromagnetic simulations"""
    charge: float = 1.602e-19  # Elementary charge (C)
    show_field_lines: bool = True
    trail_in_field: bool = True
    
    def electric_field_at(self, point: Vector3D) -> Vector3D:
        """Calculate electric field at a point due to this charge"""
        r = point - self.position
        distance = r.magnitude()
        
        if distance < 1e-10:  # Avoid division by zero
            return Vector3D()
        
        # E = k * q / r² * r_hat
        k = PhysicsConstants.COULOMB_CONSTANT
        magnitude = k * self.charge / (distance ** 2)
        direction = r.normalize()
        
        return direction * magnitude
    
    def electric_potential_at(self, point: Vector3D) -> float:
        """Calculate electric potential at a point"""
        distance = (point - self.position).magnitude()
        
        if distance < 1e-10:
            return float('inf') if self.charge > 0 else float('-inf')
        
        # V = k * q / r
        k = PhysicsConstants.COULOMB_CONSTANT
        return k * self.charge / distance
    
    def magnetic_field_at(self, point: Vector3D) -> Vector3D:
        """Calculate magnetic field at a point due to moving charge"""
        if self.velocity.magnitude() < 1e-10:
            return Vector3D()
        
        r = point - self.position
        distance = r.magnitude()
        
        if distance < 1e-10:
            return Vector3D()
        
        # B = μ₀/4π * q * v × r / r³
        mu_0 = PhysicsConstants.VACUUM_PERMEABILITY
        cross_product = self.velocity.cross(r)
        magnitude = (mu_0 / (4 * math.pi)) * self.charge / (distance ** 3)
        
        return cross_product * magnitude


@dataclass
class CurrentLoop(PhysicsObject):
    """Current loop for magnetic field generation"""
    radius: float = 1.0  # meters
    current: float = 1.0  # amperes
    normal: Vector3D = field(default_factory=lambda: Vector3D(0, 0, 1))
    num_segments: int = 50
    
    def magnetic_field_at_center(self) -> Vector3D:
        """Magnetic field at the center of the loop"""
        # B = μ₀ * I / (2 * R)
        mu_0 = PhysicsConstants.VACUUM_PERMEABILITY
        magnitude = mu_0 * self.current / (2 * self.radius)
        return self.normal * magnitude
    
    def magnetic_dipole_moment(self) -> Vector3D:
        """Magnetic dipole moment of the loop"""
        area = math.pi * self.radius ** 2
        return self.normal * (self.current * area)


@dataclass
class ElectricDipole(PhysicsObject):
    """Electric dipole (two opposite charges)"""
    charge_magnitude: float = 1.602e-19  # C
    separation: float = 1e-9  # meters
    orientation: Vector3D = field(default_factory=lambda: Vector3D(1, 0, 0))
    
    def dipole_moment(self) -> Vector3D:
        """Electric dipole moment p = q * d"""
        return self.orientation.normalize() * (self.charge_magnitude * self.separation)
    
    def electric_field_at(self, point: Vector3D) -> Vector3D:
        """Electric field due to dipole (far field approximation)"""
        r = point - self.position
        distance = r.magnitude()
        
        if distance < self.separation * 10:  # Near field - use exact calculation
            # Calculate from individual charges
            pos_charge_pos = self.position + self.orientation.normalize() * (self.separation / 2)
            neg_charge_pos = self.position - self.orientation.normalize() * (self.separation / 2)
            
            # Field from positive charge
            r_pos = point - pos_charge_pos
            E_pos = r_pos.normalize() * (PhysicsConstants.COULOMB_CONSTANT * 
                                         self.charge_magnitude / r_pos.magnitude()**2)
            
            # Field from negative charge
            r_neg = point - neg_charge_pos
            E_neg = r_neg.normalize() * (-PhysicsConstants.COULOMB_CONSTANT * 
                                         self.charge_magnitude / r_neg.magnitude()**2)
            
            return E_pos + E_neg
        else:
            # Far field approximation
            p = self.dipole_moment()
            k = PhysicsConstants.COULOMB_CONSTANT
            
            # E = k / r³ * [3(p·r̂)r̂ - p]
            r_hat = r.normalize()
            p_dot_r = p.dot(r_hat)
            
            term1 = r_hat * (3 * p_dot_r)
            term2 = p
            
            return (term1 - term2) * (k / distance**3)


@dataclass
class Capacitor(PhysicsObject):
    """Parallel plate capacitor"""
    plate_area: float = 0.01  # m²
    separation: float = 0.001  # m
    voltage: float = 0.0  # V
    dielectric_constant: float = 1.0  # relative permittivity
    
    def capacitance(self) -> float:
        """Calculate capacitance C = ε₀ * εᵣ * A / d"""
        epsilon_0 = PhysicsConstants.VACUUM_PERMITTIVITY
        return epsilon_0 * self.dielectric_constant * self.plate_area / self.separation
    
    def charge(self) -> float:
        """Charge stored Q = C * V"""
        return self.capacitance() * self.voltage
    
    def energy_stored(self) -> float:
        """Energy stored U = 0.5 * C * V²"""
        return 0.5 * self.capacitance() * self.voltage ** 2
    
    def electric_field_inside(self) -> float:
        """Electric field between plates E = V / d"""
        return self.voltage / self.separation


@dataclass
class Solenoid(PhysicsObject):
    """Solenoid for magnetic field generation"""
    length: float = 0.1  # m
    radius: float = 0.01  # m
    turns: int = 1000
    current: float = 1.0  # A
    
    def magnetic_field_inside(self) -> float:
        """Magnetic field inside solenoid B = μ₀ * n * I"""
        mu_0 = PhysicsConstants.VACUUM_PERMEABILITY
        n = self.turns / self.length  # turns per unit length
        return mu_0 * n * self.current
    
    def inductance(self) -> float:
        """Self-inductance L = μ₀ * n² * V"""
        mu_0 = PhysicsConstants.VACUUM_PERMEABILITY
        n = self.turns / self.length
        volume = math.pi * self.radius**2 * self.length
        return mu_0 * n**2 * volume
    
    def energy_stored(self) -> float:
        """Magnetic energy U = 0.5 * L * I²"""
        return 0.5 * self.inductance() * self.current**2


class ElectromagneticsEngine(PhysicsEngine):
    """Engine for electromagnetic simulations"""
    
    def __init__(self, time_step: float = 1e-9):
        super().__init__(time_step)
        self.charges: List[ChargedParticle] = []
        self.electric_field_grid = None
        self.magnetic_field_grid = None
        self.grid_size = (50, 50, 50)
        self.grid_bounds = (-10, 10, -10, 10, -10, 10)  # x_min, x_max, y_min, y_max, z_min, z_max
        
    def add_charge(self, charge: float, position: Vector3D, 
                  velocity: Vector3D = None, mass: float = None) -> ChargedParticle:
        """Add a charged particle"""
        if velocity is None:
            velocity = Vector3D()
        
        if mass is None:
            # Determine mass based on charge
            if abs(charge - PhysicsConstants.ELEMENTARY_CHARGE) < 1e-20:
                mass = PhysicsConstants.PROTON_MASS
            elif abs(charge + PhysicsConstants.ELEMENTARY_CHARGE) < 1e-20:
                mass = PhysicsConstants.ELECTRON_MASS
            else:
                mass = 1e-27  # Default small mass
        
        particle = ChargedParticle(
            name=f"Charge {len(self.charges) + 1}",
            charge=charge,
            mass=mass,
            position=position,
            velocity=velocity
        )
        
        self.charges.append(particle)
        self.add_object(particle)
        return particle
    
    def add_dipole(self, position: Vector3D, separation: float = 1e-9,
                  charge: float = 1.602e-19) -> ElectricDipole:
        """Add an electric dipole"""
        dipole = ElectricDipole(
            name="Electric Dipole",
            position=position,
            charge_magnitude=charge,
            separation=separation
        )
        self.add_object(dipole)
        return dipole
    
    def create_uniform_electric_field(self, field_strength: float, 
                                    direction: Vector3D) -> Callable:
        """Create a uniform electric field"""
        E = direction.normalize() * field_strength
        
        def field_force(obj: PhysicsObject, time: float) -> Vector3D:
            if isinstance(obj, ChargedParticle):
                return E * obj.charge
            return Vector3D()
        
        self.add_global_force(field_force)
        return field_force
    
    def create_uniform_magnetic_field(self, field_strength: float,
                                    direction: Vector3D) -> Callable:
        """Create a uniform magnetic field"""
        B = direction.normalize() * field_strength
        
        def magnetic_force(obj: PhysicsObject, time: float) -> Vector3D:
            if isinstance(obj, ChargedParticle) and obj.velocity.magnitude() > 0:
                # F = q(v × B)
                return obj.velocity.cross(B) * obj.charge
            return Vector3D()
        
        self.add_global_force(magnetic_force)
        return magnetic_force
    
    def calculate_field_grid(self):
        """Calculate electric and magnetic field values on a grid"""
        nx, ny, nz = self.grid_size
        x_min, x_max, y_min, y_max, z_min, z_max = self.grid_bounds
        
        # Create grid points
        x = np.linspace(x_min, x_max, nx)
        y = np.linspace(y_min, y_max, ny)
        z = np.linspace(z_min, z_max, nz)
        
        # Initialize field arrays
        E_field = np.zeros((nx, ny, nz, 3))
        B_field = np.zeros((nx, ny, nz, 3))
        
        # Calculate fields at each grid point
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    point = Vector3D(x[i], y[j], z[k])
                    E_total = Vector3D()
                    B_total = Vector3D()
                    
                    # Sum contributions from all charges
                    for charge in self.charges:
                        E_total = E_total + charge.electric_field_at(point)
                        B_total = B_total + charge.magnetic_field_at(point)
                    
                    E_field[i, j, k] = E_total.to_array()
                    B_field[i, j, k] = B_total.to_array()
        
        self.electric_field_grid = E_field
        self.magnetic_field_grid = B_field
        
        return E_field, B_field
    
    def create_cathode_ray_tube(self):
        """Create a simple cathode ray tube simulation"""
        # Electron gun
        for i in range(10):
            electron = self.add_charge(
                charge=-PhysicsConstants.ELEMENTARY_CHARGE,
                position=Vector3D(-5, 0, 0),
                velocity=Vector3D(1000, 0, 0),  # Initial velocity
                mass=PhysicsConstants.ELECTRON_MASS
            )
            electron.trail = True
        
        # Deflection plates (capacitor)
        def deflection_field(obj: PhysicsObject, time: float) -> Vector3D:
            if isinstance(obj, ChargedParticle) and -2 < obj.position.x < 2:
                # Vertical electric field between plates
                E_strength = 1000  # V/m
                return Vector3D(0, E_strength * obj.charge, 0)
            return Vector3D()
        
        self.add_global_force(deflection_field)
    
    def create_cyclotron(self, B_field: float = 0.1):
        """Create a cyclotron simulation"""
        # Uniform magnetic field pointing up
        self.create_uniform_magnetic_field(B_field, Vector3D(0, 0, 1))
        
        # Add charged particle
        proton = self.add_charge(
            charge=PhysicsConstants.ELEMENTARY_CHARGE,
            position=Vector3D(0, 0, 0),
            velocity=Vector3D(1e5, 0, 0),  # 100 km/s
            mass=PhysicsConstants.PROTON_MASS
        )
        proton.trail = True
        
        # Calculate cyclotron frequency and radius
        cyclotron_freq = proton.charge * B_field / (2 * math.pi * proton.mass)
        cyclotron_radius = proton.mass * proton.velocity.magnitude() / (proton.charge * B_field)
        
        return {
            "frequency": cyclotron_freq,
            "radius": cyclotron_radius,
            "period": 1 / cyclotron_freq
        }
    
    def electromagnetic_wave(self, wavelength: float, amplitude: float,
                           propagation_direction: Vector3D) -> Tuple[Callable, Callable]:
        """Create an electromagnetic wave"""
        k = 2 * math.pi / wavelength  # wave number
        omega = k * PhysicsConstants.SPEED_OF_LIGHT  # angular frequency
        
        # Ensure propagation direction is normalized
        k_hat = propagation_direction.normalize()
        
        # Choose perpendicular directions for E and B
        if abs(k_hat.z) < 0.9:
            E_direction = k_hat.cross(Vector3D(0, 0, 1)).normalize()
        else:
            E_direction = k_hat.cross(Vector3D(1, 0, 0)).normalize()
        
        B_direction = k_hat.cross(E_direction)
        
        def E_field(position: Vector3D, time: float) -> Vector3D:
            phase = k * position.dot(k_hat) - omega * time
            return E_direction * (amplitude * math.sin(phase))
        
        def B_field(position: Vector3D, time: float) -> Vector3D:
            phase = k * position.dot(k_hat) - omega * time
            B_amplitude = amplitude / PhysicsConstants.SPEED_OF_LIGHT
            return B_direction * (B_amplitude * math.sin(phase))
        
        return E_field, B_field


# Helper functions for electromagnetic calculations
def calculate_force_between_charges(q1: float, q2: float, distance: float) -> float:
    """Coulomb's law: F = k * q1 * q2 / r²"""
    return PhysicsConstants.COULOMB_CONSTANT * q1 * q2 / distance**2


def calculate_force_between_wires(I1: float, I2: float, length: float, 
                                 separation: float) -> float:
    """Force between parallel current-carrying wires"""
    mu_0 = PhysicsConstants.VACUUM_PERMEABILITY
    return mu_0 * I1 * I2 * length / (2 * math.pi * separation)


def cyclotron_frequency(charge: float, mass: float, B_field: float) -> float:
    """Calculate cyclotron frequency ω = qB/m"""
    return abs(charge) * B_field / mass


def larmor_radius(velocity: float, charge: float, mass: float, B_field: float) -> float:
    """Calculate Larmor radius r = mv/(qB)"""
    return mass * velocity / (abs(charge) * B_field)