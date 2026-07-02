"""
LLM client — supports Groq (free) or OpenAI.

Priority:
  1. GROQ_API_KEY  → uses Groq's OpenAI-compatible endpoint (free tier)
  2. OPENAI_API_KEY → uses OpenAI directly (paid)

Groq free tier: https://console.groq.com — no credit card required.
"""
import os
from openai import OpenAI

_client: OpenAI | None = None
_model: str = "llama-3.3-70b-versatile"


def get_client() -> OpenAI:
    """Return (or create) the singleton LLM client."""
    global _client, _model
    if _client is None:
        groq_key = os.environ.get("GROQ_API_KEY")
        openai_key = os.environ.get("OPENAI_API_KEY")

        if groq_key:
            _client = OpenAI(
                api_key=groq_key,
                base_url="https://api.groq.com/openai/v1",
            )
            _model = "llama-3.3-70b-versatile"
            print("[llm] Using Groq (llama-3.3-70b-versatile) — free tier.")
        elif openai_key:
            _client = OpenAI(api_key=openai_key)
            _model = "gpt-4o-mini"
            print("[llm] Using OpenAI (gpt-4o-mini).")
        else:
            raise RuntimeError(
                "No LLM key found. Set GROQ_API_KEY (free) or OPENAI_API_KEY in Replit Secrets."
            )
    return _client


def chat_completion(
    messages: list[dict],
    model: str | None = None,
    temperature: float = 0.7,
) -> str:
    """
    Call the LLM and return the assistant's reply as a plain string.

    Args:
        messages:    List of {role, content} dicts.
        model:       Override the default model (optional).
        temperature: Sampling temperature (0 = deterministic).
    """
    client = get_client()
    resp = client.chat.completions.create(
        model=model or _model,
        messages=messages,
        temperature=temperature,
    )
    return resp.choices[0].message.content or ""
