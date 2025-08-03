#!/usr/bin/env python3
import requests
import time
import json

base_url = "http://localhost:8000"

# Test scenes
test_scenes = [
    {
        "id": "sine_wave",
        "name": "Sine Wave",
        "params": {"amplitude": 2, "frequency": 1, "phase": 0}
    },
    {
        "id": "quadratic",  
        "name": "Quadratic Function",
        "params": {"a": 1, "b": 0, "c": -4, "show_vertex": True}
    },
    {
        "id": "derivative",
        "name": "Derivative Visualization", 
        "params": {"func_str": "x**2", "x_range": [-3, 3]}
    }
]

print("Testing all problematic scenes via API...")

for scene in test_scenes:
    print(f"\n{'='*50}")
    print(f"Testing: {scene['name']}")
    print(f"Scene ID: {scene['id']}")
    print(f"Parameters: {scene['params']}")
    
    # Create animation
    response = requests.post(
        f"{base_url}/api/v1/animations/",
        json={
            "scene_id": scene['id'],
            "parameters": scene['params'],
            "quality": "low_quality"
        }
    )
    
    if response.status_code != 200:
        print(f"ERROR: Failed to create animation: {response.text}")
        continue
        
    data = response.json()
    animation_id = data['id']
    print(f"Animation ID: {animation_id}")
    
    # Poll for completion
    max_attempts = 30
    for i in range(max_attempts):
        time.sleep(1)
        status_response = requests.get(f"{base_url}/api/v1/animations/{animation_id}")
        
        if status_response.status_code != 200:
            print(f"ERROR: Failed to get status: {status_response.text}")
            break
            
        status_data = status_response.json()
        status = status_data['status']
        
        print(f"Attempt {i+1}: Status = {status}")
        
        if status == 'completed':
            print(f"✅ SUCCESS: Video URL = {status_data['video_url']}")
            
            # Check if video file exists and is valid
            video_path = f"static{status_data['video_url']}"
            import os
            if os.path.exists(video_path):
                size = os.path.getsize(video_path)
                print(f"   File size: {size} bytes")
                if size < 5000:
                    print(f"   ⚠️  WARNING: File might be corrupted (too small)")
            break
            
        elif status == 'failed':
            print(f"❌ FAILED: Error = {status_data.get('error', 'Unknown error')}")
            break

print("\n" + "="*50)
print("Test complete!")