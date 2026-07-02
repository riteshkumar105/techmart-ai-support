"""
TechMart AI Customer Support — FastAPI Application Entry Point

Initialises the app, configures CORS, registers API routers,
and triggers database table creation on startup.
"""
import os
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.auth_routes import router as auth_router
from api.chat_routes import router as chat_router
from api.history_routes import router as history_router
from database.db import create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create DB tables then run the app."""
    create_tables()
    yield


app = FastAPI(
    title="TechMart AI Customer Support",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS: wildcard origin for dev; credentials are passed via Authorization header
# (not cookies) so allow_credentials can stay False with wildcard origins.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(chat_router, prefix="/api")
app.include_router(history_router, prefix="/api")


@app.get("/api/healthz")
async def health():
    """Health check used by the reverse proxy."""
    return {"status": "ok", "service": "TechMart AI Support"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
