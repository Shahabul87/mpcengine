#!/usr/bin/env python3
import sys
sys.path.insert(0, '.')

from app.scenes.math.basic_functions import SineWaveAnimation, QuadraticFunction, DerivativeVisualization
import tempfile
import subprocess
import os

def test_scene(scene_class, scene_name, **params):
    print(f"\nTesting {scene_name}...")
    
    # Create temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        code = f"""
from app.scenes.math.basic_functions import {scene_class.__name__}

class TestScene({scene_class.__name__}):
    def __init__(self, **kwargs):
        super().__init__({', '.join([f'{k}={repr(v)}' for k, v in params.items()])}, **kwargs)
"""
        f.write(code)
        temp_file = f.name
    
    try:
        # Run manim
        cmd = [
            "manim", "render",
            "-o", f"test_{scene_name}",
            "-ql",  # Low quality for fast testing
            temp_file,
            "TestScene"
        ]
        
        print(f"Running: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        print(f"Return code: {result.returncode}")
        if result.stdout:
            print(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            print(f"STDERR:\n{result.stderr}")
            
    finally:
        # Clean up
        if os.path.exists(temp_file):
            os.unlink(temp_file)

# Test each scene
print("Testing problematic scenes...")

# Test SineWave
test_scene(SineWaveAnimation, "sine_wave", amplitude=2, frequency=1, phase=0)

# Test Quadratic
test_scene(QuadraticFunction, "quadratic", a=1, b=0, c=-4)

# Test Derivative
test_scene(DerivativeVisualization, "derivative", func_str="x**2")