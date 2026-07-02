"""
Conversation SQLAlchemy model.

Each row represents one message (user or assistant).
agents_used and intents are stored as comma-separated strings so we
keep the schema simple (SQLite, no JSON columns needed).
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text
from database.db import Base


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    role = Column(String, nullable=False)          # "user" | "assistant"
    content = Column(Text, nullable=False)
    agents_used = Column(String, nullable=True)    # e.g. "billing,complaint"
    intents = Column(String, nullable=True)        # e.g. "billing,complaint"
    created_at = Column(DateTime, default=datetime.utcnow)
