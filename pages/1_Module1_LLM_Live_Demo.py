"""
Module 1 — LLM Live Demo (placeholder)

This demo is referenced in the Module 1 lecture deck (slide 7+).
Build it next. See planning notes in PROJECT_NOTES.md.
"""

import streamlit as st

st.set_page_config(page_title="M1: LLM Live Demo", page_icon="🪄", layout="wide")

st.markdown("# 🪄 Module 1 — LLM Live Demo")
st.markdown(
    "_Show a model summarize a real document in seconds — the 'consumable for anyone' moment._"
)

st.warning(
    "🚧 **Coming soon.** This demo accompanies Module 1, slide 7 "
    "(*Self-attention, simply*) → slide 8 (*Why this matters for leaders*)."
)

st.markdown("---")
st.markdown(
    """
### What this demo will do

- Accept a pasted document (10-K filing, news article, course PDF excerpt)
- Stream a 3-bullet executive summary from the selected model
- Show token counts, latency, and cost as the response streams
- Run in **Demo Mode** (cached response) or **Live Mode** (real API call)

### When it lands in lecture

After slide 7 of the Module 1 deck. Bridge line:
> "That's the mechanism. Let me show you what falls out of it."

### Build status

- [ ] OpenAI streaming client
- [ ] Anthropic streaming client
- [ ] Demo Mode cached response
- [ ] Token/cost display panel
- [ ] Sample documents library
"""
)
