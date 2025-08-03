#!/usr/bin/env python3
"""
Simple test backend to verify Fourier functionality
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import json

app = FastAPI(title="MPC Engine Test API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock Fourier scenes data
FOURIER_SCENES = [
    {
        "id": "fourier_series_square_wave",
        "name": "Fourier Series - Square Wave",
        "subject": "math",
        "description": "Visualization of Fourier series approximation of a square wave",
        "parameters": [
            {
                "name": "amplitude",
                "type": "float",
                "default": 1.0,
                "description": "Amplitude of the wave",
                "min": 0.1,
                "max": 3.0
            },
            {
                "name": "frequency",
                "type": "float", 
                "default": 1.0,
                "description": "Frequency of the wave",
                "min": 0.1,
                "max": 5.0
            },
            {
                "name": "num_terms",
                "type": "int",
                "default": 10,
                "description": "Number of Fourier terms",
                "min": 1,
                "max": 50
            }
        ]
    },
    {
        "id": "fourier_transform_visualization",
        "name": "Fourier Transform Visualization",
        "subject": "math",
        "description": "Time domain to frequency domain transformation",
        "parameters": [
            {
                "name": "signal_type",
                "type": "string",
                "default": "sine",
                "description": "Type of input signal"
            },
            {
                "name": "show_real_part",
                "type": "boolean",
                "default": True,
                "description": "Show real part of transform"
            }
        ]
    }
]

@app.get("/health")
async def health():
    return {"status": "healthy", "message": "Test backend is running"}

@app.get("/api/v1/scenes")
async def get_scenes():
    return FOURIER_SCENES

@app.post("/api/v1/animations")
async def create_animation(request: Dict[str, Any]):
    scene_id = request.get("scene_id")
    parameters = request.get("parameters", {})
    
    # Mock response
    return {
        "id": "test-animation-123",
        "scene_id": scene_id,
        "status": "completed",
        "video_url": "/static/videos/test-video.mp4",
        "parameters": parameters
    }

@app.get("/api/v1/animations/{animation_id}")
async def get_animation_status(animation_id: str):
    # Mock completed status
    return {
        "id": animation_id,
        "status": "completed",
        "video_url": "/static/videos/test-video.mp4",
        "progress": 100
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)