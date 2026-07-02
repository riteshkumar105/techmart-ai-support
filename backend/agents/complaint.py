"""
Complaint Handling Agent — empathetic resolution for dissatisfied customers.

System prompt: llm/prompts.py → COMPLAINT_AGENT_PROMPT
"""
from typing import List, Dict
from llm.client import chat_completion
from llm.prompts import COMPLAINT_AGENT_PROMPT


def handle(query: str, context_chunks: List[Dict], conversation_history: List[Dict]) -> str:
    messages = [
        {"role": "system", "content": COMPLAINT_AGENT_PROMPT},
        {"role": "system", "content": _context_block(context_chunks)},
        *conversation_history[-6:],
        {"role": "user", "content": query},
    ]
    return chat_completion(messages, temperature=0.6)


def _context_block(chunks: List[Dict]) -> str:
    if not chunks:
        return "No specific knowledge-base context retrieved for this query."
    parts = [f"[Source: {c['source']}]\n{c['content']}" for c in chunks]
    return "Relevant knowledge-base context:\n\n" + "\n\n".join(parts)
