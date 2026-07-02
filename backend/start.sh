#!/usr/bin/env bash
# TechMart AI Support — Python backend startup script
# Packages are pre-installed by Replit's package manager.
# This script ingests the knowledge base (skipped if already done) then starts uvicorn.
set -e
cd "$(dirname "$0")"

echo "==> Ingesting knowledge base into ChromaDB (skipped if already done)..."
python -c "
import sys
sys.path.insert(0, '.')
try:
    from rag.ingest import ingest_knowledge_base
    ingest_knowledge_base(force=False)
except Exception as e:
    print(f'Warning: knowledge base ingestion skipped: {e}')
"

PORT="${PORT:-8000}"
echo "==> Starting FastAPI server on port $PORT..."
exec uvicorn main:app --host 0.0.0.0 --port "$PORT"
