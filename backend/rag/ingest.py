"""
RAG ingestion pipeline.

Loads knowledge-base documents, chunks them, embeds with
sentence-transformers, and stores in ChromaDB.

Run once (or after updating knowledge_base/) to populate the vector store:
    cd backend
    python -m rag.ingest [--force]
"""
from __future__ import annotations
import sys
from pathlib import Path

# Allow running as a script from the backend/ directory
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rag.loader import load_documents
from rag.chunker import chunk_all_documents
from rag.retriever import _client, get_collection, COLLECTION_NAME
from embeddings.embedder import embed_batch


def ingest_knowledge_base(force: bool = False) -> int:
    """
    Ingest all knowledge-base documents into ChromaDB.

    Args:
        force: Delete the existing collection before ingesting.

    Returns:
        Total number of chunks stored.
    """
    client = _client()

    if force:
        try:
            client.delete_collection(COLLECTION_NAME)
            print(f"[ingest] Deleted existing collection '{COLLECTION_NAME}'.")
        except Exception:
            pass

    coll = get_collection(client)

    if coll.count() > 0 and not force:
        print(f"[ingest] Collection already has {coll.count()} chunks — skipping.")
        return coll.count()

    # Load & chunk
    print("[ingest] Loading documents from knowledge_base/…")
    docs = load_documents()
    print(f"[ingest] {len(docs)} documents: {[d['filename'] for d in docs]}")

    chunks = chunk_all_documents(docs)
    print(f"[ingest] {len(chunks)} chunks created.")

    # Embed
    print("[ingest] Embedding (first run downloads ~90 MB model)…")
    texts = [c["content"] for c in chunks]
    embeddings = embed_batch(texts)

    # Store
    coll.upsert(
        ids=[c["chunk_id"] for c in chunks],
        embeddings=embeddings,
        documents=texts,
        metadatas=[
            {
                "source": c["source"],
                "filename": c["filename"],
                "chunk_index": c["chunk_index"],
            }
            for c in chunks
        ],
    )

    total = coll.count()
    print(f"[ingest] Done. {total} chunks stored in ChromaDB.")
    return total


def _smoke_test() -> None:
    """Quick retrieval test — print top-3 chunks for a sample query."""
    from rag.retriever import retrieve
    query = "What is TechMart's refund policy?"
    results = retrieve(query, top_k=3)
    print(f"\n[test] Query: '{query}'")
    for i, r in enumerate(results, 1):
        print(f"  [{i}] source={r['source']}  sim={r['similarity']}")
        print(f"       {r['content'][:120]}…")


if __name__ == "__main__":
    ingest_knowledge_base(force="--force" in sys.argv)
    _smoke_test()
