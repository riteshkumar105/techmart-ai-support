"""
OpenAI client wrapper.

Reads OPENAI_API_KEY from the environment — never hardcode API keys.
Returns a singleton OpenAI client so we avoid re-creating it per request.
"""
import os
from openai import OpenAI

_client: OpenAI | None = None


def get_client() -> OpenAI:
    """Return (or create) the singleton OpenAI client."""
    global _client
    if _client is None:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not set. Add it to Replit Secrets."
            )
        _client = OpenAI(api_key=api_key)
    return _client


def chat_completion(
    messages: list[dict],
    model: str = "gpt-4o-mini",
    temperature: float = 0.7,
) -> str:
    """
    Call OpenAI chat completions and return the assistant's reply.

    Args:
        messages: List of {role, content} dicts (system / user / assistant).
        model: OpenAI model identifier.
        temperature: Sampling temperature (0 = deterministic).

    Returns:
        Assistant reply as a plain string.
    """
    client = get_client()
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return resp.choices[0].message.content or ""
