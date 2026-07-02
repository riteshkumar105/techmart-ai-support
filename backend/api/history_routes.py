"""
History route — GET /api/history

Returns the authenticated user's full conversation history,
oldest message first, for rendering in the chat UI.
"""
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from database import crud
from models.schemas import MessageOut
from api.deps import get_current_user
from models.user import User

router = APIRouter(tags=["history"])


@router.get("/history", response_model=List[MessageOut])
def get_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return crud.get_user_conversations(db, current_user.id, limit=200)
