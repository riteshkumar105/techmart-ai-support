"""
Embedder using ChromaDB's built-in DefaultEmbeddingFunction.

Uses all-MiniLM-L6-v2 via onnxruntime — no torch or
sentence-transformers dependency needed. The model is downloaded
on first use (~90 MB) and cached in .chromadb/.

We expose embed_text() and embed_batch() for compatibility with
the rest of the codebase, backed by chromadb's function.
"""
from __future__ import annotations
from typing import List

import chromadb.utils.embedding_functions as ef

_ef: ef.DefaultEmbeddingFunction | None = None


def _get_ef() -> ef.DefaultEmbeddingFunction:
    global _ef
    if _ef is None:
        print("[embedder] Loading DefaultEmbeddingFunction (all-MiniLM-L6-v2 via onnxruntime)…")
        _ef = ef.DefaultEmbeddingFunction()
        print("[embedder] Embedding function ready.")
    return _ef


def embed_text(text: str) -> List[float]:
    """Embed a single string and return a float list."""
    return _get_ef()([text])[0]


def embed_batch(texts: List[str]) -> List[List[float]]:
    """Embed a list of strings in one batch."""
    return list(_get_ef()(texts))
