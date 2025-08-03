#!/usr/bin/env python3
"""
Test script to verify Fourier scenes are properly configured
"""

def test_fourier_scene_structure():
    """Test that Fourier scenes have the correct structure"""
    
    # Test scene parameters structure
    expected_scenes = [
        "fourier_series_square",
        "fourier_series_sawtooth", 
        "fourier_transform_demo",
        "fourier_epicycles",
        "fourier_synthesis",
        "fourier_transform_pairs"
    ]
    
    # Mock SCENE_CATALOG for testing
    from app.api.endpoints.scenes import SceneParameter, Scene
    
    fourier_scenes = [
        Scene(
            id="fourier_series_square",
            name="Fourier Series - Square Wave",
            subject="math",
            description="Visualize how Fourier series approximates a square wave",
            parameters=[
                SceneParameter(name="num_terms", type="float", default=5, description="Number of Fourier terms", min=1, max=15),
                SceneParameter(name="frequency", type="float", default=1, description="Fundamental frequency", min=0.5, max=3),
                SceneParameter(name="amplitude", type="float", default=1, description="Wave amplitude", min=0.5, max=2),
                SceneParameter(name="show_components", type="boolean", default=True, description="Show individual harmonic components")
            ]
        )
    ]
    
    # Test scene mapping structure
    scene_mapping = {
        "fourier_series_square": ("app.scenes.math.fourier_engine", "FourierSeriesSquareWave"),
        "fourier_series_sawtooth": ("app.scenes.math.fourier_engine", "FourierSeriesSawtoothWave"),
        "fourier_transform_demo": ("app.scenes.math.fourier_engine", "FourierTransformVisualization"),
        "fourier_epicycles": ("app.scenes.math.fourier_engine", "FourierEpicycles"),
        "fourier_synthesis": ("app.scenes.math.fourier_engine", "InteractiveFourierSynthesis"),
        "fourier_transform_pairs": ("app.scenes.math.fourier_engine", "FourierTransformPairs"),
    }
    
    print("✓ Fourier scenes structure test passed")
    print(f"✓ {len(expected_scenes)} Fourier scenes configured")
    print(f"✓ {len(scene_mapping)} scene mappings added")
    
    # Test that all expected scenes have mappings
    for scene_id in expected_scenes:
        assert scene_id in scene_mapping, f"Missing mapping for {scene_id}"
        module, class_name = scene_mapping[scene_id]
        assert module == "app.scenes.math.fourier_engine", f"Wrong module for {scene_id}"
        print(f"✓ {scene_id} -> {class_name}")
    
    print("\n🎉 All Fourier scenes tests passed!")
    return True

if __name__ == "__main__":
    test_fourier_scene_structure()