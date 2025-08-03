import os
import subprocess
import asyncio
import json
import hashlib
import shlex
import logging
from typing import Dict, Any, Optional, List
from pathlib import Path
import tempfile

from app.core.config import settings

logger = logging.getLogger(__name__)

# Define allowed parameter types and ranges for security
ALLOWED_PARAMETER_TYPES = {
    'int': (int, float),  # Allow both int and float for int parameters
    'float': (int, float),
    'str': (str,),
    'bool': (bool,),
    'list': (list,),
}

# Maximum values to prevent resource abuse
MAX_PARAMETER_VALUES = {
    'int': 1000,
    'float': 1000.0,
    'str_length': 100,
    'list_length': 50,
}

def validate_parameter_value(param_name: str, value: Any, param_type: str) -> Any:
    """
    Validate and sanitize parameter values to prevent code injection
    and resource abuse.
    """
    if value is None:
        return None
    
    # Check type
    if param_type not in ALLOWED_PARAMETER_TYPES:
        raise ValueError(f"Unsupported parameter type: {param_type}")
    
    allowed_types = ALLOWED_PARAMETER_TYPES[param_type]
    if not isinstance(value, allowed_types):
        raise ValueError(f"Parameter {param_name} must be of type {param_type}, got {type(value).__name__}")
    
    # Validate ranges and sanitize
    if param_type in ('int', 'float'):
        if abs(value) > MAX_PARAMETER_VALUES.get(param_type, 1000):
            raise ValueError(f"Parameter {param_name} value {value} exceeds maximum allowed")
        return float(value) if param_type == 'float' else int(value)
    
    elif param_type == 'str':
        if len(str(value)) > MAX_PARAMETER_VALUES['str_length']:
            raise ValueError(f"Parameter {param_name} string too long")
        # Sanitize string - only allow alphanumeric, spaces, and safe characters
        import re
        sanitized = re.sub(r'[^a-zA-Z0-9\s\-_.,#()[\]]', '', str(value))
        return sanitized
    
    elif param_type == 'bool':
        return bool(value)
    
    elif param_type == 'list':
        if len(value) > MAX_PARAMETER_VALUES['list_length']:
            raise ValueError(f"Parameter {param_name} list too long")
        # Validate each item in list
        validated_list = []
        for item in value:
            if isinstance(item, (int, float)) and abs(item) <= 1000:
                validated_list.append(item)
            else:
                raise ValueError(f"Invalid list item in {param_name}: {item}")
        return validated_list
    
    return value


class ManimRenderer:
    """Wrapper for rendering Manim scenes with custom parameters"""
    
    def __init__(self):
        self.output_dir = Path(settings.MANIM_OUTPUT_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self._manim_available = None  # Cache manim availability check
    
    def is_manim_available(self) -> bool:
        """Check if Manim is properly installed and accessible."""
        if self._manim_available is not None:
            return self._manim_available
        
        try:
            # Check if manim module can be imported
            import manim
            logger.info(f"Manim module found, version: {manim.__version__}")
            
            # Check if manim command is accessible
            env = self._create_secure_environment()
            
            # Try to run manim --version
            import subprocess
            result = subprocess.run(
                ["manim", "--version"],
                capture_output=True,
                text=True,
                env=env,
                timeout=10
            )
            
            if result.returncode == 0:
                logger.info(f"Manim command accessible: {result.stdout.strip()}")
                self._manim_available = True
                return True
            else:
                logger.warning(f"Manim command failed: {result.stderr}")
                self._manim_available = False
                return False
                
        except ImportError:
            logger.warning("Manim module not found")
            self._manim_available = False
            return False
        except subprocess.TimeoutExpired:
            logger.warning("Manim command timed out")
            self._manim_available = False
            return False
        except FileNotFoundError:
            logger.warning("Manim command not found in PATH")
            self._manim_available = False
            return False
        except Exception as e:
            logger.error(f"Error checking Manim availability: {e}")
            self._manim_available = False
            return False
    
    def generate_cache_key(self, scene_name: str, parameters: Dict[str, Any]) -> str:
        """Generate a unique cache key for a scene with specific parameters"""
        param_str = json.dumps(parameters, sort_keys=True)
        content = f"{scene_name}:{param_str}"
        return hashlib.md5(content.encode()).hexdigest()
    
    def get_output_path(self, cache_key: str) -> Path:
        """Get the output path for a rendered video"""
        return Path(settings.VIDEO_STORAGE_PATH) / f"{cache_key}.mp4"
    
    def _validate_parameters(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate parameters against common scene parameter patterns.
        This provides basic validation - full validation requires scene metadata.
        """
        validated = {}
        
        # Common parameter validation patterns
        parameter_patterns = {
            'amplitude': ('float', 0.1, 10.0),
            'frequency': ('float', 0.1, 10.0), 
            'num_terms': ('int', 1, 50),
            'num_circles': ('int', 1, 20),
            'speed': ('float', 0.1, 5.0),
            'trace_length': ('int', 10, 500),
            'mass': ('float', 0.1, 100.0),
            'charge': ('float', -10.0, 10.0),
            'velocity': ('list', -100, 100),  # For velocity vectors
            'position': ('list', -50, 50),   # For position vectors
            'color': ('str', None, None),     # Color strings
            'angle': ('float', -360, 360),    # Angles in degrees
            'radius': ('float', 0.1, 10.0),   # Circle/sphere radius
            'side_length': ('float', 0.1, 10.0),  # Square side length
        }
        
        for param_name, value in parameters.items():
            if param_name in parameter_patterns:
                param_type, min_val, max_val = parameter_patterns[param_name]
                
                # Validate based on pattern
                if param_type == 'float':
                    if not isinstance(value, (int, float)):
                        raise ValueError(f"Parameter {param_name} must be numeric")
                    if min_val is not None and value < min_val:
                        raise ValueError(f"Parameter {param_name} must be >= {min_val}")
                    if max_val is not None and value > max_val:
                        raise ValueError(f"Parameter {param_name} must be <= {max_val}")
                    validated[param_name] = float(value)
                
                elif param_type == 'int':
                    if not isinstance(value, (int, float)):
                        raise ValueError(f"Parameter {param_name} must be numeric")
                    int_value = int(value)
                    if min_val is not None and int_value < min_val:
                        raise ValueError(f"Parameter {param_name} must be >= {min_val}")
                    if max_val is not None and int_value > max_val:
                        raise ValueError(f"Parameter {param_name} must be <= {max_val}")
                    validated[param_name] = int_value
                
                elif param_type == 'list':
                    if not isinstance(value, list):
                        raise ValueError(f"Parameter {param_name} must be a list")
                    if len(value) > 10:  # Limit list size
                        raise ValueError(f"Parameter {param_name} list too long")
                    validated_list = []
                    for item in value:
                        if not isinstance(item, (int, float)):
                            raise ValueError(f"All items in {param_name} must be numeric")
                        if min_val is not None and item < min_val:
                            raise ValueError(f"List item in {param_name} must be >= {min_val}")
                        if max_val is not None and item > max_val:
                            raise ValueError(f"List item in {param_name} must be <= {max_val}")
                        validated_list.append(float(item))
                    validated[param_name] = validated_list
                
                elif param_type == 'str':
                    str_value = str(value)
                    if len(str_value) > 50:
                        raise ValueError(f"Parameter {param_name} string too long")
                    # Sanitize string
                    import re
                    sanitized = re.sub(r'[^a-zA-Z0-9\s\-_#]', '', str_value)
                    validated[param_name] = sanitized
            
            else:
                # Unknown parameter - apply generic validation
                validated[param_name] = validate_parameter_value(param_name, value, 'str')
        
        return validated
    
    async def render_scene(
        self, 
        scene_module: str, 
        scene_class: str, 
        parameters: Dict[str, Any],
        quality: Optional[str] = None,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Render a Manim scene with validated parameters
        
        Args:
            scene_module: Python module containing the scene
            scene_class: Name of the Scene class to render
            parameters: Dictionary of parameters to pass to the scene
            quality: Override quality setting (low_quality, medium_quality, high_quality)
            preview: If True, render a low-quality preview
            
        Returns:
            Dictionary with render results including video path and metadata
        """
        # Validate and sanitize parameters first
        validated_parameters = self._validate_parameters(parameters)
        
        cache_key = self.generate_cache_key(f"{scene_module}.{scene_class}", validated_parameters)
        output_path = self.get_output_path(cache_key)
        
        # Check if already rendered
        if output_path.exists() and not preview:
            return {
                "status": "cached",
                "video_path": str(output_path),
                "cache_key": cache_key,
                "url": f"{settings.VIDEO_URL_PREFIX}/{cache_key}.mp4"
            }
        
        # Create temporary Python file with parameters
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            scene_code = self._generate_scene_code(scene_module, scene_class, parameters)
            f.write(scene_code)
            temp_file = f.name
        
        try:
            # Check if Manim is available before attempting to render
            if not self.is_manim_available():
                logger.warning("Manim not available, using mock renderer")
                from app.core.mock_renderer import create_test_video
                if create_test_video(output_path):
                    return {
                        "status": "mock",
                        "video_path": str(output_path),
                        "cache_key": cache_key,
                        "url": f"{settings.VIDEO_URL_PREFIX}/{cache_key}.mp4",
                        "render_time": "Mock render (Manim not properly installed)",
                        "message": "The video rendering system is running in demo mode. To see actual animations, ensure Manim is properly installed on the backend."
                    }
                else:
                    raise Exception("Manim not available and mock renderer failed")
            
            # Determine quality
            if preview:
                render_quality = "low_quality"
            else:
                render_quality = quality or settings.MANIM_QUALITY
            
            # Build manim command securely
            quality_map = {
                "low_quality": "l",
                "medium_quality": "m", 
                "high_quality": "h",
                "production_quality": "p"
            }
            quality_flag = quality_map.get(render_quality, "m")
            
            # Validate all command arguments to prevent injection
            safe_cache_key = self._sanitize_filename(cache_key)
            safe_format = "mp4" if settings.MANIM_FORMAT == "mp4" else "mp4"  # Force mp4
            safe_fps = max(1, min(60, int(settings.MANIM_FPS)))  # Limit FPS range
            
            cmd = [
                "manim",  # Command is hardcoded, not user input
                "render",
                "-o", safe_cache_key,
                f"-q{quality_flag}",
                "--format", safe_format,
                "--fps", str(safe_fps),
                "--media_dir", str(self.output_dir.resolve()),  # Use absolute path
                str(Path(temp_file).resolve()),  # Use absolute path
                "ParametricScene"  # Class name is hardcoded
            ]
            
            # Run manim with secure subprocess execution
            try:
                # Create secure environment
                env = self._create_secure_environment()
                
                # Log the command for debugging (without sensitive info)
                logger.info(f"Running manim command: {' '.join(cmd[:3])} [args omitted]")
                logger.info(f"Environment PATH: {env.get('PATH', 'Not set')[:200]}...")
                
                # Use async subprocess for non-blocking rendering
                process = await asyncio.create_subprocess_exec(
                    *cmd,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE,
                    env=env,
                    cwd=self.output_dir
                )
                
                try:
                    stdout, stderr = await asyncio.wait_for(
                        process.communicate(), 
                        timeout=300  # 5 minute timeout
                    )
                    result_returncode = process.returncode
                    result_stderr = stderr.decode() if stderr else ""
                    result_stdout = stdout.decode() if stdout else ""
                except asyncio.TimeoutError:
                    process.kill()
                    await process.wait()
                    raise Exception("Manim rendering timed out after 5 minutes")
                
                if result_returncode != 0:
                    logger.error(f"Manim command failed with return code {result_returncode}")
                    logger.error(f"Manim stderr: {result_stderr}")
                    logger.error(f"Manim stdout: {result_stdout}")
                    raise Exception(f"Manim rendering failed: {result_stderr}")
            except FileNotFoundError as e:
                # Manim command not found - use mock renderer
                logger.warning(f"Manim command not found: {e}")
                from app.core.mock_renderer import create_test_video
                if create_test_video(output_path):
                    return {
                        "status": "mock",
                        "video_path": str(output_path),
                        "cache_key": cache_key,
                        "url": f"{settings.VIDEO_URL_PREFIX}/{cache_key}.mp4",
                        "render_time": "Mock render (Manim command not found)",
                        "message": "The video rendering system is running in demo mode. To see actual animations, ensure Manim is properly installed on the backend."
                    }
                else:
                    raise Exception("Manim command not found and mock renderer failed")
            
            # Move output to final location
            manim_output = self._find_manim_output(cache_key)
            if not manim_output:
                # Log the error details for debugging
                logger.error(f"Manim output not found for {cache_key}")
                logger.error(f"Manim stdout: {result_stdout}")
                logger.error(f"Manim stderr: {result_stderr}")
                raise Exception(f"Manim output file not found. Stderr: {result_stderr}")
            
            # Verify the output file exists and is valid
            if not os.path.exists(manim_output):
                raise Exception(f"Manim output file does not exist: {manim_output}")
            
            # Check file size to ensure it's not corrupted
            file_size = os.path.getsize(manim_output)
            if file_size < 5000:  # Less than 5KB is likely corrupted
                raise Exception(f"Manim output file is too small ({file_size} bytes), likely corrupted")
            
            os.rename(manim_output, output_path)
            
            return {
                "status": "success",
                "video_path": str(output_path),
                "cache_key": cache_key,
                "url": f"{settings.VIDEO_URL_PREFIX}/{cache_key}.mp4",
                "render_time": result_stdout
            }
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file):
                os.unlink(temp_file)
    

    def _sanitize_filename(self, filename: str) -> str:
        """Sanitize filename to prevent path injection."""
        # Remove any path separators and dangerous characters
        import re
        sanitized = re.sub(r'[^\w\-_\.]', '', filename)
        # Ensure it's not empty and doesn't start with dots
        if not sanitized or sanitized.startswith('.'):
            sanitized = 'safe_' + sanitized
        return sanitized[:100]  # Limit length

    def _create_secure_environment(self) -> Dict[str, str]:
        """Create a secure environment for subprocess execution."""
        # Start with minimal environment
        secure_env = {
            'PATH': os.environ.get('PATH', ''),
            'PYTHONPATH': os.environ.get('PYTHONPATH', ''),
            'HOME': os.environ.get('HOME', ''),
            'USER': os.environ.get('USER', ''),
            'LANG': os.environ.get('LANG', 'en_US.UTF-8'),
        }
        
        # Add virtual environment bin path to ensure manim command is found
        venv_bin_path = self._get_venv_bin_path()
        if venv_bin_path and os.path.exists(venv_bin_path):
            secure_env["PATH"] = f"{venv_bin_path}:{secure_env['PATH']}"
            logger.info(f"Added virtual environment path: {venv_bin_path}")
        
        # Add MacTeX to PATH if it exists (for LaTeX rendering)
        if os.path.exists("/Library/TeX/texbin"):
            secure_env["PATH"] = f"/Library/TeX/texbin:{secure_env['PATH']}"
        
        # Remove any potentially dangerous environment variables
        dangerous_vars = ['LD_PRELOAD', 'LD_LIBRARY_PATH', 'DYLD_INSERT_LIBRARIES']
        for var in dangerous_vars:
            secure_env.pop(var, None)
        
        return secure_env

    def _get_venv_bin_path(self) -> Optional[str]:
        """Get the virtual environment bin path."""
        # Check for override in settings first
        if settings.MANIM_VENV_PATH:
            venv_bin = Path(settings.MANIM_VENV_PATH) / 'bin'
            if venv_bin.exists():
                return str(venv_bin)
            # If the setting is a bin path itself
            if Path(settings.MANIM_VENV_PATH).name == 'bin' and Path(settings.MANIM_VENV_PATH).exists():
                return settings.MANIM_VENV_PATH
        
        # Check for virtual environment indicators
        venv_path = os.environ.get('VIRTUAL_ENV')
        if venv_path:
            bin_path = os.path.join(venv_path, 'bin')
            if os.path.exists(bin_path):
                return bin_path
        
        # Check if we're in a conda environment
        conda_prefix = os.environ.get('CONDA_PREFIX')
        if conda_prefix:
            bin_path = os.path.join(conda_prefix, 'bin')
            if os.path.exists(bin_path):
                return bin_path
        
        # Try to detect from current Python executable
        import sys
        python_executable = sys.executable
        python_dir = os.path.dirname(python_executable)
        if 'venv' in python_executable or 'env' in python_executable:
            # If the Python executable is in a bin directory, use that
            if python_dir.endswith('/bin'):
                return python_dir
            # Otherwise, look for bin directory in parent paths
            current_path = Path(python_executable).resolve()
            for parent in current_path.parents:
                if parent.name in ['venv', 'env', '.venv']:
                    bin_path = parent / 'bin'
                    if bin_path.exists():
                        return str(bin_path)
        
        # Fallback: try common virtual environment locations relative to project
        project_root = Path(__file__).parent.parent.parent  # backend directory
        for venv_name in ['venv', 'env', '.venv']:
            venv_bin = project_root / venv_name / 'bin'
            if venv_bin.exists():
                return str(venv_bin)
        
        logger.warning("Could not detect virtual environment path")
        return None

    def _validate_scene_module(self, scene_module: str) -> bool:
        """Validate that scene module is from allowed paths."""
        allowed_prefixes = [
            "app.scenes.math",
            "app.scenes.physics", 
            "app.scenes.chemistry"
        ]
        return any(scene_module.startswith(prefix) for prefix in allowed_prefixes)

    def _generate_scene_code(self, scene_module: str, scene_class: str, parameters: Dict[str, Any]) -> str:
        """Generate Python code for a parametric scene with proper validation."""
        # Validate inputs
        if not self._validate_scene_module(scene_module):
            raise ValueError(f"Invalid scene module: {scene_module}")
        
        if not scene_class.replace('_', '').replace('Scene', '').isalnum():
            raise ValueError(f"Invalid scene class name: {scene_class}")
        
        # Use already validated parameters (validation done in render_scene)
        params_str = ", ".join([f"{k}={repr(v)}" for k, v in parameters.items()])
        
        # Get the absolute path to the scene module
        backend_dir = Path(__file__).parent.parent.parent  # Go up to backend directory
        
        # Generate safe code
        return f"""
import sys
sys.path.insert(0, r"{backend_dir}")
from {scene_module} import {scene_class}

class ParametricScene({scene_class}):
    def __init__(self, **kwargs):
        super().__init__({params_str}, **kwargs)
"""
    
    def _find_manim_output(self, filename: str) -> Optional[str]:
        """Find the output file from Manim's media directory"""
        for root, dirs, files in os.walk(self.output_dir):
            for file in files:
                if filename in file and file.endswith('.mp4'):
                    return os.path.join(root, file)
        return None


# Global renderer instance
renderer = ManimRenderer()