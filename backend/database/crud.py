"""
CRUD helpers — thin wrappers around SQLAlchemy queries.

All password hashing lives here (via bcrypt directly) so the
routes stay thin and never touch raw passwords.

Note: we use the `bcrypt` package directly instead of passlib because
passlib 1.7.4 is incompatible with bcrypt >= 4.0 (removed __about__).
"""
from typing import List, Optional
from sqlalchemy.orm import Session
import bcrypt as _bcrypt

from models.user import User
from models.conversation import Conversation


# ── Users ─────────────────────────────────────────────────────────────────────

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, email: str, password: str, full_name: str | None = None) -> User:
    hashed = _bcrypt.hashpw(password.encode(), _bcrypt.gensalt()).decode()
    user = User(email=email, hashed_password=hashed, full_name=full_name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def verify_password(plain: str, hashed: str) -> bool:
    return _bcrypt.checkpw(plain.encode(), hashed.encode())


# ── Conversations ──────────────────────────────────────────────────────────────

def save_message(
    db: Session,
    user_id: int,
    role: str,
    content: str,
    agents_used: str | None = None,
    intents: str | None = None,
) -> Conversation:
    msg = Conversation(
        user_id=user_id,
        role=role,
        content=content,
        agents_used=agents_used,
        intents=intents,
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_user_conversations(db: Session, user_id: int, limit: int = 100) -> List[Conversation]:
    """Return up to `limit` messages, oldest-first (for full history display)."""
    return (
        db.query(Conversation)
        .filter(Conversation.user_id == user_id)
        .order_by(Conversation.created_at.asc())
        .limit(limit)
        .all()
    )


def get_recent_conversations(db: Session, user_id: int, limit: int = 20) -> List[Conversation]:
    """Return the most recent `limit` messages in chronological order (for LLM context)."""
    rows = (
        db.query(Conversation)
        .filter(Conversation.user_id == user_id)
        .order_by(Conversation.created_at.desc())
        .limit(limit)
        .all()
    )
    return list(reversed(rows))  # restore chronological order for the LLM
