"""
Intent Detection Agent.

Makes a zero-temperature LLM call to classify the customer query
into one or more support categories. Returns a validated list of
intent strings so the router knows which agents to invoke.
"""
from __future__ import annotations
import json
import re
from typing import List

from llm.client import chat_completion
from llm.prompts import INTENT_DETECTION_PROMPT

VALID_INTENTS = {"billing", "technical", "product", "complaint", "faq", "general"}


def detect_intents(query: str) -> List[str]:
    """
    Classify the query into one or more intents.

    Args:
        query: Raw customer message.

    Returns:
        List of lower-case intent strings, e.g. ["billing", "complaint"].
    """
    messages = [
        {"role": "system", "content": INTENT_DETECTION_PROMPT},
        {"role": "user", "content": query},
    ]
    response = chat_completion(messages, temperature=0.0)
    return _parse(response)


def _parse(raw: str) -> List[str]:
    """Extract and validate the JSON intent list from the LLM response."""
    # Direct parse
    try:
        data = json.loads(raw.strip())
        intents = data.get("intents", ["general"])
    except json.JSONDecodeError:
        # Fall back: find the first JSON object in the response text
        m = re.search(r"\{.*?\}", raw, re.DOTALL)
        if m:
            try:
                intents = json.loads(m.group()).get("intents", ["general"])
            except json.JSONDecodeError:
                intents = ["general"]
        else:
            intents = ["general"]

    validated = [i.lower() for i in intents if i.lower() in VALID_INTENTS]
    return validated or ["general"]
