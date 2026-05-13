"""
Module 1 — MCP Explorer (placeholder)

Successor to the MCP Explorer from AgenticAI_foundry. To be rebuilt
against the current MCP spec and SDK, and integrated with the new
Module 1 lecture flow.
"""

import streamlit as st

st.set_page_config(page_title="M1: MCP Explorer", page_icon="🔌", layout="wide")

st.markdown("# 🔌 Module 1 — MCP Explorer")
st.markdown(
    "_How agents reach the tools where real work happens. The 'USB-C for AI' moment, live._"
)

st.warning(
    "🚧 **Coming soon.** This demo accompanies Module 1, slide 22 "
    "(*What MCP actually does*) → slide 23 (*Closing*)."
)

st.markdown("---")
st.markdown(
    """
### What this demo will do

- Connect to a local or remote MCP server
- Show the tool registry — what tools the agent can discover
- Display each tool's schema (inputs, outputs, description)
- Trigger a real tool call and show the request/response cycle
- Chain two tools to demonstrate multi-step agent reasoning

### When it lands in lecture

After slide 22 of the Module 1 deck. Bridge line:
> "That diagram is abstract. Let me show you a real MCP server and a
> real agent calling it."

### Build status

- [ ] Connect to MCP server (local first, then remote)
- [ ] Tool registry visualization
- [ ] Live tool-call demo
- [ ] Two-tool chain example
- [ ] Demo Mode with pre-recorded interaction
"""
)
