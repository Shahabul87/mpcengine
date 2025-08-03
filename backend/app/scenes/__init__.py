# Scene modules for MPC Engine
# from .physics.educational_physics import PHYSICS_SCENES  # Temporarily disabled
from .math.calculus_integration import IntegrationVisualization
from .math.calculus_differentiation import DifferentiationVisualization, ChainRuleVisualization, ProductRuleVisualization, ImplicitDifferentiation
from .math.calculus_limits import LimitVisualization, ContinuityVisualization

# Math scenes for calculus
MATH_SCENES = {
    # Integration
    "integration_riemann": IntegrationVisualization,
    "integration_definite": IntegrationVisualization,
    "integration_techniques": IntegrationVisualization,
    
    # Differentiation
    "differentiation_basic": DifferentiationVisualization,
    "chain_rule": ChainRuleVisualization,
    "product_rule": ProductRuleVisualization,
    "implicit_differentiation": ImplicitDifferentiation,
    
    # Limits
    "limit_visualization": LimitVisualization,
    "continuity_visualization": ContinuityVisualization,
}

# Combine all scene registries
ALL_SCENES = {
    # **PHYSICS_SCENES,  # Temporarily disabled
    **MATH_SCENES
}