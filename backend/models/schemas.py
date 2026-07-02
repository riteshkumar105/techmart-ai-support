"""
Pydantic schemas — request bodies and response shapes used by the API routes.
"""
from __future__ import annotations
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr


# ── Auth ──────────────────────────────────────────────────────────────────────

class UserRegister(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    email: str
    full_name: Optional[str] = None


# ── Chat ──────────────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    message: str


class ContextChunk(BaseModel):
    source: str
    similarity: float


class ChatResponse(BaseModel):
    response: str
    intents: List[str]
    agents_used: List[str]
    context_chunks: List[ContextChunk]


# ── History ───────────────────────────────────────────────────────────────────

class MessageOut(BaseModel):
    id: int
    role: str
    content: str
    agents_used: Optional[str] = None
    intents: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}
