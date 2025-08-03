"""
Waves and Oscillations Module
Educational simulations for wave physics
"""

import numpy as np
from typing import List, Callable, Optional, Tuple, Dict
from dataclasses import dataclass, field
from .core import PhysicsEngine, PhysicsObject, Vector3D
import math


@dataclass
class WaveSource(PhysicsObject):
    """Wave source for generating waves"""
    frequency: float = 1.0  # Hz
    amplitude: float = 1.0  # meters
    phase: float = 0.0  # radians
    wave_type: str = "sine"  # "sine", "square", "triangle", "pulse"
    active: bool = True
    
    def wave_function(self, time: float) -> float:
        """Generate wave value at given time"""
        if not self.active:
            return 0.0
        
        omega = 2 * math.pi * self.frequency
        value = 0.0
        
        if self.wave_type == "sine":
            value = self.amplitude * math.sin(omega * time + self.phase)
        elif self.wave_type == "square":
            sine_value = math.sin(omega * time + self.phase)
            value = self.amplitude * (1 if sine_value >= 0 else -1)
        elif self.wave_type == "triangle":
            period = 1.0 / self.frequency
            t_mod = (time % period) / period
            if t_mod < 0.5:
                value = self.amplitude * (4 * t_mod - 1)
            else:
                value = self.amplitude * (3 - 4 * t_mod)
        elif self.wave_type == "pulse":
            period = 1.0 / self.frequency
            t_mod = (time % period) / period
            value = self.amplitude if t_mod < 0.1 else 0
        
        return value


@dataclass
class WaveMedium:
    """Medium for wave propagation"""
    wave_speed: float = 1.0  # m/s
    damping: float = 0.0  # damping coefficient
    dispersion: float = 0.0  # dispersion coefficient
    size_x: int = 100  # grid points in x
    size_y: int = 100  # grid points in y
    dx: float = 0.1  # spatial resolution
    
    # Wave field
    amplitude: np.ndarray = field(init=False)
    velocity: np.ndarray = field(init=False)
    
    def __post_init__(self):
        self.amplitude = np.zeros((self.size_y, self.size_x))
        self.velocity = np.zeros((self.size_y, self.size_x))


class WaveEngine(PhysicsEngine):
    """Wave physics engine for educational simulations"""
    
    def __init__(self, time_step: float = 0.01):
        super().__init__(time_step)
        self.media: List[WaveMedium] = []
        self.wave_sources: List[WaveSource] = []
        self.boundary_condition = "absorbing"  # "reflecting", "absorbing", "periodic"
        
    def add_medium(self, medium: WaveMedium) -> WaveMedium:
        """Add a wave propagation medium"""
        self.media.append(medium)
        return medium
    
    def add_wave_source(self, source: WaveSource) -> WaveSource:
        """Add a wave source"""
        self.wave_sources.append(source)
        self.add_object(source)
        return source
    
    def create_ripple_tank(self, size: int = 100, wave_speed: float = 1.0) -> WaveMedium:
        """Create a 2D ripple tank simulation"""
        medium = WaveMedium(
            wave_speed=wave_speed,
            size_x=size,
            size_y=size,
            dx=0.1
        )
        self.add_medium(medium)
        return medium
    
    def create_string_wave(self, length: int = 200, tension: float = 1.0,
                          mass_density: float = 0.01) -> WaveMedium:
        """Create a 1D string wave simulation"""
        wave_speed = math.sqrt(tension / mass_density)
        medium = WaveMedium(
            wave_speed=wave_speed,
            size_x=length,
            size_y=1,
            dx=0.05
        )
        self.add_medium(medium)
        return medium
    
    def add_point_source(self, x: float, y: float, frequency: float = 1.0,
                        amplitude: float = 1.0) -> WaveSource:
        """Add a point source for circular waves"""
        source = WaveSource(
            name=f"Point source at ({x:.1f}, {y:.1f})",
            position=Vector3D(x, y, 0),
            frequency=frequency,
            amplitude=amplitude,
            wave_type="sine"
        )
        self.add_wave_source(source)
        return source
    
    def add_line_source(self, x: float, frequency: float = 1.0,
                       amplitude: float = 1.0) -> List[WaveSource]:
        """Add a line source for plane waves"""
        sources = []
        for y in range(0, 100, 5):  # Create multiple point sources in a line
            source = WaveSource(
                name=f"Line source point at ({x:.1f}, {y})",
                position=Vector3D(x, y, 0),
                frequency=frequency,
                amplitude=amplitude,
                wave_type="sine"
            )
            sources.append(source)
            self.add_wave_source(source)
        return sources
    
    def step(self):
        """Update wave propagation"""
        super().step()
        
        for medium in self.media:
            self._update_wave_medium(medium)
    
    def _update_wave_medium(self, medium: WaveMedium):
        """Update wave propagation in medium using finite difference method"""
        # Wave equation: ∂²u/∂t² = c² ∇²u
        
        # Calculate Laplacian using finite differences
        laplacian = np.zeros_like(medium.amplitude)
        
        # Interior points
        if medium.size_y > 1:  # 2D wave
            laplacian[1:-1, 1:-1] = (
                medium.amplitude[1:-1, 2:] + medium.amplitude[1:-1, :-2] +
                medium.amplitude[2:, 1:-1] + medium.amplitude[:-2, 1:-1] -
                4 * medium.amplitude[1:-1, 1:-1]
            ) / (medium.dx ** 2)
        else:  # 1D wave
            laplacian[0, 1:-1] = (
                medium.amplitude[0, 2:] + medium.amplitude[0, :-2] -
                2 * medium.amplitude[0, 1:-1]
            ) / (medium.dx ** 2)
        
        # Apply boundary conditions
        self._apply_boundary_conditions(medium, laplacian)
        
        # Update velocity (with damping)
        acceleration = medium.wave_speed**2 * laplacian
        medium.velocity += acceleration * self.time_step
        medium.velocity *= (1 - medium.damping * self.time_step)
        
        # Update amplitude
        medium.amplitude += medium.velocity * self.time_step
        
        # Add source contributions
        for source in self.wave_sources:
            if source.active:
                # Convert source position to grid indices
                ix = int(source.position.x / medium.dx)
                iy = int(source.position.y / medium.dx)
                
                if 0 <= ix < medium.size_x and 0 <= iy < medium.size_y:
                    medium.amplitude[iy, ix] = source.wave_function(self.time)
    
    def _apply_boundary_conditions(self, medium: WaveMedium, laplacian: np.ndarray):
        """Apply boundary conditions"""
        if self.boundary_condition == "reflecting":
            # Reflecting boundaries (Neumann condition)
            laplacian[0, :] = laplacian[1, :]
            laplacian[-1, :] = laplacian[-2, :]
            laplacian[:, 0] = laplacian[:, 1]
            laplacian[:, -1] = laplacian[:, -2]
        elif self.boundary_condition == "absorbing":
            # Absorbing boundaries (simplified)
            medium.amplitude[0, :] *= 0.95
            medium.amplitude[-1, :] *= 0.95
            medium.amplitude[:, 0] *= 0.95
            medium.amplitude[:, -1] *= 0.95
        elif self.boundary_condition == "periodic":
            # Periodic boundaries
            laplacian[0, :] = laplacian[-2, :]
            laplacian[-1, :] = laplacian[1, :]
            laplacian[:, 0] = laplacian[:, -2]
            laplacian[:, -1] = laplacian[:, 1]
    
    def measure_interference_pattern(self, medium: WaveMedium, 
                                   y_position: int) -> np.ndarray:
        """Measure interference pattern at a given y position"""
        if 0 <= y_position < medium.size_y:
            return medium.amplitude[y_position, :]
        return np.zeros(medium.size_x)
    
    def create_standing_wave(self, medium: WaveMedium, mode: int = 1):
        """Create a standing wave pattern"""
        length = medium.size_x * medium.dx
        k = mode * math.pi / length  # Wave number
        
        for i in range(medium.size_x):
            x = i * medium.dx
            medium.amplitude[0, i] = math.sin(k * x)
            medium.velocity[0, i] = 0.0
    
    def add_double_slit(self, medium: WaveMedium, slit_separation: float,
                       slit_width: float, barrier_position: float):
        """Add double slit experiment setup"""
        # Create barrier with two slits
        barrier_x = int(barrier_position / medium.dx)
        slit_center = medium.size_y // 2
        slit_sep_pixels = int(slit_separation / medium.dx)
        slit_width_pixels = int(slit_width / medium.dx)
        
        # Upper slit
        slit1_y = slit_center + slit_sep_pixels // 2
        # Lower slit
        slit2_y = slit_center - slit_sep_pixels // 2
        
        # Create coherent sources at slits
        source1 = WaveSource(
            name="Slit 1",
            position=Vector3D(barrier_position, slit1_y * medium.dx, 0),
            frequency=1.0,
            amplitude=0.5
        )
        source2 = WaveSource(
            name="Slit 2",
            position=Vector3D(barrier_position, slit2_y * medium.dx, 0),
            frequency=1.0,
            amplitude=0.5
        )
        
        self.add_wave_source(source1)
        self.add_wave_source(source2)
        
        return source1, source2


# Wave analysis functions
def analyze_wave_properties(amplitude_data: np.ndarray, dx: float, dt: float) -> Dict[str, float]:
    """Analyze wave properties from amplitude data"""
    # Find peaks for wavelength calculation
    peaks = []
    for i in range(1, len(amplitude_data) - 1):
        if amplitude_data[i] > amplitude_data[i-1] and amplitude_data[i] > amplitude_data[i+1]:
            peaks.append(i)
    
    wavelength = 0.0
    if len(peaks) >= 2:
        wavelength = (peaks[-1] - peaks[0]) * dx / (len(peaks) - 1)
    
    # Calculate other properties
    max_amplitude = np.max(np.abs(amplitude_data))
    rms_amplitude = np.sqrt(np.mean(amplitude_data**2))
    
    return {
        "wavelength": wavelength,
        "max_amplitude": max_amplitude,
        "rms_amplitude": rms_amplitude,
        "number_of_peaks": len(peaks)
    }


def calculate_doppler_shift(source_velocity: float, observer_velocity: float,
                           frequency: float, wave_speed: float) -> float:
    """Calculate Doppler shifted frequency"""
    # f' = f * (v + v_o) / (v - v_s)
    shifted_frequency = frequency * (wave_speed + observer_velocity) / (wave_speed - source_velocity)
    return shifted_frequency


def calculate_beat_frequency(f1: float, f2: float) -> float:
    """Calculate beat frequency for two interfering waves"""
    return abs(f1 - f2)


@dataclass
class SoundWave:
    """Sound wave properties for acoustics simulations"""
    frequency: float  # Hz
    amplitude: float  # Pa (pressure)
    speed: float = 343.0  # m/s at 20°C
    
    @property
    def wavelength(self) -> float:
        return self.speed / self.frequency
    
    @property
    def period(self) -> float:
        return 1.0 / self.frequency
    
    @property
    def angular_frequency(self) -> float:
        return 2 * math.pi * self.frequency
    
    def intensity(self, distance: float) -> float:
        """Sound intensity at given distance (inverse square law)"""
        reference_distance = 1.0  # meter
        return self.amplitude**2 / (4 * math.pi * distance**2)
    
    def decibels(self, distance: float) -> float:
        """Sound level in decibels"""
        intensity = self.intensity(distance)
        reference_intensity = 1e-12  # W/m²
        return 10 * math.log10(intensity / reference_intensity)