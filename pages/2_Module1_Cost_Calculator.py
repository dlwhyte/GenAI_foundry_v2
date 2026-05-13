"""
Module 1 — Cost Calculator (placeholder)

Successor to the LLM Cost Explorer from GenAI_foundry v1. To be rebuilt
with updated 2026 pricing tables and a tighter UI focused on the
specific moment it appears in the Module 1 lecture.
"""

import streamlit as st

st.set_page_config(page_title="M1: Cost Calculator", page_icon="💰", layout="wide")

st.markdown("# 💰 Module 1 — LLM Cost Calculator")
st.markdown(
    "_What does it actually cost to do that, at scale? The economics behind the Klarna story._"
)

st.warning(
    "🚧 **Coming soon.** This demo accompanies Module 1, slide 11 "
    "(*Co-Pilot Principle*) → slide 12 (*Klarna section*)."
)

st.markdown("---")
st.markdown(
    """
### What this demo will do

- Take token counts from the Live Demo (or accept manual input)
- Show per-call cost across 10+ current models (OpenAI, Anthropic, Google, open-weight)
- Scale projections: 1K, 10K, 1M, 10M calls
- Highlight the 100x–200x cost variance across model choices
- Export results as CSV/JSON for assignment write-ups

### Differences from v1

- Updated pricing tables (2026)
- Tighter focus — drops scenarios that didn't earn their screen real estate
- Integrates with the Live Demo so token counts flow through automatically
- Demo Mode pre-baked so it works without an API key

### When it lands in lecture

After slide 11 of the Module 1 deck. Bridge line:
> "Doniz says judgment is the secret sauce. But there's another question
> lurking underneath — is this economically viable at scale?"
"""
)
