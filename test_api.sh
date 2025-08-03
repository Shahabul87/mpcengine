#!/bin/bash

echo "🧪 Testing MPC Engine API"
echo "========================"

# List all scenes
echo -e "\n📋 Available Scenes:"
curl -s http://localhost:8000/api/v1/scenes | python3 -m json.tool

# Get physics scenes
echo -e "\n🔬 Physics Scenes:"
curl -s "http://localhost:8000/api/v1/scenes?subject=physics" | python3 -m json.tool

# Create a test animation
echo -e "\n🎬 Creating Test Animation:"
curl -X POST http://localhost:8000/api/v1/animations \
  -H "Content-Type: application/json" \
  -d '{
    "scene_id": "sine_wave",
    "parameters": {
      "amplitude": 2,
      "frequency": 3,
      "phase": 0
    },
    "quality": "medium_quality"
  }' | python3 -m json.tool