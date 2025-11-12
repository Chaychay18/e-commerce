from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/profile")
def get_user_profile(current_user: User = Depends(get_current_user)):
    """Get current user profile"""
    return current_user