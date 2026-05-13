"""
Load pre-bundled sample documents that students can summarize without
hunting down their own source material.
"""

from __future__ import annotations

from pathlib import Path
from dataclasses import dataclass


SAMPLE_DOCS_DIR = Path(__file__).parent.parent / "data" / "sample_documents"


@dataclass(frozen=True)
class SampleDocument:
    key: str               # Used internally and as cache key
    display_name: str      # What the dropdown shows
    description: str       # One-line context for the user
    filename: str          # File under data/sample_documents/

    def load(self) -> str:
        path = SAMPLE_DOCS_DIR / self.filename
        return path.read_text()


SAMPLES = [
    SampleDocument(
        key="boeing_10k_excerpt",
        display_name="Boeing 10-K Risk Factors (2024)",
        description="Dense corporate filing language. The kind of document executives skim under time pressure.",
        filename="boeing_10k_excerpt.txt",
    ),
    SampleDocument(
        key="klarna_press_release",
        display_name="Klarna AI Press Release (Feb 2024)",
        description="The original 2024 announcement — same source as Module 1 slide 13.",
        filename="klarna_press_release.txt",
    ),
]

BY_KEY = {s.key: s for s in SAMPLES}


def get_sample(key: str) -> SampleDocument:
    if key not in BY_KEY:
        raise KeyError(f"Unknown sample document '{key}'. Available: {list(BY_KEY.keys())}")
    return BY_KEY[key]
