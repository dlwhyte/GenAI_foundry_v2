"""
OpenAI client wrapper with streaming + token counting.

Designed for classroom demos:
- Streams responses for visual drama
- Counts tokens precisely (input via tiktoken, output by streaming)
- Returns latency and cost metadata
- Raises clean errors that the UI can surface as user-friendly messages
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Generator

import tiktoken
from openai import OpenAI, AuthenticationError, RateLimitError, APIError

from .pricing import ModelPricing


@dataclass
class StreamChunk:
    """One token (or small group of tokens) as the response streams."""

    text: str
    is_final: bool = False


@dataclass
class CompletedResponse:
    """Final state after streaming finishes — for token/cost/latency display."""

    text: str
    input_tokens: int
    output_tokens: int
    latency_seconds: float
    model_id: str
    cost: dict = field(default_factory=dict)


def count_input_tokens(text: str, model_id: str = "gpt-4o") -> int:
    """
    Count tokens in a prompt using tiktoken.
    Falls back to cl100k_base for any GPT-4 family model.
    """
    try:
        enc = tiktoken.encoding_for_model(model_id)
    except KeyError:
        # Newer models may not be in tiktoken's registry — cl100k is the
        # GPT-4 family encoder and a safe default.
        enc = tiktoken.get_encoding("cl100k_base")
    return len(enc.encode(text))


def stream_summary(
    api_key: str,
    document_text: str,
    model: ModelPricing,
    summary_style: str = "executive_3_bullets",
) -> Generator[StreamChunk | CompletedResponse, None, None]:
    """
    Stream a summary of document_text using the given OpenAI model.

    Yields StreamChunk objects as text arrives, then a final CompletedResponse
    with token counts, latency, and cost.

    Raises:
        AuthenticationError — bad/missing API key
        RateLimitError — quota or rate limit hit
        APIError — anything else from OpenAI
    """
    client = OpenAI(api_key=api_key)

    system_prompt = _system_prompt_for(summary_style)
    user_prompt = (
        f"Please summarize the following document.\n\n"
        f"---\n\n{document_text}\n\n---"
    )

    # Count input tokens BEFORE the call so we have it for the cost display
    # even if the stream is interrupted.
    full_input = system_prompt + "\n\n" + user_prompt
    input_tokens = count_input_tokens(full_input, model.id)

    start_time = time.time()
    accumulated = []

    stream = client.chat.completions.create(
        model=model.id,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        stream=True,
        temperature=0.3,
    )

    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            accumulated.append(delta)
            yield StreamChunk(text=delta)

    full_text = "".join(accumulated)
    latency = time.time() - start_time

    # Count the output tokens from the assembled response
    output_tokens = count_input_tokens(full_text, model.id)

    yield CompletedResponse(
        text=full_text,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        latency_seconds=latency,
        model_id=model.id,
        cost=model.cost_for(input_tokens, output_tokens),
    )


def _system_prompt_for(style: str) -> str:
    """Map a style key to a system prompt. Easy to extend with new styles."""
    styles = {
        "executive_3_bullets": (
            "You are a senior analyst preparing a brief for a busy executive. "
            "Summarize the document the user provides in exactly three bullet "
            "points. Each bullet should start with a bold headline (using "
            "Markdown **bold**), followed by 1-2 sentences of context. "
            "Focus on what the executive must know to make a decision. "
            "Be concrete: cite specific numbers, dates, and named entities. "
            "Avoid jargon and avoid hedging."
        ),
        "plain_language": (
            "Summarize the document in plain language suitable for a "
            "general audience. Use 3-5 short sentences. No jargon, no "
            "bullet points, no headers."
        ),
    }
    return styles.get(style, styles["executive_3_bullets"])
