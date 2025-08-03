"""System status and diagnostics endpoints"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import os
import sys
import subprocess
import logging
from pathlib import Path

from app.core.manim_wrapper import renderer
from app.core.config import settings

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/status")
async def get_system_status() -> Dict[str, Any]:
    """Get system status including Manim installation"""
    
    # Check Python environment
    python_info = {
        "version": sys.version,
        "executable": sys.executable,
        "path": sys.path[:3]  # First 3 entries for brevity
    }
    
    # Check virtual environment
    venv_info = {
        "VIRTUAL_ENV": os.environ.get('VIRTUAL_ENV'),
        "CONDA_PREFIX": os.environ.get('CONDA_PREFIX'),
        "detected_venv_bin": renderer._get_venv_bin_path()
    }
    
    # Check PATH
    path_info = {
        "PATH": os.environ.get('PATH', '')[:500],  # First 500 chars
        "which_python": subprocess.run(['which', 'python'], capture_output=True, text=True).stdout.strip(),
        "which_manim": subprocess.run(['which', 'manim'], capture_output=True, text=True).stdout.strip()
    }
    
    # Check Manim module
    manim_module_info = {}
    try:
        import manim
        manim_module_info = {
            "installed": True,
            "version": manim.__version__,
            "location": manim.__file__
        }
    except ImportError as e:
        manim_module_info = {
            "installed": False,
            "error": str(e)
        }
    
    # Check Manim command availability
    manim_command_info = {}
    try:
        result = subprocess.run(
            ['manim', '--version'], 
            capture_output=True, 
            text=True, 
            timeout=10,
            env=renderer._create_secure_environment()
        )
        manim_command_info = {
            "accessible": result.returncode == 0,
            "version_output": result.stdout.strip() if result.returncode == 0 else None,
            "error": result.stderr.strip() if result.returncode != 0 else None
        }
    except FileNotFoundError:
        manim_command_info = {
            "accessible": False,
            "error": "manim command not found"
        }
    except subprocess.TimeoutExpired:
        manim_command_info = {
            "accessible": False,
            "error": "manim command timed out"
        }
    except Exception as e:
        manim_command_info = {
            "accessible": False,
            "error": str(e)
        }
    
    # Check Manim availability using renderer
    manim_renderer_status = {
        "is_available": renderer.is_manim_available(),
        "cache_status": renderer._manim_available
    }
    
    # Check directories
    directory_info = {
        "output_dir": {
            "path": settings.MANIM_OUTPUT_DIR,
            "exists": os.path.exists(settings.MANIM_OUTPUT_DIR),
            "writable": os.access(settings.MANIM_OUTPUT_DIR, os.W_OK) if os.path.exists(settings.MANIM_OUTPUT_DIR) else False
        },
        "video_storage": {
            "path": settings.VIDEO_STORAGE_PATH,
            "exists": os.path.exists(settings.VIDEO_STORAGE_PATH),
            "writable": os.access(settings.VIDEO_STORAGE_PATH, os.W_OK) if os.path.exists(settings.VIDEO_STORAGE_PATH) else False
        }
    }
    
    return {
        "python": python_info,
        "virtual_environment": venv_info,
        "path": path_info,
        "manim_module": manim_module_info,
        "manim_command": manim_command_info,
        "manim_renderer": manim_renderer_status,
        "directories": directory_info,
        "settings": {
            "MANIM_VENV_PATH": settings.MANIM_VENV_PATH,
            "MANIM_QUALITY": settings.MANIM_QUALITY,
            "MANIM_OUTPUT_DIR": settings.MANIM_OUTPUT_DIR
        }
    }

@router.get("/manim/test")
async def test_manim_render() -> Dict[str, Any]:
    """Test Manim rendering with a simple scene"""
    try:
        # Try to render a simple test scene
        test_parameters = {"amplitude": 1.0, "frequency": 1.0}
        
        result = await renderer.render_scene(
            scene_module="app.scenes.math.sine_wave",
            scene_class="SineWave", 
            parameters=test_parameters,
            preview=True
        )
        
        return {
            "success": True,
            "result": result
        }
        
    except Exception as e:
        logger.error(f"Manim test render failed: {e}")
        return {
            "success": False,
            "error": str(e)
        }

@router.post("/manim/reset-cache")
async def reset_manim_cache() -> Dict[str, str]:
    """Reset Manim availability cache"""
    renderer._manim_available = None
    is_available = renderer.is_manim_available()
    
    return {
        "message": "Manim cache reset",
        "is_available": is_available
    }