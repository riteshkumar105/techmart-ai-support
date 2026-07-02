"""
Billing Agent — resolves payment, invoice, subscription, and refund queries.

System prompt: llm/prompts.py → BILLING_AGENT_PROMPT
Tune that prompt to change BillingBot's behaviour without touching this file.
"""
from typing import List, Dict
from llm.client import chat_completion
from llm.prompts import BILLING_AGENT_PROMPT


def handle(query: str, context_chunks: List[Dict], conversation_history: List[Dict]) -> str:
    """
    Generate a billing support response.

    Args:
        query: Customer's message.
        context_chunks: Retrieved knowledge-base passages.
        conversation_history: Recent {role, content} pairs for context.

    Returns:
        Agent reply as a plain string.
    """
    messages = [
        {"role": "system", "content": BILLING_AGENT_PROMPT},
        {"role": "system", "content": _context_block(context_chunks)},
        *conversation_history[-6:],
        {"role": "user", "content": query},
    ]
    return chat_completion(messages, temperature=0.5)


def _context_block(chunks: List[Dict]) -> str:
    if not chunks:
        return "No specific knowledge-base context retrieved for this query."
    parts = [f"[Source: {c['source']}]\n{c['content']}" for c in chunks]
    return "Relevant knowledge-base context:\n\n" + "\n\n".join(parts)
