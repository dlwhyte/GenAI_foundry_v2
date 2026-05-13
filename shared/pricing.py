"""
Model pricing — single source of truth for both Live Demo and Cost Calculator.

Prices are per 1M tokens, USD. Updated 2026-05.
Verify before each course offering — providers change pricing frequently.

Last review: 2026-05-13
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelPricing:
    """Pricing and metadata for a single LLM."""

    id: str                  # API identifier (e.g. "gpt-4o")
    display_name: str        # What we show users
    provider: str            # OpenAI, Anthropic, Google, etc.
    input_per_1m: float      # USD per 1M input tokens
    output_per_1m: float     # USD per 1M output tokens
    context_window: int      # Max input tokens
    notes: str = ""          # Optional tagline shown in UI

    def cost_for(self, input_tokens: int, output_tokens: int) -> dict:
        """Return per-call cost broken down."""
        in_cost = (input_tokens / 1_000_000) * self.input_per_1m
        out_cost = (output_tokens / 1_000_000) * self.output_per_1m
        return {
            "input_cost_usd": round(in_cost, 6),
            "output_cost_usd": round(out_cost, 6),
            "total_cost_usd": round(in_cost + out_cost, 6),
        }


# ---- OpenAI ----
GPT_4O = ModelPricing(
    id="gpt-4o",
    display_name="GPT-4o",
    provider="OpenAI",
    input_per_1m=2.50,
    output_per_1m=10.00,
    context_window=128_000,
    notes="Flagship model — strong general capability",
)

GPT_4O_MINI = ModelPricing(
    id="gpt-4o-mini",
    display_name="GPT-4o mini",
    provider="OpenAI",
    input_per_1m=0.15,
    output_per_1m=0.60,
    context_window=128_000,
    notes="Cheap and fast — good for high-volume tasks",
)

GPT_4_TURBO = ModelPricing(
    id="gpt-4-turbo",
    display_name="GPT-4 Turbo",
    provider="OpenAI",
    input_per_1m=10.00,
    output_per_1m=30.00,
    context_window=128_000,
    notes="Older flagship — kept for cost-variance demos",
)

# ---- Convenience collections ----

# Curated short list for the Live Demo dropdown.
# Order matters: default goes first.
LIVE_DEMO_MODELS = [GPT_4O, GPT_4O_MINI, GPT_4_TURBO]

# Full set for Cost Calculator — will expand as more providers added.
ALL_MODELS = [GPT_4O, GPT_4O_MINI, GPT_4_TURBO]

# Lookup by ID
BY_ID = {m.id: m for m in ALL_MODELS}


def get_model(model_id: str) -> ModelPricing:
    """Return a ModelPricing or raise KeyError if unknown."""
    if model_id not in BY_ID:
        raise KeyError(
            f"Unknown model '{model_id}'. Available: {list(BY_ID.keys())}"
        )
    return BY_ID[model_id]
