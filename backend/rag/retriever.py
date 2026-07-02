"""
RAG retriever backed by ChromaDB.

Embeds a user query, queries the persistent ChromaDB collection,
and returns the top-k most relevant knowledge-base chunks ranked
by cosine similarity.
"""
from __future__ import annotations
from pathlib import Path
from typing import List, Dict, Optional

import chromadb

from embeddings.embedder import embed_text

# Store ChromaDB data inside backend/vectorstore/chroma_db/
CHROMA_DIR = str(Path(__file__).resolve().parent.parent / "vectorstore" / "chroma_db")
COLLECTION_NAME = "techmart_knowledge"
DEFAULT_TOP_K = 5


def _client() -> chromadb.PersistentClient:
    return chromadb.PersistentClient(path=CHROMA_DIR)


def get_collection(client: chromadb.PersistentClient | None = None) -> chromadb.Collection:
    """Get or create the knowledge-base ChromaDB collection."""
    if client is None:
        client = _client()
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def retrieve(
    query: str,
    top_k: int = DEFAULT_TOP_K,
    source_filter: Optional[str] = None,
) -> List[Dict]:
    """
    Return the top-k most relevant chunks for the given query.

    Args:
        query: The customer's message.
        top_k: Maximum number of chunks to return.
        source_filter: Optional document name to narrow the search.

    Returns:
        List of dicts: {content, source, filename, similarity}
    """
    coll = get_collection()
    count = coll.count()
    if count == 0:
        return []   # collection not yet ingested

    q_emb = embed_text(query)
    where = {"source": source_filter} if source_filter else None

    results = coll.query(
        query_embeddings=[q_emb],
        n_results=min(top_k, count),
        where=where,
        include=["documents", "metadatas", "distances"],
    )

    chunks: List[Dict] = []
    if results["documents"] and results["documents"][0]:
        for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            chunks.append({
                "content": doc,
                "source": meta.get("source", "unknown"),
                "filename": meta.get("filename", ""),
                "similarity": round(1.0 - float(dist), 4),  # cosine dist → similarity
            })

    return chunks
