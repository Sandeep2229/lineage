"""Small helpers for extracting a JSON object from an LLM response."""
import json


def parse_json(text: str):
    """Return the first valid JSON object embedded in text, or None."""
    decoder = json.JSONDecoder()
    for index, character in enumerate(text):
        if character != "{":
            continue
        try:
            value, _ = decoder.raw_decode(text[index:])
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    return None
