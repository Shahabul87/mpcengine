#!/usr/bin/env python3
"""Test the Manim wrapper directly"""

import asyncio
import os
import sys
from pathlib import Path

# Add the app to the path
sys.path.insert(0, str(Path(__file__).parent))

from app.core.manim_wrapper import renderer
from app.core.config import settings

async def test_manim_wrapper():
    """Test the ManimRenderer directly"""
    
    print("=" * 60)
    print("MANIM WRAPPER TEST")
    print("=" * 60)
    
    # Test configuration
    print(f"\n1. CONFIGURATION:")
    print(f"   MANIM_VENV_PATH: {settings.MANIM_VENV_PATH}")
    print(f"   MANIM_OUTPUT_DIR: {settings.MANIM_OUTPUT_DIR}")
    print(f"   VIDEO_STORAGE_PATH: {settings.VIDEO_STORAGE_PATH}")
    
    # Test venv detection
    print(f"\n2. VENV DETECTION:")
    venv_bin_path = renderer._get_venv_bin_path()
    print(f"   Detected venv bin path: {venv_bin_path}")
    
    if venv_bin_path:
        manim_path = Path(venv_bin_path) / 'manim'
        print(f"   Manim executable path: {manim_path}")
        print(f"   Manim executable exists: {manim_path.exists()}")
    
    # Test secure environment
    print(f"\n3. SECURE ENVIRONMENT:")
    env = renderer._create_secure_environment()
    path = env.get('PATH', '')
    print(f"   PATH (first 300 chars): {path[:300]}...")
    print(f"   Contains venv bin: {venv_bin_path in path if venv_bin_path else False}")
    
    # Test Manim availability
    print(f"\n4. MANIM AVAILABILITY:")
    is_available = renderer.is_manim_available()
    print(f"   Manim available: {is_available}")
    print(f"   Cache status: {renderer._manim_available}")
    
    if not is_available:
        print(f"   ✗ Manim not available - will use mock renderer")
        return False
    else:
        print(f"   ✓ Manim available - can render actual videos")
    
    # Test a simple render using the renderer directly
    print(f"\n5. TEST RENDER:")
    try:
        # Test direct rendering with simple parameters
        result = await renderer.render_scene(
            scene_module="app.scenes.math.simple_animation",
            scene_class="SimpleCircleAnimation",
            parameters={"radius": 1.0, "color": "#FF0000"},
            preview=True
        )
        
        print(f"   ✓ Render successful: {result.get('status', 'unknown')}")
        print(f"   Video path: {result.get('video_path', 'N/A')}")
        print(f"   Cache key: {result.get('cache_key', 'N/A')}")
        
        if result.get('status') == 'mock':
            print(f"   ⚠ Used mock renderer - Manim issue detected")
            print(f"   Message: {result.get('message', 'N/A')}")
            return False
        else:
            return True
            
    except Exception as e:
        print(f"   ✗ Render failed: {e}")
        return False

if __name__ == "__main__":
    # Set the virtual environment for this test
    venv_path = "/Users/mdshahabulalam/myprojects/mpc engine/backend/venv"
    os.environ['VIRTUAL_ENV'] = venv_path
    
    # Add venv to Python path
    venv_site_packages = f"{venv_path}/lib/python3.13/site-packages"
    if venv_site_packages not in sys.path:
        sys.path.insert(0, venv_site_packages)
    
    success = asyncio.run(test_manim_wrapper())
    
    print(f"\n" + "=" * 60)
    if success:
        print("RESULT: ✓ Manim wrapper is working correctly")
    else:
        print("RESULT: ✗ Manim wrapper has issues")
        print("\nThis explains why the frontend shows demo mode.")
    
    sys.exit(0 if success else 1)