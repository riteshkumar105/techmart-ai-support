"""
Chat route — POST /api/chat

Runs the multi-agent RAG pipeline and persists both the user
message and the assistant response to the conversation history.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from database.crud import save_message, get_recent_conversations, get_user_conversations
from models.schemas import ChatRequest, ChatResponse
from agents.router import route_and_respond
from api.deps import get_current_user
from models.user import User

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(
    payload: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Build recent conversation history for LLM context — use most recent 20 rows
    history_rows = get_recent_conversations(db, current_user.id, limit=20)
    conversation_history = [{"role": r.role, "content": r.content} for r in history_rows]

    # Run the multi-agent pipeline
    result = route_and_respond(payload.message, conversation_history)

    # Persist both sides
    save_message(db, current_user.id, "user", payload.message)
    save_message(
        db,
        current_user.id,
        "assistant",
        result["response"],
        agents_used=",".join(result["agents_used"]),
        intents=",".join(result["intents"]),
    )

    return ChatResponse(
        response=result["response"],
        intents=result["intents"],
        agents_used=result["agents_used"],
        context_chunks=result["context_chunks"],
    )
