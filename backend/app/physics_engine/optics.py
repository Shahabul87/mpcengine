"""
Optics Module
Ray tracing, lenses, mirrors, and optical phenomena
"""

import numpy as np
from typing import List, Tuple, Optional, Dict, Callable
from dataclasses import dataclass, field
from .core import PhysicsEngine, PhysicsObject, Vector3D, PhysicsConstants
import math


@dataclass
class Ray:
    """Light ray for ray tracing"""
    origin: Vector3D
    direction: Vector3D  # Must be normalized
    wavelength: float = 550e-9  # meters (green light)
    intensity: float = 1.0
    polarization: Vector3D = field(default_factory=lambda: Vector3D(1, 0, 0))
    path: List[Vector3D] = field(default_factory=list)
    
    def __post_init__(self):
        self.direction = self.direction.normalize()
        self.path.append(self.origin)
    
    def propagate(self, distance: float) -> Vector3D:
        """Propagate ray by given distance"""
        new_position = self.origin + self.direction * distance
        self.path.append(new_position)
        return new_position
    
    def frequency(self) -> float:
        """Calculate frequency from wavelength"""
        return PhysicsConstants.SPEED_OF_LIGHT / self.wavelength
    
    def energy(self) -> float:
        """Photon energy E = hf"""
        return PhysicsConstants.PLANCK_CONSTANT * self.frequency()


@dataclass
class OpticalElement:
    """Base class for optical elements"""
    position: Vector3D
    normal: Vector3D  # Surface normal
    size: float = 1.0
    material: str = "glass"
    
    def __post_init__(self):
        self.normal = self.normal.normalize()


@dataclass
class Mirror(OpticalElement):
    """Plane or curved mirror"""
    shape: str = "plane"  # "plane", "spherical", "parabolic"
    focal_length: float = 1.0  # For curved mirrors
    reflectivity: float = 0.95
    
    def reflect(self, ray: Ray) -> Ray:
        """Apply law of reflection"""
        # Calculate incident angle
        incident = ray.direction
        normal = self.normal
        
        # Reflection: r = i - 2(i·n)n
        dot_product = incident.dot(normal)
        reflected_dir = incident - normal * (2 * dot_product)
        
        # Create reflected ray
        reflected_ray = Ray(
            origin=ray.origin,
            direction=reflected_dir,
            wavelength=ray.wavelength,
            intensity=ray.intensity * self.reflectivity
        )
        
        return reflected_ray
    
    def get_focal_point(self) -> Vector3D:
        """Get focal point for curved mirrors"""
        if self.shape == "spherical":
            # Focal length = R/2 for spherical mirrors
            return self.position + self.normal * self.focal_length
        elif self.shape == "parabolic":
            return self.position + self.normal * self.focal_length
        return self.position


@dataclass
class Lens(OpticalElement):
    """Thin lens approximation"""
    lens_type: str = "convex"  # "convex", "concave"
    focal_length: float = 0.1  # meters
    refractive_index: float = 1.5
    diameter: float = 0.05  # meters
    
    def refract(self, ray: Ray, n1: float = 1.0) -> Ray:
        """Apply Snell's law of refraction"""
        n2 = self.refractive_index
        incident = ray.direction
        normal = self.normal
        
        # Calculate angles
        cos_theta1 = -normal.dot(incident)
        sin_theta1 = math.sqrt(1 - cos_theta1**2)
        sin_theta2 = (n1 / n2) * sin_theta1
        
        # Check for total internal reflection
        if sin_theta2 > 1.0:
            # Total internal reflection
            return self._total_internal_reflection(ray)
        
        cos_theta2 = math.sqrt(1 - sin_theta2**2)
        
        # Calculate refracted direction
        refracted = incident * (n1 / n2) + normal * ((n1 / n2) * cos_theta1 - cos_theta2)
        
        return Ray(
            origin=ray.origin,
            direction=refracted.normalize(),
            wavelength=ray.wavelength,
            intensity=ray.intensity * 0.96  # Fresnel losses
        )
    
    def _total_internal_reflection(self, ray: Ray) -> Ray:
        """Handle total internal reflection"""
        incident = ray.direction
        normal = self.normal
        reflected_dir = incident - normal * (2 * incident.dot(normal))
        
        return Ray(
            origin=ray.origin,
            direction=reflected_dir,
            wavelength=ray.wavelength,
            intensity=ray.intensity
        )
    
    def thin_lens_equation(self, object_distance: float) -> float:
        """Calculate image distance using thin lens equation 1/f = 1/do + 1/di"""
        if abs(object_distance - self.focal_length) < 1e-10:
            return float('inf')  # Image at infinity
        
        image_distance = 1 / (1/self.focal_length - 1/object_distance)
        return image_distance
    
    def magnification(self, object_distance: float) -> float:
        """Calculate magnification M = -di/do"""
        image_distance = self.thin_lens_equation(object_distance)
        return -image_distance / object_distance


@dataclass
class Prism(OpticalElement):
    """Triangular prism for dispersion"""
    apex_angle: float = 60.0  # degrees
    refractive_index_function: Optional[Callable] = None
    
    def get_refractive_index(self, wavelength: float) -> float:
        """Get wavelength-dependent refractive index (dispersion)"""
        if self.refractive_index_function:
            return self.refractive_index_function(wavelength)
        
        # Cauchy's equation approximation for glass
        # n(λ) = A + B/λ² + C/λ⁴
        A, B, C = 1.5, 0.00001, 0.0000000001
        lambda_um = wavelength * 1e6  # Convert to micrometers
        return A + B/lambda_um**2 + C/lambda_um**4
    
    def disperse_white_light(self) -> List[Ray]:
        """Create spectrum from white light"""
        # Visible spectrum wavelengths (nm)
        wavelengths = [380, 450, 495, 570, 590, 620, 750]
        colors = ["violet", "blue", "cyan", "green", "yellow", "orange", "red"]
        rays = []
        
        for wl, color in zip(wavelengths, colors):
            ray = Ray(
                origin=self.position - Vector3D(1, 0, 0),
                direction=Vector3D(1, 0, 0),
                wavelength=wl * 1e-9
            )
            rays.append(ray)
        
        return rays


@dataclass
class DiffractionGrating(OpticalElement):
    """Diffraction grating for interference patterns"""
    lines_per_mm: float = 600  # Typical grating
    order: int = 1  # Diffraction order
    
    @property
    def spacing(self) -> float:
        """Grating spacing in meters"""
        return 1e-3 / self.lines_per_mm
    
    def diffraction_angle(self, wavelength: float, order: int = None) -> float:
        """Calculate diffraction angle: d sin(θ) = mλ"""
        if order is None:
            order = self.order
        
        sin_theta = order * wavelength / self.spacing
        if abs(sin_theta) > 1:
            return None  # No diffraction at this order
        
        return math.asin(sin_theta)
    
    def angular_dispersion(self, wavelength: float, order: int = None) -> float:
        """Angular dispersion dθ/dλ"""
        if order is None:
            order = self.order
        
        theta = self.diffraction_angle(wavelength, order)
        if theta is None:
            return 0
        
        return order / (self.spacing * math.cos(theta))


@dataclass
class Polarizer(OpticalElement):
    """Linear polarizer"""
    transmission_axis: Vector3D = field(default_factory=lambda: Vector3D(1, 0, 0))
    efficiency: float = 0.95
    
    def __post_init__(self):
        super().__post_init__()
        self.transmission_axis = self.transmission_axis.normalize()
    
    def apply_malus_law(self, ray: Ray) -> Ray:
        """Apply Malus's law for polarized light"""
        # Project polarization onto transmission axis
        projection = ray.polarization.dot(self.transmission_axis)
        
        # Intensity follows Malus's law: I = I₀ cos²(θ)
        transmitted_intensity = ray.intensity * projection**2 * self.efficiency
        
        return Ray(
            origin=ray.origin,
            direction=ray.direction,
            wavelength=ray.wavelength,
            intensity=transmitted_intensity,
            polarization=self.transmission_axis
        )


class OpticsEngine(PhysicsEngine):
    """Engine for optics simulations"""
    
    def __init__(self, time_step: float = 1e-15):  # Very small for light
        super().__init__(time_step)
        self.rays: List[Ray] = []
        self.optical_elements: List[OpticalElement] = []
        self.medium_refractive_index = 1.0  # Air
        self.show_rays = True
        self.max_ray_bounces = 10
        
    def add_ray(self, ray: Ray) -> Ray:
        """Add a light ray to the simulation"""
        self.rays.append(ray)
        return ray
    
    def add_optical_element(self, element: OpticalElement):
        """Add an optical element"""
        self.optical_elements.append(element)
    
    def create_lens_system(self, focal_lengths: List[float], 
                          separations: List[float]) -> List[Lens]:
        """Create a system of lenses"""
        lenses = []
        position = 0.0
        
        for i, f in enumerate(focal_lengths):
            lens = Lens(
                position=Vector3D(position, 0, 0),
                normal=Vector3D(1, 0, 0),
                focal_length=f,
                lens_type="convex" if f > 0 else "concave"
            )
            lenses.append(lens)
            self.add_optical_element(lens)
            
            if i < len(separations):
                position += separations[i]
        
        return lenses
    
    def create_telescope(self, objective_focal: float = 1.0, 
                        eyepiece_focal: float = 0.05) -> Tuple[Lens, Lens]:
        """Create a simple refracting telescope"""
        separation = objective_focal + eyepiece_focal
        
        objective = Lens(
            position=Vector3D(0, 0, 0),
            normal=Vector3D(1, 0, 0),
            focal_length=objective_focal,
            diameter=0.1,
            lens_type="convex"
        )
        
        eyepiece = Lens(
            position=Vector3D(separation, 0, 0),
            normal=Vector3D(1, 0, 0),
            focal_length=eyepiece_focal,
            diameter=0.02,
            lens_type="convex"
        )
        
        self.add_optical_element(objective)
        self.add_optical_element(eyepiece)
        
        magnification = objective_focal / eyepiece_focal
        
        return objective, eyepiece, {"magnification": magnification}
    
    def create_microscope(self, objective_focal: float = 0.004,
                         eyepiece_focal: float = 0.025,
                         tube_length: float = 0.16) -> Dict:
        """Create a compound microscope"""
        objective = Lens(
            position=Vector3D(0, 0, 0),
            normal=Vector3D(1, 0, 0),
            focal_length=objective_focal,
            diameter=0.005,
            lens_type="convex"
        )
        
        eyepiece = Lens(
            position=Vector3D(tube_length, 0, 0),
            normal=Vector3D(1, 0, 0),
            focal_length=eyepiece_focal,
            diameter=0.015,
            lens_type="convex"
        )
        
        self.add_optical_element(objective)
        self.add_optical_element(eyepiece)
        
        # Calculate total magnification
        objective_mag = tube_length / objective_focal
        eyepiece_mag = 0.25 / eyepiece_focal  # Near point distance
        total_mag = objective_mag * eyepiece_mag
        
        return {
            "objective": objective,
            "eyepiece": eyepiece,
            "total_magnification": total_mag,
            "objective_magnification": objective_mag,
            "eyepiece_magnification": eyepiece_mag
        }
    
    def trace_ray(self, ray: Ray) -> List[Vector3D]:
        """Trace a ray through the optical system"""
        path = [ray.origin]
        current_ray = ray
        bounces = 0
        
        while bounces < self.max_ray_bounces:
            # Find nearest intersection with optical elements
            nearest_element = None
            nearest_distance = float('inf')
            
            for element in self.optical_elements:
                distance = self._ray_element_intersection(current_ray, element)
                if distance and distance < nearest_distance:
                    nearest_distance = distance
                    nearest_element = element
            
            if nearest_element is None:
                # Ray continues to infinity
                final_point = current_ray.origin + current_ray.direction * 10
                path.append(final_point)
                break
            
            # Propagate to intersection point
            intersection = current_ray.origin + current_ray.direction * nearest_distance
            path.append(intersection)
            
            # Apply optical element effect
            if isinstance(nearest_element, Mirror):
                current_ray = nearest_element.reflect(current_ray)
            elif isinstance(nearest_element, Lens):
                current_ray = nearest_element.refract(current_ray, self.medium_refractive_index)
            elif isinstance(nearest_element, Polarizer):
                current_ray = nearest_element.apply_malus_law(current_ray)
            
            current_ray.origin = intersection
            bounces += 1
        
        return path
    
    def _ray_element_intersection(self, ray: Ray, element: OpticalElement) -> Optional[float]:
        """Calculate ray-element intersection distance"""
        # Simplified plane intersection
        denominator = ray.direction.dot(element.normal)
        
        if abs(denominator) < 1e-10:
            return None  # Ray parallel to element
        
        t = (element.position - ray.origin).dot(element.normal) / denominator
        
        if t <= 0:
            return None  # Element behind ray
        
        # Check if intersection is within element bounds
        intersection = ray.origin + ray.direction * t
        distance_from_center = (intersection - element.position).magnitude()
        
        if distance_from_center > element.size / 2:
            return None  # Outside element bounds
        
        return t
    
    def simulate_interference(self, source1: Vector3D, source2: Vector3D,
                            screen_distance: float, screen_width: float,
                            wavelength: float = 550e-9) -> np.ndarray:
        """Calculate interference pattern on screen"""
        # Create screen points
        num_points = 1000
        screen_x = np.linspace(-screen_width/2, screen_width/2, num_points)
        intensities = np.zeros(num_points)
        
        for i, x in enumerate(screen_x):
            screen_point = Vector3D(screen_distance, x, 0)
            
            # Calculate path difference
            r1 = (screen_point - source1).magnitude()
            r2 = (screen_point - source2).magnitude()
            path_diff = abs(r1 - r2)
            
            # Calculate phase difference
            phase_diff = 2 * math.pi * path_diff / wavelength
            
            # Intensity (assuming equal amplitude sources)
            intensity = 2 + 2 * math.cos(phase_diff)
            intensities[i] = intensity
        
        return screen_x, intensities / 4  # Normalize
    
    def fraunhofer_diffraction(self, slit_width: float, screen_distance: float,
                              wavelength: float = 550e-9) -> Tuple[np.ndarray, np.ndarray]:
        """Calculate Fraunhofer diffraction pattern"""
        # Angular range
        theta_max = 0.1  # radians
        theta = np.linspace(-theta_max, theta_max, 1000)
        
        # Diffraction pattern: I(θ) = I₀ [sin(β)/β]²
        # where β = (π a sin(θ)) / λ
        beta = (math.pi * slit_width * np.sin(theta)) / wavelength
        
        # Avoid division by zero
        with np.errstate(divide='ignore', invalid='ignore'):
            intensity = np.where(beta == 0, 1, (np.sin(beta) / beta)**2)
        
        # Convert angle to position on screen
        screen_x = screen_distance * np.tan(theta)
        
        return screen_x, intensity


# Helper functions for optical calculations
def snells_law(n1: float, n2: float, theta1: float) -> Optional[float]:
    """Calculate refraction angle using Snell's law"""
    sin_theta2 = n1 * math.sin(theta1) / n2
    
    if abs(sin_theta2) > 1:
        return None  # Total internal reflection
    
    return math.asin(sin_theta2)


def fresnel_coefficients(n1: float, n2: float, theta1: float) -> Tuple[float, float]:
    """Calculate Fresnel reflection and transmission coefficients"""
    if theta1 == 0:
        # Normal incidence
        r = (n1 - n2) / (n1 + n2)
        R = r**2
        T = 1 - R
        return R, T
    
    theta2 = snells_law(n1, n2, theta1)
    if theta2 is None:
        return 1.0, 0.0  # Total internal reflection
    
    # TE (s) polarization
    r_s = (n1 * math.cos(theta1) - n2 * math.cos(theta2)) / \
          (n1 * math.cos(theta1) + n2 * math.cos(theta2))
    
    # TM (p) polarization
    r_p = (n2 * math.cos(theta1) - n1 * math.cos(theta2)) / \
          (n2 * math.cos(theta1) + n1 * math.cos(theta2))
    
    # Average for unpolarized light
    R = (r_s**2 + r_p**2) / 2
    T = 1 - R
    
    return R, T


def wavelength_to_rgb(wavelength: float) -> Tuple[int, int, int]:
    """Convert wavelength (nm) to RGB color"""
    w = int(wavelength * 1e9)  # Convert to nm
    
    if w < 380:
        R, G, B = 0, 0, 0
    elif w < 440:
        R = -(w - 440) / (440 - 380)
        G, B = 0, 1
    elif w < 490:
        R = 0
        G = (w - 440) / (490 - 440)
        B = 1
    elif w < 510:
        R = 0
        G = 1
        B = -(w - 510) / (510 - 490)
    elif w < 580:
        R = (w - 510) / (580 - 510)
        G = 1
        B = 0
    elif w < 645:
        R = 1
        G = -(w - 645) / (645 - 580)
        B = 0
    elif w <= 780:
        R, G, B = 1, 0, 0
    else:
        R, G, B = 0, 0, 0
    
    # Apply intensity correction
    if 380 <= w <= 420:
        factor = 0.3 + 0.7 * (w - 380) / (420 - 380)
    elif 420 <= w <= 700:
        factor = 1.0
    elif 700 <= w <= 780:
        factor = 0.3 + 0.7 * (780 - w) / (780 - 700)
    else:
        factor = 0
    
    R = int(255 * factor * R)
    G = int(255 * factor * G)
    B = int(255 * factor * B)
    
    return R, G, B