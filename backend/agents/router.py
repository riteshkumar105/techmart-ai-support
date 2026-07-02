"""
Agent Router.

Detects intents, runs every matched agent with its RAG context,
and combines the responses into a single reply.

Each agent gets the same pool of retrieved chunks; the agents
themselves decide which parts of the context are relevant.
"""
from __future__ import annotations
from typing import List, Dict, Any

from agents.intent_detector import detect_intents
from agents import billing, technical, product, complaint, faq
from rag.retriever import retrieve

# Map intent → handler function
_HANDLERS = {
    "billing": billing.handle,
    "technical": technical.handle,
    "product": product.handle,
    "complaint": complaint.handle,
    "faq": faq.handle,
    "general": faq.handle,   # fallback: FAQ agent handles general queries
}


def route_and_respond(
    query: str,
    conversation_history: List[Dict] | None = None,
) -> Dict[str, Any]:
    """
    Full pipeline: detect → retrieve → route → aggregate.

    Args:
        query: Customer's raw message.
        conversation_history: Optional list of {role, content} dicts.

    Returns:
        Dict with keys: response, intents, agents_used, context_chunks
    """
    if conversation_history is None:
        conversation_history = []

    # Step 1 — Detect intent(s)
    intents = detect_intents(query)

    # Step 2 — Retrieve RAG context (shared across all agents for this query)
    context_chunks = retrieve(query, top_k=5 + len(intents))

    # Step 3 — Invoke each matched agent (deduplicated)
    agents_used: List[str] = []
    responses: List[str] = []
    seen: set[str] = set()

    for intent in intents:
        handler = _HANDLERS.get(intent)
        if handler and intent not in seen:
            seen.add(intent)
            resp = handler(
                query=query,
                context_chunks=context_chunks,
                conversation_history=conversation_history,
            )
            responses.append(resp)
            agents_used.append(intent)

    # Step 4 — Merge responses
    if len(responses) == 1:
        final = responses[0]
    elif len(responses) > 1:
        # For multi-intent queries, label each section clearly
        parts = [
            f"**[{ag.capitalize()} Support]**\n{resp}"
            for ag, resp in zip(agents_used, responses)
        ]
        final = "\n\n---\n\n".join(parts)
    else:
        final = (
            "Thanks for reaching out to TechMart Support. "
            "Could you provide more details about your question so I can help?"
        )

    return {
        "response": final,
        "intents": intents,
        "agents_used": agents_used,
        "context_chunks": [
            {"source": c["source"], "similarity": c["similarity"]}
            for c in context_chunks[:4]
        ],
    }
