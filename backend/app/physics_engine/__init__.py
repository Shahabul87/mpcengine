"""
Educational Physics Engine for MPC Engine
Covers physics concepts from school to university level
"""

from .core import PhysicsEngine, PhysicsObject, Vector3D, PhysicsConstants
from .mechanics import MechanicsEngine, Projectile, Pendulum, Spring, RigidBody
from .waves import WaveEngine, WaveSource
from .electromagnetics import ElectromagneticsEngine, ChargedParticle
from .thermodynamics import ThermodynamicsEngine
from .optics import OpticsEngine, Ray

__all__ = [
    'PhysicsEngine',
    'PhysicsObject',
    'Vector3D',
    'PhysicsConstants',
    'MechanicsEngine',
    'Projectile',
    'Pendulum',
    'Spring',
    'RigidBody',
    'WaveEngine',
    'WaveSource',
    'ElectromagneticsEngine',
    'ChargedParticle',
    'ThermodynamicsEngine',
    'OpticsEngine',
    'Ray'
]