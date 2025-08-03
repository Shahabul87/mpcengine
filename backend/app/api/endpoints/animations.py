from fastapi import APIRouter, HTTPException, BackgroundTasks, Request, Path, Query
from typing import List, Optional, Dict, Any, Union
from pydantic import BaseModel, Field, validator
from slowapi import Limiter
from slowapi.util import get_remote_address
import uuid
import re
import time
from collections import OrderedDict

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)


class AnimationRequest(BaseModel):
    scene_id: str = Field(..., min_length=1, max_length=100)
    parameters: Dict[str, Union[str, int, float, bool, List[Union[int, float]]]] = Field(default_factory=dict)
    quality: Optional[str] = Field("medium_quality", pattern="^(low|medium|high|production)_quality$")
    preview: bool = False
    
    @validator('scene_id')
    def validate_scene_id(cls, v):
        """Validate scene_id contains only safe characters."""
        if not re.match(r'^[a-zA-Z0-9_]+$', v):
            raise ValueError('scene_id must contain only alphanumeric characters and underscores')
        return v
    
    @validator('parameters')
    def validate_parameters(cls, v):
        """Validate parameters to prevent injection attacks."""
        if len(v) > 20:  # Limit number of parameters
            raise ValueError('Too many parameters (max 20)')
        
        for key, value in v.items():
            # Validate parameter names
            if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', key):
                raise ValueError(f'Invalid parameter name: {key}')
            
            # Validate parameter values
            if isinstance(value, str):
                if len(value) > 1000:  # Limit string length
                    raise ValueError(f'Parameter {key} string too long (max 1000 chars)')
                # Check for dangerous patterns
                dangerous_patterns = ['__', 'import', 'exec', 'eval', 'open', 'subprocess']
                if any(pattern in value.lower() for pattern in dangerous_patterns):
                    raise ValueError(f'Parameter {key} contains dangerous patterns')
            elif isinstance(value, (int, float)):
                if not (-1e6 <= value <= 1e6):  # Reasonable numeric limits
                    raise ValueError(f'Parameter {key} value out of range')
            elif isinstance(value, list):
                if len(value) > 100:  # Limit list length
                    raise ValueError(f'Parameter {key} list too long (max 100 items)')
                for item in value:
                    if not isinstance(item, (int, float)):
                        raise ValueError(f'Parameter {key} list must contain only numbers')
                    if not (-1e6 <= item <= 1e6):
                        raise ValueError(f'Parameter {key} list item out of range')
        
        return v


class AnimationResponse(BaseModel):
    id: str
    status: str
    video_url: Optional[str] = None
    message: Optional[str] = None


class AnimationStatus(BaseModel):
    id: str
    status: str  # pending, rendering, completed, failed
    progress: Optional[float] = None
    video_url: Optional[str] = None
    error: Optional[str] = None


# In-memory storage with size limits and TTL (replace with database in production)
MAX_ANIMATIONS = 1000  # Maximum number of animations to keep in memory
ANIMATION_TTL = 3600 * 24  # 24 hours TTL for completed animations

class AnimationCache:
    def __init__(self, max_size: int = MAX_ANIMATIONS):
        self.max_size = max_size
        self.cache = OrderedDict()
    
    def get(self, key: str) -> Optional[Dict[str, Any]]:
        if key in self.cache:
            # Move to end (most recently used)
            self.cache.move_to_end(key)
            return self.cache[key]
        return None
    
    def set(self, key: str, value: Dict[str, Any]):
        # Add timestamp for TTL tracking
        value['created_at'] = time.time()
        
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            # Check size limit
            if len(self.cache) >= self.max_size:
                # Remove oldest item
                self.cache.popitem(last=False)
        
        self.cache[key] = value
        self._cleanup_expired()
    
    def delete(self, key: str):
        self.cache.pop(key, None)
    
    def _cleanup_expired(self):
        """Remove expired animations"""
        current_time = time.time()
        expired_keys = []
        
        for key, value in self.cache.items():
            # Remove completed animations older than TTL
            if (value.get('status') in ['completed', 'failed'] and 
                current_time - value.get('created_at', 0) > ANIMATION_TTL):
                expired_keys.append(key)
        
        for key in expired_keys:
            self.cache.pop(key, None)
    
    def list_animations(self, limit: int = 10, offset: int = 0) -> List[Dict[str, Any]]:
        """Get paginated list of animations"""
        animations = list(self.cache.values())
        # Sort by creation time, newest first
        animations.sort(key=lambda x: x.get('created_at', 0), reverse=True)
        return animations[offset:offset + limit]

animations_db = AnimationCache()


@router.post("/", response_model=AnimationResponse)
@limiter.limit("10/minute")  # Limit animation creation to prevent resource abuse
async def create_animation(
    http_request: Request,
    request: AnimationRequest,
    background_tasks: BackgroundTasks
):
    """Create a new animation render job"""
    animation_id = str(uuid.uuid4())
    
    # Store animation request
    animation_data = {
        "id": animation_id,
        "status": "pending",
        "scene_id": request.scene_id,
        "parameters": request.parameters,
        "quality": request.quality,
        "preview": request.preview
    }
    animations_db.set(animation_id, animation_data)
    
    # Queue rendering task
    background_tasks.add_task(render_animation_task, animation_id)
    
    return AnimationResponse(
        id=animation_id,
        status="pending",
        message="Animation queued for rendering"
    )


@router.get("/{animation_id}", response_model=AnimationStatus)
async def get_animation_status(animation_id: str = Path(..., min_length=1, max_length=100)) -> AnimationStatus:
    """Get the status of an animation render job"""
    # Validate animation_id format
    if not re.match(r'^[a-zA-Z0-9\-]+$', animation_id):
        raise HTTPException(status_code=400, detail="Invalid animation ID format")
    
    animation = animations_db.get(animation_id)
    if not animation:
        raise HTTPException(status_code=404, detail="Animation not found")
    
    return AnimationStatus(
        id=animation["id"],
        status=animation["status"],
        progress=animation.get("progress"),
        video_url=animation.get("video_url"),
        error=animation.get("error")
    )


@router.get("/", response_model=List[AnimationStatus])
async def list_animations(
    limit: int = Query(10, ge=1, le=100),  # Limit between 1 and 100
    offset: int = Query(0, ge=0)  # Non-negative offset
) -> List[AnimationStatus]:
    """List all animations with pagination limits"""
    animations = animations_db.list_animations(limit=limit, offset=offset)
    
    return [
        AnimationStatus(
            id=anim["id"],
            status=anim["status"],
            video_url=anim.get("video_url"),
            error=anim.get("error")
        )
        for anim in animations
    ]


async def render_animation_task(animation_id: str) -> None:
    """Background task to render animation"""
    try:
        animation = animations_db.get(animation_id)
        if not animation:
            return  # Animation was cleaned up
        
        animation["status"] = "rendering"
        animations_db.set(animation_id, animation)
        
        # Import renderer
        from app.core.manim_wrapper import renderer
        
        # Map scene_id to actual scene module and class
        scene_mapping = {
            # Simple animations (no LaTeX)
            "simple_circle": ("app.scenes.math.simple_animation", "SimpleCircleAnimation"),
            "simple_square": ("app.scenes.math.simple_animation", "SimpleSquareAnimation"),
            "quadratic_no_latex": ("app.scenes.math.no_latex_functions", "QuadraticFunctionNoLatex"),
            "derivative_no_latex": ("app.scenes.math.no_latex_functions", "DerivativeVisualizationNoLatex"),
            # Math scenes (require LaTeX)
            "sine_wave": ("app.scenes.math.basic_functions", "SineWaveAnimation"),
            "quadratic": ("app.scenes.math.basic_functions", "QuadraticFunction"),
            "derivative": ("app.scenes.math.basic_functions", "DerivativeVisualization"),
            
            # Calculus - Integration
            "integration_riemann": ("app.scenes.math.calculus_integration", "IntegrationVisualization"),
            "integration_definite": ("app.scenes.math.calculus_integration", "DefiniteIntegralVisualization"),
            "integration_techniques": ("app.scenes.math.calculus_integration", "IntegrationTechniques"),
            
            # Calculus - Differentiation
            "differentiation_basic": ("app.scenes.math.calculus_differentiation", "DifferentiationVisualization"),
            "chain_rule": ("app.scenes.math.calculus_differentiation", "ChainRuleVisualization"),
            "product_rule": ("app.scenes.math.calculus_differentiation", "ProductRuleVisualization"),
            "implicit_differentiation": ("app.scenes.math.calculus_differentiation", "ImplicitDifferentiation"),
            
            # Calculus - Limits
            "limit_visualization": ("app.scenes.math.calculus_limits", "LimitVisualization"),
            "continuity": ("app.scenes.math.calculus_limits", "ContinuityVisualization"),
            
            # Fourier Analysis
            "fourier_series_square": ("app.scenes.math.fourier_engine", "FourierSeriesSquareWave"),
            "fourier_series_sawtooth": ("app.scenes.math.fourier_engine", "FourierSeriesSawtoothWave"),
            "fourier_transform_demo": ("app.scenes.math.fourier_engine", "FourierTransformVisualization"),
            "fourier_epicycles": ("app.scenes.math.fourier_engine", "FourierEpicycles"),
            "fourier_synthesis": ("app.scenes.math.fourier_engine", "InteractiveFourierSynthesis"),
            "fourier_transform_pairs": ("app.scenes.math.fourier_engine", "FourierTransformPairs"),
            
            # Interactive Fourier Machine Scenes
            "interactive_fourier_synthesis": ("app.scenes.math.interactive_fourier_machine", "InteractiveFourierSynthesis"),
            "interactive_fourier_epicycles": ("app.scenes.math.interactive_fourier_machine", "InteractiveFourierEpicycles"),
            "fourier_spectrum_analyzer": ("app.scenes.math.interactive_fourier_machine", "FourierSpectrumAnalyzer"),
            "fourier_transform_pairs_interactive": ("app.scenes.math.interactive_fourier_machine", "FourierTransformPairsInteractive"),
            
            # Physics scenes
            "projectile_motion": ("app.scenes.physics.mechanics", "ProjectileMotion"),
            "simple_pendulum": ("app.scenes.physics.mechanics", "SimplePendulum"),
            "spring_mass": ("app.scenes.physics.mechanics", "SpringMassSystem"),
            
            # Statistics - Basic Statistics
            "mean_median_mode": ("app.scenes.math.statistics.basic_statistics", "MeanMedianMode"),
            "variance_std_dev": ("app.scenes.math.statistics.basic_statistics", "VarianceAndStandardDeviation"),
            "box_plot": ("app.scenes.math.statistics.basic_statistics", "BoxPlot"),
            
            # Statistics - Probability Distributions
            "normal_distribution": ("app.scenes.math.statistics.distributions", "NormalDistribution"),
            "binomial_distribution": ("app.scenes.math.statistics.distributions", "BinomialDistribution"),
            "poisson_distribution": ("app.scenes.math.statistics.distributions", "PoissonDistribution"),
            "exponential_distribution": ("app.scenes.math.statistics.distributions", "ExponentialDistribution"),
            
            # Statistics - Hypothesis Testing
            "hypothesis_testing_concept": ("app.scenes.math.statistics.hypothesis_testing", "HypothesisTestingConcept"),
            "t_test": ("app.scenes.math.statistics.hypothesis_testing", "TTest"),
            "anova_visualization": ("app.scenes.math.statistics.hypothesis_testing", "ANOVAVisualization"),
            "chi_square_test": ("app.scenes.math.statistics.hypothesis_testing", "ChiSquareTest"),
            
            # Statistics - Correlation and Regression
            "correlation_regression": ("app.scenes.math.statistics.correlation", "CorrelationAndRegression"),
            "multiple_regression": ("app.scenes.math.statistics.correlation", "MultipleRegression"),
            "covariance_matrix": ("app.scenes.math.statistics.correlation", "CovarianceMatrix"),
            "time_series": ("app.scenes.math.statistics.correlation", "TimeSeries"),
            
            # Statistics - Advanced Topics
            "bayesian_inference": ("app.scenes.math.statistics.advanced_topics", "BayesianInference"),
            "markov_chains": ("app.scenes.math.statistics.advanced_topics", "MarkovChains"),
            "maximum_likelihood": ("app.scenes.math.statistics.advanced_topics", "MaximumLikelihoodEstimation"),
            "monte_carlo_methods": ("app.scenes.math.statistics.advanced_topics", "MonteCarloMethods"),
            "kernel_density_estimation": ("app.scenes.math.statistics.advanced_topics", "KernelDensityEstimation"),
            "bootstrap_confidence_intervals": ("app.scenes.math.statistics.advanced_topics", "BootstrapConfidenceIntervals"),
            
            # Chemistry - Atomic Structure
            "electron_orbital_visualization": ("app.scenes.chemistry.atomic_structure", "ElectronOrbitalVisualization"),
            "bohr_model": ("app.scenes.chemistry.atomic_structure", "BohrModel"),
            "quantum_numbers": ("app.scenes.chemistry.atomic_structure", "QuantumNumbers"),
            
            # Chemistry - Periodic Table
            "periodic_table_interactive": ("app.scenes.chemistry.periodic_table", "InteractivePeriodicTable"),
            "periodic_trends": ("app.scenes.chemistry.periodic_table", "PeriodicTrends"),
            "element_properties": ("app.scenes.chemistry.periodic_table", "ElementProperties"),
            
            # Chemistry - Chemical Bonding
            "ionic_bonding": ("app.scenes.chemistry.chemical_bonding", "IonicBonding"),
            "covalent_bonding": ("app.scenes.chemistry.chemical_bonding", "CovalentBonding"),
            "metallic_bonding": ("app.scenes.chemistry.chemical_bonding", "MetallicBonding"),
            "hybridization_visualization": ("app.scenes.chemistry.chemical_bonding", "HybridizationVisualization"),
            
            # Chemistry - Molecular Geometry
            "vsepr_theory": ("app.scenes.chemistry.molecular_geometry", "VSEPRTheory"),
            "molecular_polarity": ("app.scenes.chemistry.molecular_geometry", "MolecularPolarity"),
            "intermolecular_forces": ("app.scenes.chemistry.molecular_geometry", "IntermolecularForces"),
            
            # Chemistry - Chemical Reactions
            "chemical_reaction_animation": ("app.scenes.chemistry.chemical_reactions", "ChemicalReactionAnimation"),
            "stoichiometry_calculations": ("app.scenes.chemistry.chemical_reactions", "StoichiometryCalculations"),
            "redox_reactions": ("app.scenes.chemistry.chemical_reactions", "RedoxReactions"),
            
            # Chemistry - Gas Laws
            "kinetic_molecular_theory": ("app.scenes.chemistry.gas_laws", "KineticMolecularTheory"),
            "ideal_gas_law": ("app.scenes.chemistry.gas_laws", "IdealGasLaw"),
            "graham_law_diffusion": ("app.scenes.chemistry.gas_laws", "GrahamLawDiffusion"),
            "dalton_law_partial_pressures": ("app.scenes.chemistry.gas_laws", "DaltonLawPartialPressures"),
            "real_gas_deviation": ("app.scenes.chemistry.gas_laws", "RealGasDeviation"),
        }
        
        if animation["scene_id"] not in scene_mapping:
            raise ValueError(f"Unknown scene_id: {animation['scene_id']}")
        
        module, class_name = scene_mapping[animation["scene_id"]]
        
        # Render the scene asynchronously
        result = await renderer.render_scene(
            scene_module=module,
            scene_class=class_name,
            parameters=animation["parameters"],
            quality=animation["quality"],
            preview=animation["preview"]
        )
        
        # Update animation status
        animation["status"] = "completed"
        animation["video_url"] = result["url"]
        animations_db.set(animation_id, animation)
        
    except Exception as e:
        animation = animations_db.get(animation_id)
        if animation:
            animation["status"] = "failed"
            animation["error"] = str(e)
            animations_db.set(animation_id, animation)