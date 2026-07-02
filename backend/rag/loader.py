"""
Knowledge-base document loader.

Reads every .md and .txt file from the knowledge_base/ directory
at the repository root and returns a list of document dicts.
"""
from pathlib import Path
from typing import List, Dict

# knowledge_base/ is three levels up from backend/rag/loader.py
KNOWLEDGE_BASE_DIR = Path(__file__).resolve().parent.parent.parent / "knowledge_base"


def load_documents() -> List[Dict[str, str]]:
    """
    Load all .md and .txt documents from the knowledge base.

    Returns:
        List of dicts: {content, filename, source}
    """
    if not KNOWLEDGE_BASE_DIR.exists():
        raise FileNotFoundError(
            f"Knowledge base directory not found: {KNOWLEDGE_BASE_DIR}"
        )

    docs: List[Dict[str, str]] = []
    patterns = ["*.md", "*.txt"]
    for pattern in patterns:
        for path in sorted(KNOWLEDGE_BASE_DIR.glob(pattern)):
            text = path.read_text(encoding="utf-8").strip()
            if text:
                docs.append({
                    "content": text,
                    "filename": path.name,
                    "source": path.stem,   # e.g. "FAQ", "RefundPolicy"
                })

    return docs
