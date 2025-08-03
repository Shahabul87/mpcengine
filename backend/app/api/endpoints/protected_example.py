"""
Example of protected endpoints that require authentication.
This file demonstrates how to use authentication in your routes.
"""
from fastapi import APIRouter, Depends
from typing import List

from app.api import deps
from app.models.user import User
from app.schemas.auth import User as UserSchema

router = APIRouter()


@router.get("/animations", response_model=List[dict])
async def get_user_animations(
    current_user: User = Depends(deps.get_current_active_user)
):
    """
    Get all animations created by the current user.
    This endpoint requires authentication.
    """
    # In a real app, you would query animations by user_id
    return [
        {
            "id": "example-1",
            "user_id": current_user.id,
            "scene_id": "sine_wave",
            "created_at": "2024-01-31T10:00:00Z"
        }
    ]


@router.get("/admin/stats")
async def get_admin_stats(
    current_user: User = Depends(deps.get_current_superuser)
):
    """
    Get system statistics. Only accessible by superusers.
    """
    return {
        "total_users": 100,
        "total_animations": 1000,
        "active_renders": 5
    }