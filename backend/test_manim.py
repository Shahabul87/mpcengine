#!/usr/bin/env python3
"""Direct test of Manim installation and PATH issues"""

import os
import sys
import subprocess
import logging
from pathlib import Path

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_manim_installation():
    """Test Manim installation comprehensively"""
    
    print("=" * 60)
    print("MANIM INSTALLATION DIAGNOSTIC")
    print("=" * 60)
    
    # 1. Test Python environment
    print(f"\n1. PYTHON ENVIRONMENT:")
    print(f"   Python executable: {sys.executable}")
    print(f"   Python version: {sys.version}")
    print(f"   Virtual env: {os.environ.get('VIRTUAL_ENV', 'Not detected')}")
    print(f"   Conda prefix: {os.environ.get('CONDA_PREFIX', 'Not detected')}")
    
    # 2. Test Manim module import
    print(f"\n2. MANIM MODULE:")
    try:
        import manim
        print(f"   ✓ Manim imported successfully")
        print(f"   ✓ Version: {manim.__version__}")
        print(f"   ✓ Location: {manim.__file__}")
    except ImportError as e:
        print(f"   ✗ Failed to import manim: {e}")
        return False
    
    # 3. Test PATH and manim command
    print(f"\n3. PATH AND COMMAND:")
    current_path = os.environ.get('PATH', '')
    print(f"   Current PATH (first 200 chars): {current_path[:200]}...")
    
    # Test which manim
    try:
        result = subprocess.run(['which', 'manim'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"   ✓ Manim command found at: {result.stdout.strip()}")
        else:
            print(f"   ✗ Manim command not found in PATH")
    except Exception as e:
        print(f"   ✗ Error checking manim command: {e}")
    
    # 4. Test manim --version
    print(f"\n4. MANIM COMMAND TEST:")
    try:
        result = subprocess.run(['manim', '--version'], capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"   ✓ Manim command works: {result.stdout.strip()}")
        else:
            print(f"   ✗ Manim command failed: {result.stderr.strip()}")
    except FileNotFoundError:
        print(f"   ✗ Manim command not found")
    except subprocess.TimeoutExpired:
        print(f"   ✗ Manim command timed out")
    except Exception as e:
        print(f"   ✗ Error running manim command: {e}")
    
    # 5. Test with modified PATH (simulating venv detection)
    print(f"\n5. VIRTUAL ENVIRONMENT PATH TEST:")
    
    # Try to detect venv bin path
    venv_path = os.environ.get('VIRTUAL_ENV')
    if venv_path:
        venv_bin = os.path.join(venv_path, 'bin')
        print(f"   Detected venv bin path: {venv_bin}")
        
        # Test if manim exists in venv bin
        manim_path = os.path.join(venv_bin, 'manim')
        if os.path.exists(manim_path):
            print(f"   ✓ Manim executable found in venv: {manim_path}")
            
            # Test with explicit path
            env = os.environ.copy()
            env['PATH'] = f"{venv_bin}:{env.get('PATH', '')}"
            
            try:
                result = subprocess.run(['manim', '--version'], capture_output=True, text=True, timeout=10, env=env)
                if result.returncode == 0:
                    print(f"   ✓ Manim works with venv PATH: {result.stdout.strip()}")
                else:
                    print(f"   ✗ Manim failed with venv PATH: {result.stderr.strip()}")
            except Exception as e:
                print(f"   ✗ Error with venv PATH: {e}")
        else:
            print(f"   ✗ Manim executable not found in venv bin")
    else:
        print(f"   ✗ Virtual environment not detected")
    
    # 6. Test project-relative venv detection
    print(f"\n6. PROJECT VENV DETECTION:")
    script_dir = Path(__file__).parent
    project_venv = script_dir / 'venv' / 'bin'
    
    if project_venv.exists():
        print(f"   ✓ Project venv bin found: {project_venv}")
        manim_in_project = project_venv / 'manim'
        if manim_in_project.exists():
            print(f"   ✓ Manim found in project venv: {manim_in_project}")
            
            # Test with project venv PATH
            env = os.environ.copy()
            env['PATH'] = f"{project_venv}:{env.get('PATH', '')}"
            
            try:
                result = subprocess.run(['manim', '--version'], capture_output=True, text=True, timeout=10, env=env)
                if result.returncode == 0:
                    print(f"   ✓ Manim works with project venv PATH: {result.stdout.strip()}")
                    return True
                else:
                    print(f"   ✗ Manim failed with project venv PATH: {result.stderr.strip()}")
            except Exception as e:
                print(f"   ✗ Error with project venv PATH: {e}")
        else:
            print(f"   ✗ Manim not found in project venv")
    else:
        print(f"   ✗ Project venv bin not found: {project_venv}")
    
    print(f"\n" + "=" * 60)
    return False

if __name__ == "__main__":
    success = test_manim_installation()
    if success:
        print("RESULT: ✓ Manim installation appears to be working")
    else:
        print("RESULT: ✗ Manim installation has issues")
        print("\nRECOMMENDATIONS:")
        print("1. Ensure you're in the correct virtual environment")
        print("2. Install manim: pip install manim")
        print("3. Check that the virtual environment is activated")
        print("4. Verify PATH includes the virtual environment bin directory")
    
    sys.exit(0 if success else 1)