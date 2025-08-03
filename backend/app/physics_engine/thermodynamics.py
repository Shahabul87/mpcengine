"""
Thermodynamics Module
Gas laws, heat engines, and statistical mechanics
"""

import numpy as np
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from .core import PhysicsEngine, PhysicsObject, Vector3D, PhysicsConstants
import math
import random


@dataclass
class GasParticle(PhysicsObject):
    """Individual gas molecule for kinetic theory simulations"""
    temperature: float = 293.15  # K (20°C)
    molecular_mass: float = 4.65e-26  # kg (N2 molecule)
    
    def __post_init__(self):
        # Initialize with Maxwell-Boltzmann velocity distribution
        if self.velocity.magnitude() == 0:
            self._set_thermal_velocity()
    
    def _set_thermal_velocity(self):
        """Set velocity according to Maxwell-Boltzmann distribution"""
        k_B = PhysicsConstants.BOLTZMANN_CONSTANT
        sigma = math.sqrt(k_B * self.temperature / self.molecular_mass)
        
        # Generate random velocities from normal distribution
        vx = random.gauss(0, sigma)
        vy = random.gauss(0, sigma)
        vz = random.gauss(0, sigma)
        
        self.velocity = Vector3D(vx, vy, vz)
    
    def kinetic_temperature(self) -> float:
        """Calculate temperature from kinetic energy"""
        # 3/2 k_B T = 1/2 m v²
        k_B = PhysicsConstants.BOLTZMANN_CONSTANT
        return self.molecular_mass * self.velocity.magnitude()**2 / (3 * k_B)


@dataclass
class IdealGasContainer:
    """Container for ideal gas simulation"""
    width: float = 10.0  # m
    height: float = 10.0  # m
    depth: float = 10.0  # m
    temperature: float = 293.15  # K
    pressure: float = 101325  # Pa (1 atm)
    num_particles: int = 100
    particle_radius: float = 0.1  # visualization radius
    
    # Thermodynamic properties
    volume: float = field(init=False)
    internal_energy: float = field(init=False)
    
    def __post_init__(self):
        self.volume = self.width * self.height * self.depth
        self.internal_energy = 0.0
    
    def ideal_gas_law_pressure(self, n_moles: float) -> float:
        """Calculate pressure using ideal gas law PV = nRT"""
        R = 8.314  # J/(mol·K)
        return n_moles * R * self.temperature / self.volume
    
    def maxwell_boltzmann_speed_distribution(self, v: float, mass: float) -> float:
        """Probability density for speed v"""
        k_B = PhysicsConstants.BOLTZMANN_CONSTANT
        factor = 4 * math.pi * (mass / (2 * math.pi * k_B * self.temperature))**(3/2)
        exponential = math.exp(-mass * v**2 / (2 * k_B * self.temperature))
        return factor * v**2 * exponential


@dataclass
class HeatEngine:
    """Carnot engine or other thermodynamic cycle"""
    hot_temperature: float = 373.15  # K (100°C)
    cold_temperature: float = 273.15  # K (0°C)
    working_substance: str = "ideal_gas"
    cycle_type: str = "carnot"  # "carnot", "otto", "diesel", "stirling"
    
    # State variables
    current_volume: float = 1.0  # m³
    current_pressure: float = 101325  # Pa
    current_temperature: float = 300  # K
    
    # Cycle tracking
    work_done: float = 0.0
    heat_absorbed: float = 0.0
    heat_rejected: float = 0.0
    cycle_step: int = 0
    
    def carnot_efficiency(self) -> float:
        """Theoretical Carnot efficiency η = 1 - T_c/T_h"""
        return 1 - self.cold_temperature / self.hot_temperature
    
    def isothermal_work(self, V1: float, V2: float, T: float, n_moles: float = 1) -> float:
        """Work done in isothermal process W = nRT ln(V2/V1)"""
        R = 8.314  # J/(mol·K)
        return n_moles * R * T * math.log(V2 / V1)
    
    def adiabatic_relation(self, V1: float, T1: float, V2: float, gamma: float = 1.4) -> float:
        """Temperature after adiabatic process T2 = T1 * (V1/V2)^(γ-1)"""
        return T1 * (V1 / V2)**(gamma - 1)


@dataclass
class Piston:
    """Piston for thermodynamic processes visualization"""
    mass: float = 1.0  # kg
    area: float = 0.01  # m²
    position: float = 0.5  # m from bottom
    velocity: float = 0.0  # m/s
    external_pressure: float = 101325  # Pa
    friction_coefficient: float = 0.0
    
    def force_from_pressure(self, internal_pressure: float) -> float:
        """Net force on piston from pressure difference"""
        return self.area * (internal_pressure - self.external_pressure)


class ThermodynamicsEngine(PhysicsEngine):
    """Engine for thermodynamics simulations"""
    
    def __init__(self, time_step: float = 0.001):
        super().__init__(time_step)
        self.containers: List[IdealGasContainer] = []
        self.particles: List[GasParticle] = []
        self.enable_collisions = True
        self.wall_collisions = True
        
    def create_ideal_gas(self, container: IdealGasContainer) -> List[GasParticle]:
        """Create ideal gas simulation with particles"""
        self.containers.append(container)
        particles = []
        
        for i in range(container.num_particles):
            # Random position inside container
            position = Vector3D(
                random.uniform(0, container.width),
                random.uniform(0, container.height),
                random.uniform(0, container.depth)
            )
            
            particle = GasParticle(
                name=f"Gas particle {i}",
                position=position,
                temperature=container.temperature,
                size=container.particle_radius * 2
            )
            
            particles.append(particle)
            self.particles.append(particle)
            self.add_object(particle)
        
        return particles
    
    def create_brownian_motion(self, num_particles: int = 5, 
                             num_molecules: int = 200) -> Tuple[List, List]:
        """Create Brownian motion simulation"""
        container = IdealGasContainer(
            width=20, height=20, depth=20,
            temperature=293.15,
            num_particles=num_molecules
        )
        
        # Create gas molecules
        gas_particles = self.create_ideal_gas(container)
        
        # Create larger Brownian particles
        brownian_particles = []
        for i in range(num_particles):
            position = Vector3D(
                random.uniform(5, 15),
                random.uniform(5, 15),
                random.uniform(5, 15)
            )
            
            particle = PhysicsObject(
                name=f"Brownian particle {i}",
                mass=1e-20,  # Much larger than gas molecules
                position=position,
                size=1.0,  # Larger visual size
                color="#ff0000",
                trail=True
            )
            
            brownian_particles.append(particle)
            self.add_object(particle)
        
        return brownian_particles, gas_particles
    
    def create_maxwell_boltzmann_demo(self, temperature: float = 300, 
                                     num_particles: int = 1000):
        """Demonstrate Maxwell-Boltzmann speed distribution"""
        speeds = []
        particles = []
        
        for i in range(num_particles):
            particle = GasParticle(
                name=f"MB particle {i}",
                temperature=temperature,
                molecular_mass=4.65e-26  # N2
            )
            particle._set_thermal_velocity()
            speeds.append(particle.velocity.magnitude())
            particles.append(particle)
        
        # Create histogram data
        hist, bins = np.histogram(speeds, bins=50, density=True)
        
        # Theoretical distribution
        v_range = np.linspace(0, max(speeds), 100)
        container = IdealGasContainer(temperature=temperature)
        theoretical = [container.maxwell_boltzmann_speed_distribution(v, 4.65e-26) 
                      for v in v_range]
        
        return {
            "speeds": speeds,
            "histogram": (hist, bins),
            "theoretical_curve": (v_range, theoretical),
            "mean_speed": np.mean(speeds),
            "rms_speed": np.sqrt(np.mean(np.array(speeds)**2)),
            "most_probable_speed": v_range[np.argmax(theoretical)]
        }
    
    def create_heat_engine_cycle(self, engine_type: str = "carnot") -> HeatEngine:
        """Create a thermodynamic cycle simulation"""
        engine = HeatEngine(cycle_type=engine_type)
        
        # Define cycle steps based on engine type
        if engine_type == "carnot":
            # Carnot cycle: isothermal expansion, adiabatic expansion,
            # isothermal compression, adiabatic compression
            pass
        elif engine_type == "otto":
            # Otto cycle: adiabatic compression, isochoric heating,
            # adiabatic expansion, isochoric cooling
            pass
        
        return engine
    
    def step(self):
        """Update thermodynamics simulation"""
        super().step()
        
        # Handle gas particle collisions with walls
        for particle in self.particles:
            if isinstance(particle, GasParticle):
                self._handle_wall_collision(particle)
        
        # Update thermodynamic properties
        self._update_thermodynamic_properties()
    
    def _handle_wall_collision(self, particle: GasParticle):
        """Handle elastic collision with container walls"""
        if not self.containers:
            return
        
        container = self.containers[0]  # Assume one container for now
        
        # Check and handle collisions with each wall
        if particle.position.x <= 0 or particle.position.x >= container.width:
            particle.velocity.x *= -1
            particle.position.x = max(0, min(container.width, particle.position.x))
        
        if particle.position.y <= 0 or particle.position.y >= container.height:
            particle.velocity.y *= -1
            particle.position.y = max(0, min(container.height, particle.position.y))
        
        if particle.position.z <= 0 or particle.position.z >= container.depth:
            particle.velocity.z *= -1
            particle.position.z = max(0, min(container.depth, particle.position.z))
    
    def _update_thermodynamic_properties(self):
        """Calculate and update thermodynamic properties"""
        if not self.particles:
            return
        
        # Calculate average kinetic energy
        total_ke = sum(p.kinetic_energy() for p in self.particles)
        avg_ke = total_ke / len(self.particles)
        
        # Calculate temperature from kinetic theory
        # 3/2 k_B T = avg kinetic energy
        k_B = PhysicsConstants.BOLTZMANN_CONSTANT
        calculated_temp = 2 * avg_ke / (3 * k_B)
        
        # Calculate pressure on walls (simplified)
        # P = n k_B T / V for ideal gas
        if self.containers:
            container = self.containers[0]
            n_particles = len(self.particles)
            calculated_pressure = (n_particles * k_B * calculated_temp) / container.volume
            
            # Update container properties
            container.temperature = calculated_temp
            container.pressure = calculated_pressure
            container.internal_energy = total_ke
    
    def carnot_cycle_step(self, engine: HeatEngine, step_fraction: float = 0.01):
        """Perform one step of Carnot cycle"""
        n_moles = 1.0  # Working with 1 mole of ideal gas
        R = 8.314  # J/(mol·K)
        gamma = 1.4  # For diatomic gas
        
        if engine.cycle_step == 0:  # Isothermal expansion at T_h
            # V increases, T constant, P decreases
            V_initial = engine.current_volume
            V_final = 2 * V_initial  # Double the volume
            engine.current_volume += (V_final - V_initial) * step_fraction
            
            # Update pressure: PV = nRT
            engine.current_pressure = n_moles * R * engine.hot_temperature / engine.current_volume
            
            # Calculate work done
            if step_fraction >= 0.99:  # End of step
                work = engine.isothermal_work(V_initial, V_final, engine.hot_temperature)
                engine.work_done += work
                engine.heat_absorbed += work  # Q = W for isothermal
                engine.cycle_step = 1
        
        elif engine.cycle_step == 1:  # Adiabatic expansion
            # V increases, T decreases, P decreases
            V_initial = engine.current_volume
            T_initial = engine.hot_temperature
            T_final = engine.cold_temperature
            
            # Find final volume from adiabatic relation
            V_final = V_initial * (T_initial / T_final)**(1/(gamma-1))
            
            engine.current_volume += (V_final - V_initial) * step_fraction
            engine.current_temperature = engine.adiabatic_relation(
                V_initial, T_initial, engine.current_volume, gamma
            )
            engine.current_pressure = n_moles * R * engine.current_temperature / engine.current_volume
            
            if step_fraction >= 0.99:
                engine.cycle_step = 2
        
        # Similar implementations for steps 2 and 3...
        
        return engine


# Thermodynamic analysis functions
def calculate_entropy_change(Q: float, T: float) -> float:
    """Calculate entropy change ΔS = Q/T for reversible process"""
    return Q / T if T > 0 else 0


def van_der_waals_pressure(n: float, V: float, T: float, 
                          a: float = 0.1408, b: float = 3.913e-5) -> float:
    """Van der Waals equation: (P + a n²/V²)(V - nb) = nRT"""
    R = 8.314  # J/(mol·K)
    return (n * R * T / (V - n * b)) - (a * n**2 / V**2)


def calculate_heat_capacity(substance: str, phase: str = "gas") -> Dict[str, float]:
    """Get heat capacity values for common substances"""
    heat_capacities = {
        "air": {"Cp": 1005, "Cv": 718},  # J/(kg·K)
        "water_gas": {"Cp": 2080, "Cv": 1565},
        "water_liquid": {"Cp": 4186, "Cv": 4186},
        "helium": {"Cp": 5193, "Cv": 3116},
        "hydrogen": {"Cp": 14320, "Cv": 10160}
    }
    
    return heat_capacities.get(substance, {"Cp": 1000, "Cv": 700})