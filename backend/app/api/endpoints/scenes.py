from fastapi import APIRouter, HTTPException, Query, Path
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from ...scenes import ALL_SCENES
import re

router = APIRouter()


class SceneParameter(BaseModel):
    name: str
    type: str
    default: Any
    description: str
    min: Optional[float] = None
    max: Optional[float] = None


class Scene(BaseModel):
    id: str
    name: str
    subject: str
    description: str
    parameters: List[SceneParameter]
    thumbnail: Optional[str] = None


# Convert physics engine scenes to API format
def convert_scene_to_api(scene_id: str, scene_data: Dict[str, Any]) -> Scene:
    """Convert internal scene format to API format"""
    # Determine subject from scene ID
    if scene_id in ["projectile_motion", "simple_pendulum", "wave_interference", 
                    "electric_field", "ideal_gas", "ray_optics"]:
        subject = "physics"
    elif scene_id.startswith(("electron_", "bohr_", "quantum_", "periodic_", "ionic_", 
                            "covalent_", "metallic_", "vsepr_", "molecular_", 
                            "intermolecular_", "chemical_", "stoichiometry_", 
                            "redox_", "kinetic_", "ideal_gas_", "graham_", 
                            "dalton_", "real_gas_")):
        subject = "chemistry"
    else:
        subject = "math"
    
    return Scene(
        id=scene_id,
        name=scene_data["name"],
        subject=subject,
        description=scene_data["description"],
        parameters=[
            SceneParameter(**param) for param in scene_data["parameters"]
        ]
    )


# Build scene catalog from registered scenes
# Note: ALL_SCENES contains Scene classes, not metadata dictionaries
# The scene catalog is manually defined below instead
SCENE_CATALOG = []
# for scene_id, scene_data in ALL_SCENES.items():
#     SCENE_CATALOG.append(convert_scene_to_api(scene_id, scene_data))

# Add existing math scenes
SCENE_CATALOG.extend([
    Scene(
        id="simple_circle",
        name="Simple Circle Animation",
        subject="math",
        description="Basic circle animation without LaTeX requirements",
        parameters=[
            SceneParameter(
                name="radius",
                type="float",
                default=1,
                description="Circle radius",
                min=0.5,
                max=3
            ),
            SceneParameter(
                name="color",
                type="string",
                default="#FF0000",
                description="Circle color (hex)"
            ),
        ],
    ),
    Scene(
        id="simple_square",
        name="Simple Square Animation",
        subject="math",
        description="Basic square animation without LaTeX requirements",
        parameters=[
            SceneParameter(
                name="side_length",
                type="float",
                default=1,
                description="Square side length",
                min=0.5,
                max=3
            ),
            SceneParameter(
                name="color",
                type="string",
                default="#0000FF",
                description="Square color (hex)"
            ),
        ],
    ),
    Scene(
        id="quadratic_no_latex",
        name="Quadratic Function (No LaTeX)",
        subject="math",
        description="Visualize quadratic functions without LaTeX requirements",
        parameters=[
            SceneParameter(
                name="a",
                type="float",
                default=1,
                description="Coefficient of x²",
                min=-5,
                max=5
            ),
            SceneParameter(
                name="b",
                type="float",
                default=0,
                description="Coefficient of x",
                min=-10,
                max=10
            ),
            SceneParameter(
                name="c",
                type="float",
                default=0,
                description="Constant term",
                min=-10,
                max=10
            ),
            SceneParameter(
                name="show_vertex",
                type="boolean",
                default=True,
                description="Show the vertex point"
            ),
            SceneParameter(
                name="show_roots",
                type="boolean",
                default=True,
                description="Show the roots (if they exist)"
            )
        ]
    ),
    # Interactive Fourier Machine Scenes
    Scene(
        id="interactive_fourier_synthesis",
        name="Interactive Fourier Synthesis",
        subject="math",
        description="Build complex waves from individual harmonic components with real-time parameter control",
        parameters=[
            SceneParameter(
                name="fundamental_freq",
                type="float",
                default=1.0,
                description="Fundamental frequency in Hz",
                min=0.1,
                max=5.0
            ),
            SceneParameter(
                name="harmonics",
                type="array",
                default=[1, 3, 5],
                description="List of harmonic frequencies (e.g., [1, 3, 5, 7])"
            ),
            SceneParameter(
                name="amplitudes",
                type="array",
                default=[1.0, 0.33, 0.2],
                description="Amplitude for each harmonic (e.g., [1.0, 0.33, 0.2])"
            ),
            SceneParameter(
                name="phases",
                type="array",
                default=[0, 0, 0],
                description="Phase for each harmonic in degrees (e.g., [0, 90, 180])"
            ),
            SceneParameter(
                name="show_components",
                type="boolean",
                default=True,
                description="Show individual harmonic components"
            ),
            SceneParameter(
                name="show_sum",
                type="boolean",
                default=True,
                description="Show the combined waveform"
            ),
            SceneParameter(
                name="duration",
                type="float",
                default=8.0,
                description="Animation duration in seconds",
                min=4.0,
                max=20.0
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation playback speed multiplier",
                min=0.1,
                max=3.0
            )
        ]
    ),
    Scene(
        id="interactive_fourier_epicycles",
        name="Interactive Fourier Epicycles",
        subject="math", 
        description="Visualize how rotating circles (epicycles) trace complex waveforms through Fourier analysis",
        parameters=[
            SceneParameter(
                name="coefficients",
                type="array",
                default=[
                    {"magnitude": 1.27, "frequency": 1, "phase": 0},
                    {"magnitude": 0.42, "frequency": 3, "phase": 0},
                    {"magnitude": 0.25, "frequency": 5, "phase": 0}
                ],
                description="Epicycle coefficients with magnitude, frequency, and phase"
            ),
            SceneParameter(
                name="speed",
                type="float",
                default=1.0,
                description="Animation speed multiplier",
                min=0.1,
                max=3.0
            ),
            SceneParameter(
                name="trace_length",
                type="float",
                default=100,
                description="Length of the traced path",
                min=50,
                max=300
            ),
            SceneParameter(
                name="duration",
                type="float",
                default=8.0,
                description="Animation duration in seconds",
                min=4.0,
                max=20.0
            )
        ]
    ),
    Scene(
        id="fourier_spectrum_analyzer",
        name="Fourier Spectrum Analyzer",
        subject="math",
        description="Analyze signals in both time and frequency domains with interactive spectrum display",
        parameters=[
            SceneParameter(
                name="fundamental_freq",
                type="float",
                default=1.0,
                description="Fundamental frequency in Hz",
                min=0.1,
                max=5.0
            ),
            SceneParameter(
                name="harmonics",
                type="array",
                default=[1, 3, 5, 7],
                description="List of harmonic frequencies"
            ),
            SceneParameter(
                name="amplitudes",
                type="array",
                default=[1.0, 0.33, 0.2, 0.14],
                description="Amplitude for each harmonic"
            ),
            SceneParameter(
                name="show_phase",
                type="boolean",
                default=True,
                description="Show phase information in spectrum"
            ),
            SceneParameter(
                name="duration",
                type="float",
                default=8.0,
                description="Animation duration in seconds",
                min=4.0,
                max=20.0
            )
        ]
    ),
    Scene(
        id="fourier_transform_pairs_interactive",
        name="Interactive Transform Pairs",
        subject="math",
        description="Explore the relationship between time and frequency domain representations",
        parameters=[
            SceneParameter(
                name="signal_components",
                type="array",
                default=[
                    {"frequency": 2, "amplitude": 1.0, "phase": 0},
                    {"frequency": 4, "amplitude": 0.5, "phase": 90}
                ],
                description="Signal components with frequency, amplitude, and phase"
            ),
            SceneParameter(
                name="duration",
                type="float",
                default=8.0,
                description="Animation duration in seconds",
                min=4.0,
                max=20.0
            )
        ]
    ),
    Scene(
        id="derivative_no_latex",
        name="Derivative Visualization (No LaTeX)",
        subject="math",
        description="Visualize functions and derivatives without LaTeX",
        parameters=[
            SceneParameter(
                name="func_str",
                type="string",
                default="x**2",
                description="Function expression (use 'x' as variable)"
            ),
            SceneParameter(
                name="x_range",
                type="array",
                default=[-3, 3],
                description="X-axis range [min, max]"
            )
        ]
    ),
    Scene(
        id="sine_wave",
        name="Sine Wave Animation",
        subject="math",
        description="Animated sine wave with adjustable amplitude, frequency, and phase",
        parameters=[
            SceneParameter(
                name="amplitude",
                type="float",
                default=1,
                description="Wave amplitude",
                min=0.1,
                max=3
            ),
            SceneParameter(
                name="frequency",
                type="float",
                default=1,
                description="Wave frequency",
                min=0.1,
                max=5
            ),
            SceneParameter(
                name="phase",
                type="float",
                default=0,
                description="Phase shift",
                min=0,
                max=6.28
            ),
            SceneParameter(
                name="duration",
                type="float",
                default=5,
                description="Animation duration in seconds",
                min=1,
                max=10
            )
        ]
    ),
    Scene(
        id="quadratic",
        name="Quadratic Function",
        subject="math",
        description="Visualize quadratic functions with vertex and roots",
        parameters=[
            SceneParameter(
                name="a",
                type="float",
                default=1,
                description="Coefficient of x²",
                min=-5,
                max=5
            ),
            SceneParameter(
                name="b",
                type="float",
                default=0,
                description="Coefficient of x",
                min=-10,
                max=10
            ),
            SceneParameter(
                name="c",
                type="float",
                default=0,
                description="Constant term",
                min=-10,
                max=10
            ),
            SceneParameter(
                name="show_vertex",
                type="boolean",
                default=True,
                description="Show the vertex point"
            ),
            SceneParameter(
                name="show_roots",
                type="boolean",
                default=True,
                description="Show the roots (if they exist)"
            )
        ]
    ),
    Scene(
        id="derivative",
        name="Derivative Visualization",
        subject="math",
        description="Visualize a function and its derivative",
        parameters=[
            SceneParameter(
                name="func_str",
                type="string",
                default="x**2",
                description="Function expression (use 'x' as variable)"
            ),
            SceneParameter(
                name="x_range",
                type="array",
                default=[-3, 3],
                description="X-axis range [min, max]"
            )
        ]
    ),
    # Calculus - Integration Scenes
    Scene(
        id="integration_riemann",
        name="Riemann Sum Visualization",
        subject="math",
        description="Visualize Riemann sums and numerical integration",
        parameters=[
            SceneParameter(
                name="func_str",
                type="string",
                default="x**2",
                description="Function to integrate"
            ),
            SceneParameter(
                name="x_min",
                type="float",
                default=-2,
                description="Lower bound",
                min=-5,
                max=0
            ),
            SceneParameter(
                name="x_max",
                type="float",
                default=2,
                description="Upper bound",
                min=0,
                max=5
            ),
            SceneParameter(
                name="num_rectangles",
                type="float",
                default=10,
                description="Number of rectangles",
                min=5,
                max=50
            ),
            SceneParameter(
                name="riemann_type",
                type="string",
                default="midpoint",
                description="Type: left, right, or midpoint"
            ),
            SceneParameter(
                name="show_area_value",
                type="boolean",
                default=True,
                description="Show calculated area"
            )
        ]
    ),
    Scene(
        id="integration_definite",
        name="Definite Integral",
        subject="math",
        description="Visualize definite integrals and the Fundamental Theorem of Calculus",
        parameters=[
            SceneParameter(
                name="func_str",
                type="string",
                default="x**2",
                description="Function to integrate"
            ),
            SceneParameter(
                name="x_min",
                type="float",
                default=-2,
                description="Lower bound",
                min=-5,
                max=0
            ),
            SceneParameter(
                name="x_max",
                type="float",
                default=2,
                description="Upper bound",
                min=0,
                max=5
            ),
            SceneParameter(
                name="show_ftc",
                type="boolean",
                default=True,
                description="Show Fundamental Theorem of Calculus"
            ),
            SceneParameter(
                name="antiderivative_str",
                type="string",
                default="x**3/3",
                description="Antiderivative formula (optional)"
            )
        ]
    ),
    
    # Calculus - Differentiation Scenes
    Scene(
        id="differentiation_basic",
        name="Differentiation Visualization",
        subject="math",
        description="Visualize derivatives, tangent lines, and rate of change",
        parameters=[
            SceneParameter(
                name="func_str",
                type="string",
                default="x**3 - 3*x",
                description="Function to differentiate"
            ),
            SceneParameter(
                name="x_point",
                type="float",
                default=1,
                description="Point to evaluate derivative",
                min=-3,
                max=3
            ),
            SceneParameter(
                name="show_tangent",
                type="boolean",
                default=True,
                description="Show tangent line"
            ),
            SceneParameter(
                name="show_secant_approach",
                type="boolean",
                default=True,
                description="Animate secant lines approaching tangent"
            ),
            SceneParameter(
                name="animate_derivative_graph",
                type="boolean",
                default=True,
                description="Show the derivative function"
            )
        ]
    ),
    Scene(
        id="chain_rule",
        name="Chain Rule",
        subject="math",
        description="Visualize the chain rule for composite functions",
        parameters=[
            SceneParameter(
                name="outer_func",
                type="string",
                default="x**2",
                description="Outer function f(u)"
            ),
            SceneParameter(
                name="inner_func",
                type="string",
                default="sin(x)",
                description="Inner function g(x)"
            ),
            SceneParameter(
                name="show_composition",
                type="boolean",
                default=True,
                description="Show function composition"
            ),
            SceneParameter(
                name="show_derivative_steps",
                type="boolean",
                default=True,
                description="Show step-by-step differentiation"
            )
        ]
    ),
    
    # Calculus - Limits Scenes
    Scene(
        id="limit_visualization",
        name="Limit Visualization",
        subject="math",
        description="Visualize limits and approaching values",
        parameters=[
            SceneParameter(
                name="func_str",
                type="string",
                default="(x**2 - 1)/(x - 1)",
                description="Function with limit"
            ),
            SceneParameter(
                name="limit_point",
                type="float",
                default=1,
                description="Point to approach",
                min=-3,
                max=3
            ),
            SceneParameter(
                name="approach_from",
                type="string",
                default="both",
                description="Approach from: left, right, or both"
            ),
            SceneParameter(
                name="show_table",
                type="boolean",
                default=True,
                description="Show value table"
            ),
            SceneParameter(
                name="show_epsilon_delta",
                type="boolean",
                default=False,
                description="Show epsilon-delta definition"
            )
        ]
    ),
    Scene(
        id="continuity",
        name="Continuity Types",
        subject="math",
        description="Visualize different types of discontinuities",
        parameters=[
            SceneParameter(
                name="func_type",
                type="string",
                default="removable",
                description="Type: removable, jump, infinite, or oscillating"
            ),
            SceneParameter(
                name="show_definition",
                type="boolean",
                default=True,
                description="Show continuity definition"
            )
        ]
    ),
    
    # Fourier Analysis Scenes
    Scene(
        id="fourier_series_square",
        name="Fourier Series - Square Wave",
        subject="math",
        description="Visualize how Fourier series approximates a square wave",
        parameters=[
            SceneParameter(
                name="num_terms",
                type="float",
                default=5,
                description="Number of Fourier terms",
                min=1,
                max=15
            ),
            SceneParameter(
                name="frequency",
                type="float",
                default=1,
                description="Fundamental frequency",
                min=0.5,
                max=3
            ),
            SceneParameter(
                name="amplitude",
                type="float",
                default=1,
                description="Wave amplitude",
                min=0.5,
                max=2
            ),
            SceneParameter(
                name="show_components",
                type="boolean",
                default=True,
                description="Show individual harmonic components"
            )
        ]
    ),
    Scene(
        id="fourier_series_sawtooth",
        name="Fourier Series - Sawtooth Wave",
        subject="math",
        description="Visualize Fourier series approximation of a sawtooth wave",
        parameters=[
            SceneParameter(
                name="num_terms",
                type="float",
                default=8,
                description="Number of Fourier terms",
                min=1,
                max=20
            ),
            SceneParameter(
                name="frequency",
                type="float",
                default=1,
                description="Fundamental frequency",
                min=0.5,
                max=3
            ),
            SceneParameter(
                name="amplitude",
                type="float",
                default=1,
                description="Wave amplitude",
                min=0.5,
                max=2
            )
        ]
    ),
    Scene(
        id="fourier_transform_demo",
        name="Fourier Transform Visualization",
        subject="math",
        description="Visualize time domain signals and their frequency domain representations",
        parameters=[
            SceneParameter(
                name="signal_type",
                type="string",
                default="sine",
                description="Signal type: sine, cosine, square, or pulse"
            ),
            SceneParameter(
                name="frequency",
                type="float",
                default=2,
                description="Signal frequency",
                min=0.5,
                max=5
            ),
            SceneParameter(
                name="show_phase",
                type="boolean",
                default=True,
                description="Show phase information"
            ),
            SceneParameter(
                name="show_magnitude",
                type="boolean",
                default=True,
                description="Show magnitude spectrum"
            )
        ]
    ),
    Scene(
        id="fourier_epicycles",
        name="Fourier Epicycles",
        subject="math",
        description="Visualize Fourier series as rotating circles (epicycles)",
        parameters=[
            SceneParameter(
                name="num_circles",
                type="float",
                default=5,
                description="Number of epicycles",
                min=1,
                max=10
            ),
            SceneParameter(
                name="speed",
                type="float",
                default=1,
                description="Animation speed",
                min=0.5,
                max=3
            ),
            SceneParameter(
                name="trace_length",
                type="float",
                default=100,
                description="Length of traced path",
                min=50,
                max=200
            )
        ]
    ),
    Scene(
        id="fourier_synthesis",
        name="Interactive Fourier Synthesis",
        subject="math",
        description="Build complex waveforms from harmonic components",
        parameters=[
            SceneParameter(
                name="fundamental_freq",
                type="float",
                default=1,
                description="Fundamental frequency",
                min=0.5,
                max=2
            ),
            SceneParameter(
                name="harmonics",
                type="array",
                default=[1, 3, 5, 7],
                description="Harmonic numbers [1,3,5,7]"
            ),
            SceneParameter(
                name="amplitudes",
                type="array",
                default=[1, 0.33, 0.2, 0.14],
                description="Harmonic amplitudes [1,0.33,0.2,0.14]"
            )
        ]
    ),
    Scene(
        id="fourier_transform_pairs",
        name="Fourier Transform Pairs",
        subject="math",
        description="Visualize common Fourier transform pairs",
        parameters=[
            SceneParameter(
                name="transform_type",
                type="string",
                default="gaussian",
                description="Transform pair: gaussian, rect, or delta"
            )
        ]
    ),
    
    # Statistics - Basic Statistics
    Scene(
        id="mean_median_mode",
        name="Mean, Median, and Mode",
        subject="math",
        description="Visualize measures of central tendency with interactive bar charts",
        parameters=[
            SceneParameter(
                name="data_points",
                type="array",
                default=[2, 3, 3, 4, 5, 5, 5, 6, 7, 8],
                description="Dataset for analysis"
            ),
            SceneParameter(
                name="highlight_color",
                type="string",
                default="#FF6B6B",
                description="Color for highlighting statistics"
            ),
            SceneParameter(
                name="bar_color",
                type="string",
                default="#4ECDC4",
                description="Color for bar chart"
            )
        ]
    ),
    Scene(
        id="variance_std_dev",
        name="Variance and Standard Deviation",
        subject="math",
        description="Visualize data spread and standard deviation bands",
        parameters=[
            SceneParameter(
                name="sample_size",
                type="float",
                default=20,
                description="Number of data points",
                min=10,
                max=50
            ),
            SceneParameter(
                name="distribution_type",
                type="string",
                default="normal",
                description="Distribution: normal, uniform, or exponential"
            ),
            SceneParameter(
                name="show_calculation",
                type="boolean",
                default=True,
                description="Show variance calculation steps"
            )
        ]
    ),
    Scene(
        id="box_plot",
        name="Box Plot Visualization",
        subject="math",
        description="Compare datasets using box plots with quartiles and outliers",
        parameters=[
            SceneParameter(
                name="datasets",
                type="array",
                default=[[1, 2, 3, 4, 5, 6, 7, 8, 9], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]],
                description="Multiple datasets to compare"
            ),
            SceneParameter(
                name="labels",
                type="array",
                default=["Dataset 1", "Dataset 2"],
                description="Labels for each dataset"
            ),
            SceneParameter(
                name="show_outliers",
                type="boolean",
                default=True,
                description="Display outlier points"
            )
        ]
    ),
    
    # Statistics - Probability Distributions
    Scene(
        id="normal_distribution",
        name="Normal Distribution",
        subject="math",
        description="Interactive visualization of the normal distribution with 68-95-99.7 rule",
        parameters=[
            SceneParameter(
                name="mean",
                type="float",
                default=0,
                description="Distribution mean (μ)",
                min=-5,
                max=5
            ),
            SceneParameter(
                name="std_dev",
                type="float",
                default=1,
                description="Standard deviation (σ)",
                min=0.1,
                max=3
            ),
            SceneParameter(
                name="show_percentiles",
                type="boolean",
                default=True,
                description="Show 68-95-99.7 rule"
            ),
            SceneParameter(
                name="animate_samples",
                type="boolean",
                default=True,
                description="Animate random sampling"
            ),
            SceneParameter(
                name="sample_size",
                type="float",
                default=1000,
                description="Number of samples to generate",
                min=100,
                max=5000
            )
        ]
    ),
    Scene(
        id="binomial_distribution",
        name="Binomial Distribution",
        subject="math",
        description="Visualize binomial distribution with interactive coin flips",
        parameters=[
            SceneParameter(
                name="n_trials",
                type="float",
                default=10,
                description="Number of trials",
                min=1,
                max=20
            ),
            SceneParameter(
                name="p_success",
                type="float",
                default=0.5,
                description="Probability of success",
                min=0,
                max=1
            ),
            SceneParameter(
                name="show_formula",
                type="boolean",
                default=True,
                description="Display probability formula"
            ),
            SceneParameter(
                name="animate_trials",
                type="boolean",
                default=True,
                description="Animate coin flip trials"
            )
        ]
    ),
    Scene(
        id="poisson_distribution",
        name="Poisson Distribution",
        subject="math",
        description="Visualize Poisson distribution for rare events",
        parameters=[
            SceneParameter(
                name="lambda_param",
                type="float",
                default=3,
                description="Rate parameter (λ)",
                min=0.5,
                max=10
            ),
            SceneParameter(
                name="max_k",
                type="float",
                default=15,
                description="Maximum k value to display",
                min=10,
                max=30
            ),
            SceneParameter(
                name="show_examples",
                type="boolean",
                default=True,
                description="Show real-world examples"
            )
        ]
    ),
    Scene(
        id="exponential_distribution",
        name="Exponential Distribution",
        subject="math",
        description="Visualize exponential distribution and memoryless property",
        parameters=[
            SceneParameter(
                name="lambda_param",
                type="float",
                default=1,
                description="Rate parameter (λ)",
                min=0.1,
                max=5
            ),
            SceneParameter(
                name="show_cdf",
                type="boolean",
                default=True,
                description="Show cumulative distribution function"
            ),
            SceneParameter(
                name="show_memoryless",
                type="boolean",
                default=True,
                description="Demonstrate memoryless property"
            )
        ]
    ),
    
    # Statistics - Hypothesis Testing
    Scene(
        id="hypothesis_testing_concept",
        name="Hypothesis Testing Framework",
        subject="math",
        description="Visualize Type I/II errors, power, and rejection regions",
        parameters=[
            SceneParameter(
                name="alpha",
                type="float",
                default=0.05,
                description="Significance level",
                min=0.01,
                max=0.1
            ),
            SceneParameter(
                name="test_type",
                type="string",
                default="two-tailed",
                description="Test type: one-tailed or two-tailed"
            ),
            SceneParameter(
                name="show_power",
                type="boolean",
                default=True,
                description="Show statistical power"
            ),
            SceneParameter(
                name="show_errors",
                type="boolean",
                default=True,
                description="Show Type I and II errors"
            )
        ]
    ),
    Scene(
        id="t_test",
        name="T-Test Visualization",
        subject="math",
        description="Interactive t-test for different scenarios",
        parameters=[
            SceneParameter(
                name="sample_size",
                type="float",
                default=30,
                description="Sample size per group",
                min=10,
                max=100
            ),
            SceneParameter(
                name="effect_size",
                type="float",
                default=0.5,
                description="Effect size (Cohen's d)",
                min=0,
                max=2
            ),
            SceneParameter(
                name="test_type",
                type="string",
                default="independent",
                description="Test type: independent, paired, or one-sample"
            ),
            SceneParameter(
                name="show_calculation",
                type="boolean",
                default=True,
                description="Show calculation details"
            )
        ]
    ),
    Scene(
        id="anova_visualization",
        name="ANOVA (Analysis of Variance)",
        subject="math",
        description="Visualize variance decomposition and F-distribution",
        parameters=[
            SceneParameter(
                name="n_groups",
                type="float",
                default=3,
                description="Number of groups",
                min=2,
                max=5
            ),
            SceneParameter(
                name="samples_per_group",
                type="float",
                default=20,
                description="Samples per group",
                min=10,
                max=50
            ),
            SceneParameter(
                name="show_f_distribution",
                type="boolean",
                default=True,
                description="Show F-distribution"
            ),
            SceneParameter(
                name="show_calculations",
                type="boolean",
                default=True,
                description="Show variance calculations"
            )
        ]
    ),
    Scene(
        id="chi_square_test",
        name="Chi-Square Test of Independence",
        subject="math",
        description="Test for independence between categorical variables",
        parameters=[
            SceneParameter(
                name="contingency_table",
                type="array",
                default=[[50, 30], [20, 40]],
                description="2x2 contingency table"
            ),
            SceneParameter(
                name="categories",
                type="array",
                default=["A", "B"],
                description="Category labels"
            ),
            SceneParameter(
                name="groups",
                type="array",
                default=["Group 1", "Group 2"],
                description="Group labels"
            ),
            SceneParameter(
                name="show_expected",
                type="boolean",
                default=True,
                description="Show expected frequencies"
            )
        ]
    ),
    
    # Statistics - Correlation and Regression
    Scene(
        id="correlation_regression",
        name="Correlation and Linear Regression",
        subject="math",
        description="Visualize correlation, regression lines, and residuals",
        parameters=[
            SceneParameter(
                name="correlation_strength",
                type="float",
                default=0.8,
                description="Correlation coefficient",
                min=-1,
                max=1
            ),
            SceneParameter(
                name="n_points",
                type="float",
                default=50,
                description="Number of data points",
                min=20,
                max=100
            ),
            SceneParameter(
                name="show_residuals",
                type="boolean",
                default=True,
                description="Display residual lines"
            ),
            SceneParameter(
                name="show_r_squared",
                type="boolean",
                default=True,
                description="Show R-squared value"
            )
        ]
    ),
    Scene(
        id="multiple_regression",
        name="Multiple Linear Regression",
        subject="math",
        description="Visualize regression with multiple predictors",
        parameters=[
            SceneParameter(
                name="n_features",
                type="float",
                default=3,
                description="Number of features",
                min=2,
                max=5
            ),
            SceneParameter(
                name="n_samples",
                type="float",
                default=100,
                description="Number of samples",
                min=50,
                max=200
            ),
            SceneParameter(
                name="show_3d",
                type="boolean",
                default=True,
                description="Show 3D visualization (for 2 features)"
            ),
            SceneParameter(
                name="show_coefficients",
                type="boolean",
                default=True,
                description="Display coefficient significance"
            )
        ]
    ),
    Scene(
        id="covariance_matrix",
        name="Covariance and Correlation Matrices",
        subject="math",
        description="Visualize multivariate relationships and eigendecomposition",
        parameters=[
            SceneParameter(
                name="n_variables",
                type="float",
                default=3,
                description="Number of variables",
                min=2,
                max=5
            ),
            SceneParameter(
                name="show_eigenvalues",
                type="boolean",
                default=True,
                description="Show eigenvalue decomposition"
            ),
            SceneParameter(
                name="show_correlation",
                type="boolean",
                default=True,
                description="Show correlation matrix"
            )
        ]
    ),
    Scene(
        id="time_series",
        name="Time Series Analysis",
        subject="math",
        description="Analyze time series with trend, seasonality, and autocorrelation",
        parameters=[
            SceneParameter(
                name="n_points",
                type="float",
                default=100,
                description="Number of time points",
                min=50,
                max=200
            ),
            SceneParameter(
                name="show_trend",
                type="boolean",
                default=True,
                description="Include trend component"
            ),
            SceneParameter(
                name="show_seasonality",
                type="boolean",
                default=True,
                description="Include seasonal component"
            ),
            SceneParameter(
                name="show_acf",
                type="boolean",
                default=True,
                description="Show autocorrelation function"
            )
        ]
    ),
    
    # Statistics - Advanced Topics
    Scene(
        id="bayesian_inference",
        name="Bayesian Inference",
        subject="math",
        description="Visualize prior, likelihood, and posterior distributions",
        parameters=[
            SceneParameter(
                name="prior_params",
                type="array",
                default=[2, 2],
                description="Beta prior parameters [α, β]"
            ),
            SceneParameter(
                name="data_size",
                type="float",
                default=10,
                description="Number of observations",
                min=5,
                max=50
            ),
            SceneParameter(
                name="show_sequential_update",
                type="boolean",
                default=True,
                description="Animate sequential Bayesian updates"
            )
        ]
    ),
    Scene(
        id="markov_chains",
        name="Markov Chain Dynamics",
        subject="math",
        description="Visualize state transitions and stationary distributions",
        parameters=[
            SceneParameter(
                name="transition_matrix",
                type="array",
                default=[[0.8, 0.2], [0.3, 0.7]],
                description="2x2 transition matrix"
            ),
            SceneParameter(
                name="n_steps",
                type="float",
                default=20,
                description="Number of steps to simulate",
                min=10,
                max=50
            ),
            SceneParameter(
                name="show_stationary",
                type="boolean",
                default=True,
                description="Show stationary distribution"
            )
        ]
    ),
    Scene(
        id="maximum_likelihood",
        name="Maximum Likelihood Estimation",
        subject="math",
        description="Visualize MLE optimization and likelihood surfaces",
        parameters=[
            SceneParameter(
                name="distribution",
                type="string",
                default="normal",
                description="Distribution: normal or exponential"
            ),
            SceneParameter(
                name="sample_size",
                type="float",
                default=50,
                description="Sample size",
                min=20,
                max=100
            ),
            SceneParameter(
                name="show_log_likelihood",
                type="boolean",
                default=True,
                description="Show log-likelihood function"
            ),
            SceneParameter(
                name="show_optimization",
                type="boolean",
                default=True,
                description="Show optimization surface"
            )
        ]
    ),
    Scene(
        id="monte_carlo_methods",
        name="Monte Carlo Simulation",
        subject="math",
        description="Demonstrate Monte Carlo methods for integration and sampling",
        parameters=[
            SceneParameter(
                name="target_function",
                type="string",
                default="pi",
                description="Target: pi estimation or custom function"
            ),
            SceneParameter(
                name="n_samples",
                type="float",
                default=1000,
                description="Number of samples",
                min=100,
                max=5000
            ),
            SceneParameter(
                name="show_convergence",
                type="boolean",
                default=True,
                description="Show convergence plot"
            ),
            SceneParameter(
                name="method",
                type="string",
                default="rejection",
                description="Method: rejection or importance"
            )
        ]
    ),
    Scene(
        id="kernel_density_estimation",
        name="Kernel Density Estimation",
        subject="math",
        description="Non-parametric density estimation with bandwidth selection",
        parameters=[
            SceneParameter(
                name="sample_size",
                type="float",
                default=30,
                description="Number of data points",
                min=20,
                max=100
            ),
            SceneParameter(
                name="bandwidth",
                type="float",
                default=0.5,
                description="Kernel bandwidth",
                min=0.1,
                max=2
            ),
            SceneParameter(
                name="kernel_type",
                type="string",
                default="gaussian",
                description="Kernel type: gaussian, uniform, or epanechnikov"
            ),
            SceneParameter(
                name="show_individual_kernels",
                type="boolean",
                default=True,
                description="Show individual kernel functions"
            )
        ]
    ),
    Scene(
        id="bootstrap_confidence_intervals",
        name="Bootstrap Confidence Intervals",
        subject="math",
        description="Construct confidence intervals using bootstrap resampling",
        parameters=[
            SceneParameter(
                name="sample_size",
                type="float",
                default=30,
                description="Original sample size",
                min=20,
                max=100
            ),
            SceneParameter(
                name="n_bootstrap",
                type="float",
                default=1000,
                description="Number of bootstrap samples",
                min=500,
                max=5000
            ),
            SceneParameter(
                name="statistic",
                type="string",
                default="mean",
                description="Statistic: mean or median"
            ),
            SceneParameter(
                name="show_distribution",
                type="boolean",
                default=True,
                description="Show bootstrap distribution"
            )
        ]
    ),
    
    # Chemistry - Atomic Structure
    Scene(
        id="electron_orbital_visualization",
        name="Electron Orbital Visualization",
        subject="chemistry",
        description="Visualizes electron orbitals and quantum mechanics concepts",
        parameters=[
            SceneParameter(
                name="orbital_type",
                type="string",
                default="s",
                description="Orbital type (s, p, d, f)"
            ),
            SceneParameter(
                name="n",
                type="float",
                default=1,
                description="Principal quantum number",
                min=1,
                max=4
            ),
            SceneParameter(
                name="l",
                type="float",
                default=0,
                description="Azimuthal quantum number",
                min=0,
                max=3
            ),
            SceneParameter(
                name="m",
                type="float",
                default=0,
                description="Magnetic quantum number",
                min=-3,
                max=3
            ),
            SceneParameter(
                name="show_probability",
                type="boolean",
                default=True,
                description="Show electron probability density"
            ),
            SceneParameter(
                name="rotation_speed",
                type="float",
                default=0.5,
                description="Orbital rotation speed",
                min=0.1,
                max=2.0
            ),
            SceneParameter(
                name="color_scheme",
                type="string",
                default="default",
                description="Color scheme: default, phase, or gradient"
            )
        ]
    ),
    Scene(
        id="bohr_model",
        name="Bohr Model Animation",
        subject="chemistry",
        description="Animated Bohr model of atoms with electron transitions",
        parameters=[
            SceneParameter(
                name="element",
                type="string",
                default="hydrogen",
                description="Element name (hydrogen, helium, lithium, etc.)"
            ),
            SceneParameter(
                name="num_electrons",
                type="float",
                default=1,
                description="Number of electrons",
                min=1,
                max=18
            ),
            SceneParameter(
                name="show_transitions",
                type="boolean",
                default=True,
                description="Show electron transitions"
            ),
            SceneParameter(
                name="orbit_speed",
                type="float",
                default=1.0,
                description="Electron orbit speed",
                min=0.1,
                max=3.0
            ),
            SceneParameter(
                name="show_energy_levels",
                type="boolean",
                default=True,
                description="Show energy level diagram"
            )
        ]
    ),
    Scene(
        id="quantum_numbers",
        name="Quantum Numbers and Electron Configuration",
        subject="chemistry",
        description="Explains quantum numbers and electron configuration",
        parameters=[
            SceneParameter(
                name="show_aufbau",
                type="boolean",
                default=True,
                description="Show Aufbau principle"
            ),
            SceneParameter(
                name="show_hund",
                type="boolean",
                default=True,
                description="Show Hund's rule"
            ),
            SceneParameter(
                name="show_pauli",
                type="boolean",
                default=True,
                description="Show Pauli exclusion principle"
            ),
            SceneParameter(
                name="element",
                type="string",
                default="oxygen",
                description="Element for electron configuration"
            )
        ]
    ),
    
    # Chemistry - Periodic Table
    Scene(
        id="periodic_table_interactive",
        name="Interactive Periodic Table",
        subject="chemistry",
        description="Interactive periodic table with element properties and trends",
        parameters=[
            SceneParameter(
                name="highlight_group",
                type="string",
                default="",
                description="Group to highlight: metals, nonmetals, metalloids, noble_gases, halogens"
            ),
            SceneParameter(
                name="show_trend",
                type="string",
                default="",
                description="Trend to visualize: atomic_radius, electronegativity, ionization_energy"
            ),
            SceneParameter(
                name="show_orbitals",
                type="boolean",
                default=False,
                description="Show electron orbitals for elements"
            ),
            SceneParameter(
                name="zoom_element",
                type="string",
                default="",
                description="Element symbol to zoom to"
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation speed",
                min=0.5,
                max=2.0
            )
        ]
    ),
    Scene(
        id="periodic_trends",
        name="Periodic Trends Visualization",
        subject="chemistry",
        description="Animated visualization of periodic trends",
        parameters=[
            SceneParameter(
                name="trend_type",
                type="string",
                default="all",
                description="Trend type: all, atomic_radius, ionization_energy, electronegativity"
            ),
            SceneParameter(
                name="show_exceptions",
                type="boolean",
                default=True,
                description="Highlight exceptions to trends"
            ),
            SceneParameter(
                name="animation_style",
                type="string",
                default="wave",
                description="Animation style: wave, sequential, simultaneous"
            )
        ]
    ),
    Scene(
        id="element_properties",
        name="Element Properties Explorer",
        subject="chemistry",
        description="Detailed visualization of element properties",
        parameters=[
            SceneParameter(
                name="element",
                type="string",
                default="carbon",
                description="Element name"
            ),
            SceneParameter(
                name="show_isotopes",
                type="boolean",
                default=True,
                description="Show isotope information"
            ),
            SceneParameter(
                name="show_compounds",
                type="boolean",
                default=True,
                description="Show common compounds"
            ),
            SceneParameter(
                name="show_allotropes",
                type="boolean",
                default=True,
                description="Show allotrope structures"
            )
        ]
    ),
    
    # Chemistry - Chemical Bonding
    Scene(
        id="ionic_bonding",
        name="Ionic Bonding Animation",
        subject="chemistry",
        description="Visualizes ionic bonding with electron transfer",
        parameters=[
            SceneParameter(
                name="metal",
                type="string",
                default="sodium",
                description="Metal element (sodium, potassium, magnesium, etc.)"
            ),
            SceneParameter(
                name="nonmetal",
                type="string",
                default="chlorine",
                description="Nonmetal element (chlorine, oxygen, fluorine, etc.)"
            ),
            SceneParameter(
                name="show_lattice",
                type="boolean",
                default=True,
                description="Show ionic crystal lattice"
            ),
            SceneParameter(
                name="show_energy",
                type="boolean",
                default=True,
                description="Show energy changes"
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation speed",
                min=0.5,
                max=2.0
            )
        ]
    ),
    Scene(
        id="covalent_bonding",
        name="Covalent Bonding Animation",
        subject="chemistry",
        description="Visualizes covalent bonding with electron sharing",
        parameters=[
            SceneParameter(
                name="molecule",
                type="string",
                default="water",
                description="Molecule: water, methane, oxygen, nitrogen"
            ),
            SceneParameter(
                name="show_orbitals",
                type="boolean",
                default=True,
                description="Show orbital overlap"
            ),
            SceneParameter(
                name="show_polarity",
                type="boolean",
                default=True,
                description="Show molecular polarity"
            ),
            SceneParameter(
                name="bond_type",
                type="string",
                default="single",
                description="Bond type: single, double, triple"
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation speed",
                min=0.5,
                max=2.0
            )
        ]
    ),
    Scene(
        id="metallic_bonding",
        name="Metallic Bonding Visualization",
        subject="chemistry",
        description="Visualizes metallic bonding and properties",
        parameters=[
            SceneParameter(
                name="metal",
                type="string",
                default="copper",
                description="Metal: copper, iron, gold, silver, aluminum"
            ),
            SceneParameter(
                name="show_properties",
                type="boolean",
                default=True,
                description="Demonstrate metallic properties"
            ),
            SceneParameter(
                name="show_band_theory",
                type="boolean",
                default=True,
                description="Show band theory"
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation speed",
                min=0.5,
                max=2.0
            )
        ]
    ),
    Scene(
        id="hybridization_visualization",
        name="Orbital Hybridization",
        subject="chemistry",
        description="Visualizes orbital hybridization",
        parameters=[
            SceneParameter(
                name="hybridization_type",
                type="string",
                default="sp3",
                description="Hybridization: sp, sp2, sp3"
            ),
            SceneParameter(
                name="molecule",
                type="string",
                default="methane",
                description="Example molecule"
            ),
            SceneParameter(
                name="show_process",
                type="boolean",
                default=True,
                description="Show hybridization process"
            )
        ]
    ),
    
    # Chemistry - Molecular Geometry
    Scene(
        id="vsepr_theory",
        name="VSEPR Theory Visualization",
        subject="chemistry",
        description="Visualizes VSEPR theory and molecular shapes",
        parameters=[
            SceneParameter(
                name="electron_pairs",
                type="float",
                default=4,
                description="Total electron pairs",
                min=2,
                max=6
            ),
            SceneParameter(
                name="lone_pairs",
                type="float",
                default=0,
                description="Number of lone pairs",
                min=0,
                max=4
            ),
            SceneParameter(
                name="show_theory",
                type="boolean",
                default=True,
                description="Explain VSEPR theory"
            ),
            SceneParameter(
                name="show_examples",
                type="boolean",
                default=True,
                description="Show real molecular examples"
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation speed",
                min=0.5,
                max=2.0
            )
        ]
    ),
    Scene(
        id="molecular_polarity",
        name="Molecular Polarity Visualization",
        subject="chemistry",
        description="Visualizes molecular polarity and dipole moments",
        parameters=[
            SceneParameter(
                name="molecule",
                type="string",
                default="water",
                description="Molecule: water, carbon_dioxide, ammonia, methane, boron_trifluoride"
            ),
            SceneParameter(
                name="show_electronegativity",
                type="boolean",
                default=True,
                description="Show electronegativity values"
            ),
            SceneParameter(
                name="show_dipole_vectors",
                type="boolean",
                default=True,
                description="Show bond dipole vectors"
            ),
            SceneParameter(
                name="show_net_dipole",
                type="boolean",
                default=True,
                description="Show net molecular dipole"
            )
        ]
    ),
    Scene(
        id="intermolecular_forces",
        name="Intermolecular Forces",
        subject="chemistry",
        description="Visualizes different types of intermolecular forces",
        parameters=[
            SceneParameter(
                name="force_type",
                type="string",
                default="all",
                description="Force type: all, london, dipole, hydrogen"
            ),
            SceneParameter(
                name="show_strength",
                type="boolean",
                default=True,
                description="Compare force strengths"
            ),
            SceneParameter(
                name="show_examples",
                type="boolean",
                default=True,
                description="Show molecular examples"
            )
        ]
    ),
    
    # Chemistry - Chemical Reactions
    Scene(
        id="chemical_reaction_animation",
        name="Chemical Reaction Visualization",
        subject="chemistry",
        description="Visualizes chemical reactions with balanced equations",
        parameters=[
            SceneParameter(
                name="reaction_type",
                type="string",
                default="synthesis",
                description="Reaction type: synthesis, decomposition, single_replacement, double_replacement, combustion"
            ),
            SceneParameter(
                name="show_balancing",
                type="boolean",
                default=True,
                description="Show equation balancing steps"
            ),
            SceneParameter(
                name="show_conservation",
                type="boolean",
                default=True,
                description="Demonstrate conservation of mass"
            ),
            SceneParameter(
                name="animation_speed",
                type="float",
                default=1.0,
                description="Animation speed",
                min=0.5,
                max=2.0
            )
        ]
    ),
    Scene(
        id="stoichiometry_calculations",
        name="Stoichiometry Calculations",
        subject="chemistry",
        description="Visualizes stoichiometry calculations and conversions",
        parameters=[
            SceneParameter(
                name="problem_type",
                type="string",
                default="mole_ratio",
                description="Problem type: mole_ratio, mass_to_mass, limiting_reagent, percent_yield"
            ),
            SceneParameter(
                name="show_steps",
                type="boolean",
                default=True,
                description="Show calculation steps"
            ),
            SceneParameter(
                name="show_units",
                type="boolean",
                default=True,
                description="Show unit conversions"
            )
        ]
    ),
    Scene(
        id="redox_reactions",
        name="Oxidation-Reduction Reactions",
        subject="chemistry",
        description="Visualizes oxidation-reduction reactions",
        parameters=[
            SceneParameter(
                name="reaction_type",
                type="string",
                default="simple",
                description="Reaction type: simple, complex, half_reactions"
            ),
            SceneParameter(
                name="show_electron_transfer",
                type="boolean",
                default=True,
                description="Show electron transfer animation"
            ),
            SceneParameter(
                name="show_oxidation_states",
                type="boolean",
                default=True,
                description="Show oxidation state changes"
            )
        ]
    ),
    
    # Chemistry - Gas Laws
    Scene(
        id="kinetic_molecular_theory",
        name="Kinetic Molecular Theory",
        subject="chemistry",
        description="Visualizes the kinetic molecular theory of gases",
        parameters=[
            SceneParameter(
                name="temperature",
                type="float",
                default=300,
                description="Temperature in Kelvin",
                min=100,
                max=500
            ),
            SceneParameter(
                name="num_particles",
                type="float",
                default=20,
                description="Number of gas particles",
                min=10,
                max=50
            ),
            SceneParameter(
                name="show_distribution",
                type="boolean",
                default=True,
                description="Show speed distribution"
            ),
            SceneParameter(
                name="show_collisions",
                type="boolean",
                default=True,
                description="Show particle collisions"
            ),
            SceneParameter(
                name="container_size",
                type="float",
                default=4,
                description="Container size",
                min=2,
                max=6
            )
        ]
    ),
    Scene(
        id="ideal_gas_law",
        name="Ideal Gas Law Visualization",
        subject="chemistry",
        description="Visualizes the ideal gas law PV = nRT",
        parameters=[
            SceneParameter(
                name="show_relationships",
                type="boolean",
                default=True,
                description="Demonstrate variable relationships"
            ),
            SceneParameter(
                name="show_calculations",
                type="boolean",
                default=True,
                description="Show sample calculations"
            )
        ]
    ),
    Scene(
        id="graham_law_diffusion",
        name="Graham's Law of Diffusion",
        subject="chemistry",
        description="Visualizes Graham's Law of Diffusion",
        parameters=[
            SceneParameter(
                name="gas1",
                type="string",
                default="NH3",
                description="First gas (e.g., NH3, HCl)"
            ),
            SceneParameter(
                name="gas2",
                type="string",
                default="HCl",
                description="Second gas"
            ),
            SceneParameter(
                name="show_calculation",
                type="boolean",
                default=True,
                description="Show calculation steps"
            ),
            SceneParameter(
                name="show_experiment",
                type="boolean",
                default=True,
                description="Show diffusion experiment"
            )
        ]
    ),
    Scene(
        id="dalton_law_partial_pressures",
        name="Dalton's Law of Partial Pressures",
        subject="chemistry",
        description="Visualizes Dalton's Law of Partial Pressures",
        parameters=[
            SceneParameter(
                name="show_mixing",
                type="boolean",
                default=True,
                description="Show gas mixing animation"
            ),
            SceneParameter(
                name="show_calculation",
                type="boolean",
                default=True,
                description="Show partial pressure calculations"
            )
        ]
    ),
    Scene(
        id="real_gas_deviation",
        name="Real vs Ideal Gas Behavior",
        subject="chemistry",
        description="Shows deviations from ideal gas behavior",
        parameters=[
            SceneParameter(
                name="show_van_der_waals",
                type="boolean",
                default=True,
                description="Show Van der Waals equation"
            ),
            SceneParameter(
                name="show_conditions",
                type="boolean",
                default=True,
                description="Show deviation conditions"
            )
        ]
    )
])


@router.get("/", response_model=List[Scene])
async def list_scenes(
    subject: Optional[str] = Query(None, regex="^(math|physics|chemistry)$")
) -> List[Scene]:
    """List all available animation scenes, optionally filtered by subject"""
    if subject:
        # Validate subject parameter
        if subject not in ["math", "physics", "chemistry"]:
            raise HTTPException(status_code=400, detail="Invalid subject")
        return [scene for scene in SCENE_CATALOG if scene.subject == subject]
    return SCENE_CATALOG


@router.get("/{scene_id}", response_model=Scene)
async def get_scene(scene_id: str = Path(..., min_length=1, max_length=100)) -> Scene:
    """Get details of a specific scene"""
    # Validate scene_id format
    if not re.match(r'^[a-zA-Z0-9_]+$', scene_id):
        raise HTTPException(status_code=400, detail="Invalid scene ID format")
    
    for scene in SCENE_CATALOG:
        if scene.id == scene_id:
            return scene
    
    raise HTTPException(status_code=404, detail="Scene not found")


@router.get("/subjects/list", response_model=List[str])
async def list_subjects() -> List[str]:
    """List all available subjects"""
    subjects = list(set(scene.subject for scene in SCENE_CATALOG))
    return sorted(subjects)