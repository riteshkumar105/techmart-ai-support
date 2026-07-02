"""
Text chunker for the RAG pipeline.

Splits documents into overlapping fixed-size character windows so
that retrieval can surface relevant passages within large documents.
"""
from typing import List, Dict

CHUNK_SIZE = 600      # characters per chunk
CHUNK_OVERLAP = 100   # overlap between consecutive chunks


def chunk_document(
    doc: Dict[str, str],
    chunk_size: int = CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP,
) -> List[Dict]:
    """
    Split one document into overlapping chunks.

    Returns:
        List of chunk dicts: {chunk_id, content, source, filename, chunk_index}
    """
    text = doc["content"]
    chunks: List[Dict] = []
    start = 0
    idx = 0

    while start < len(text):
        snippet = text[start : start + chunk_size].strip()
        if snippet:
            chunks.append({
                "chunk_id": f"{doc['source']}_chunk_{idx}",
                "content": snippet,
                "source": doc["source"],
                "filename": doc["filename"],
                "chunk_index": idx,
            })
        start += chunk_size - overlap
        idx += 1

    return chunks


def chunk_all_documents(documents: List[Dict[str, str]]) -> List[Dict]:
    """Chunk every document in the corpus and return a flat list."""
    result: List[Dict] = []
    for doc in documents:
        result.extend(chunk_document(doc))
    return result
