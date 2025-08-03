#!/usr/bin/env python3
"""
Simple demo of the MPC Engine API structure
Run with: python3 demo.py
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import uvicorn

app = FastAPI(title="MPC Engine Demo")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock data
SCENES = [
    {
        "id": "sine_wave",
        "name": "Sine Wave Animation",
        "subject": "math",
        "description": "Animated sine wave with adjustable parameters",
        "parameters": [
            {"name": "amplitude", "type": "float", "default": 1, "min": 0.1, "max": 3},
            {"name": "frequency", "type": "float", "default": 1, "min": 0.1, "max": 5}
        ]
    },
    {
        "id": "projectile_motion",
        "name": "Projectile Motion",
        "subject": "physics",
        "description": "Visualize projectile motion",
        "parameters": [
            {"name": "velocity", "type": "float", "default": 10, "min": 1, "max": 30},
            {"name": "angle", "type": "float", "default": 45, "min": 0, "max": 90}
        ]
    }
]

@app.get("/")
def root():
    return {"message": "MPC Engine Demo API", "status": "running"}

@app.get("/api/v1/scenes")
def list_scenes(subject: str = None):
    if subject:
        return [s for s in SCENES if s["subject"] == subject]
    return SCENES

@app.get("/api/v1/scenes/{scene_id}")
def get_scene(scene_id: str):
    for scene in SCENES:
        if scene["id"] == scene_id:
            return scene
    return {"error": "Scene not found"}

@app.post("/api/v1/animations")
def create_animation(scene_id: str, parameters: Dict[str, Any]):
    return {
        "id": "demo-animation-001",
        "status": "completed",
        "message": "This is a demo - animations require Manim to be installed",
        "video_url": None
    }

if __name__ == "__main__":
    print("🚀 Starting MPC Engine Demo API...")
    print("📌 API will be available at: http://localhost:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)