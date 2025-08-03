from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from pathlib import Path

from app.core.config import settings
from app.api.endpoints import animations, scenes, render

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS middleware - must be added before mounting static files
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "*"],  # Allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Mount static files
os.makedirs(settings.VIDEO_STORAGE_PATH, exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(animations.router, prefix=f"{settings.API_V1_STR}/animations", tags=["animations"])
app.include_router(scenes.router, prefix=f"{settings.API_V1_STR}/scenes", tags=["scenes"])
app.include_router(render.router, prefix=f"{settings.API_V1_STR}/render", tags=["render"])


@app.get("/")
async def root():
    return {"message": "Welcome to MPC Engine API", "version": settings.VERSION}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/test-video")
async def test_video():
    import os
    video_dir = "./static/videos"
    videos = []
    if os.path.exists(video_dir):
        for file in os.listdir(video_dir):
            if file.endswith('.mp4'):
                videos.append({
                    "filename": file,
                    "url": f"/static/videos/{file}",
                    "full_url": f"http://localhost:8000/static/videos/{file}"
                })
    return {"videos": videos, "count": len(videos)}


@app.get("/videos/{filename}")
async def serve_video(filename: str):
    """Serve video files with proper CORS headers"""
    video_path = Path(settings.VIDEO_STORAGE_PATH) / filename
    if not video_path.exists() or not video_path.suffix == '.mp4':
        return Response(status_code=404)
    
    return FileResponse(
        video_path,
        media_type="video/mp4",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "*",
            "Cache-Control": "public, max-age=3600"
        }
    )