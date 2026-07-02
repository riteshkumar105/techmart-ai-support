"""
Auth routes — POST /api/register and POST /api/login.

Returns a JWT access token valid for 30 days.
"""
import os
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from jose import jwt
from sqlalchemy.orm import Session

from database.db import get_db
from database import crud
from models.schemas import UserRegister, UserLogin, Token

router = APIRouter(tags=["auth"])

SECRET_KEY = os.environ.get("SESSION_SECRET")
if not SECRET_KEY:
    raise RuntimeError("SESSION_SECRET environment variable is required but not set.")
ALGORITHM = "HS256"
TOKEN_EXPIRE_DAYS = 30


def _make_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "email": email,
        "exp": datetime.utcnow() + timedelta(days=TOKEN_EXPIRE_DAYS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(payload: UserRegister, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, payload.email):
        raise HTTPException(status_code=400, detail="Email already registered.")
    user = crud.create_user(db, payload.email, payload.password, payload.full_name)
    token = _make_token(user.id, user.email)
    return Token(access_token=token, user_id=user.id, email=user.email, full_name=user.full_name)


@router.post("/login", response_model=Token)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, payload.email)
    if not user or not crud.verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    token = _make_token(user.id, user.email)
    return Token(access_token=token, user_id=user.id, email=user.email, full_name=user.full_name)
