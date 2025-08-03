from fastapi import APIRouter, HTTPException
from typing import Optional
from pydantic import BaseModel

from app.core.manim_wrapper import renderer

router = APIRouter()


class RenderRequest(BaseModel):
    scene_module: str
    scene_class: str
    parameters: dict
    quality: Optional[str] = None
    preview: bool = False


class RenderResponse(BaseModel):
    status: str
    video_path: Optional[str] = None
    cache_key: Optional[str] = None
    url: Optional[str] = None
    error: Optional[str] = None


@router.post("/direct", response_model=RenderResponse)
async def render_direct(request: RenderRequest):
    """
    Directly render a scene without queuing
    Useful for development and testing
    """
    try:
        result = renderer.render_scene(
            scene_module=request.scene_module,
            scene_class=request.scene_class,
            parameters=request.parameters,
            quality=request.quality,
            preview=request.preview
        )
        
        return RenderResponse(**result)
    
    except Exception as e:
        return RenderResponse(
            status="error",
            error=str(e)
        )