from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/")
def get_user_orders(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get current user's orders"""
    # TODO: Implement orders functionality
    return {"message": "Orders endpoint - coming soon", "user_id": current_user.id}