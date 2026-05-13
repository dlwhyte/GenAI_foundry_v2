"""
Demo Mode — guaranteed-to-work cached responses for classroom use.

Lecture Wi-Fi fails. APIs have outages. Demo Mode is the safety net:
- Loads a pre-recorded response from data/demo_responses/
- Simulates token-by-token streaming for visual continuity with live calls
- Returns the same CompletedResponse shape as the live client
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Generator

from .openai_client import StreamChunk, CompletedResponse


DEMO_RESPONSES_DIR = Path(__file__).parent.parent / "data" / "demo_responses"


def available_demos() -> list[str]:
    """List all cached demo response keys (filename stems)."""
    if not DEMO_RESPONSES_DIR.exists():
        return []
    return sorted(p.stem for p in DEMO_RESPONSES_DIR.glob("*.json"))


def load_demo(key: str) -> dict:
    """Load a cached demo response. Raises FileNotFoundError if missing."""
    path = DEMO_RESPONSES_DIR / f"{key}.json"
    if not path.exists():
        raise FileNotFoundError(
            f"No cached demo response at {path}. "
            f"Available: {available_demos()}"
        )
    with path.open() as f:
        return json.load(f)


def stream_cached(
    key: str,
    chars_per_chunk: int = 4,
    delay_seconds: float = 0.015,
) -> Generator[StreamChunk | CompletedResponse, None, None]:
    """
    Yield a cached response as if it were streaming live.

    chars_per_chunk and delay_seconds control how fast the text appears.
    Defaults give a feel similar to a real gpt-4o stream.
    """
    cached = load_demo(key)
    text = cached["response_text"]

    start = time.time()
    for i in range(0, len(text), chars_per_chunk):
        chunk = text[i : i + chars_per_chunk]
        yield StreamChunk(text=chunk)
        time.sleep(delay_seconds)

    yield CompletedResponse(
        text=text,
        input_tokens=cached["input_tokens"],
        output_tokens=cached["output_tokens"],
        latency_seconds=cached.get("latency_seconds", time.time() - start),
        model_id=cached["model"],
        cost={
            "input_cost_usd": cached["input_cost_usd"],
            "output_cost_usd": cached["output_cost_usd"],
            "total_cost_usd": cached["total_cost_usd"],
        },
    )
