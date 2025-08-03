from fastapi import FastAPI, Response, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import os
from pathlib import Path

from app.core.config import settings
from app.api.endpoints import animations, scenes, render, system, auth
from app.core.database import engine, Base

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Add rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware - must be added before mounting static files
# Use secure CORS configuration from settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,  # No wildcard, specific origins only
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Specific methods only
    allow_headers=["Content-Type", "Authorization", "Accept", "Origin", "X-Requested-With"],
    expose_headers=["Content-Type", "Authorization"],
)

# Mount static files
os.makedirs(settings.VIDEO_STORAGE_PATH, exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["authentication"])
app.include_router(animations.router, prefix=f"{settings.API_V1_STR}/animations", tags=["animations"])
app.include_router(scenes.router, prefix=f"{settings.API_V1_STR}/scenes", tags=["scenes"])
app.include_router(render.router, prefix=f"{settings.API_V1_STR}/render", tags=["render"])
app.include_router(system.router, prefix=f"{settings.API_V1_STR}/system", tags=["system"])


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
    """Serve video files with secure headers"""
    video_path = Path(settings.VIDEO_STORAGE_PATH) / filename
    if not video_path.exists() or not video_path.suffix == '.mp4':
        return Response(status_code=404)
    
    # Security: Only serve files from the video storage path
    try:
        video_path = video_path.resolve()
        storage_path = Path(settings.VIDEO_STORAGE_PATH).resolve()
        video_path.relative_to(storage_path)  # This will raise ValueError if outside
    except ValueError:
        return Response(status_code=403)  # Forbidden - path traversal attempt
    
    return FileResponse(
        video_path,
        media_type="video/mp4",
        headers={
            "Cache-Control": "public, max-age=3600",
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY"
        }
    )