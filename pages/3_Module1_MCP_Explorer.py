"""
Module 1 — MCP Explorer

The "USB-C for AI" moment, made tangible. Walks students through a real
MCP exchange step-by-step, showing the actual JSON-RPC messages an agent
exchanges with an MCP server.

Why a simulator rather than a live MCP connection:
- Pedagogical: students can step through and inspect each message
- Reliable: works in lecture regardless of network or local server state
- Realistic: messages are valid JSON-RPC 2.0, matching the actual spec

Designed to slot in after slide 22 (What MCP actually does) of the Module 1
lecture deck.

Bridge line from slide 22:
    "That diagram is abstract. Let me show you a real MCP server and a
     real agent calling it."
"""

import json
import sys
import time
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


SCENARIOS_DIR = ROOT / "data" / "mcp_scenarios"


# ============================================================
# Load scenarios
# ============================================================

def available_scenarios() -> list[Path]:
    if not SCENARIOS_DIR.exists():
        return []
    return sorted(SCENARIOS_DIR.glob("*.json"))


def load_scenario(path: Path) -> dict:
    with path.open() as f:
        return json.load(f)


# ============================================================
# Page setup
# ============================================================

st.set_page_config(
    page_title="M1: MCP Explorer",
    page_icon="🔌",
    layout="wide",
)

st.markdown(
    """
<style>
    .demo-header { font-size: 2.0rem; font-weight: 700; color: #A91D37; margin-bottom: 0.2rem; }
    .demo-sub    { font-size: 1.05rem; color: #555; margin-bottom: 1.5rem; }
    .step-active {
        background: #FFF7E6; border-left: 4px solid #A91D37; padding: 0.8rem 1rem;
        border-radius: 6px; margin-bottom: 0.8rem;
    }
    .step-done {
        background: #F0F8F0; border-left: 4px solid #60A060; padding: 0.6rem 1rem;
        border-radius: 6px; margin-bottom: 0.4rem;
        color: #555;
    }
    .step-pending {
        background: #F5F5F5; border-left: 4px solid #CCCCCC; padding: 0.6rem 1rem;
        border-radius: 6px; margin-bottom: 0.4rem;
        color: #999;
    }
    .actor-agent {
        background: #2A2A2A; color: white; padding: 0.4rem 0.8rem;
        border-radius: 4px; font-weight: 600; display: inline-block;
    }
    .actor-server {
        background: #A91D37; color: white; padding: 0.4rem 0.8rem;
        border-radius: 4px; font-weight: 600; display: inline-block;
    }
    .arrow { font-size: 1.3rem; color: #888; margin: 0 0.5rem; }
    .scenario-summary {
        background: #F0F4F8; border-left: 4px solid #1A4D7A; padding: 1rem 1.2rem;
        border-radius: 6px; margin-top: 1rem;
    }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<p class="demo-header">🔌 Module 1 — MCP Explorer</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="demo-sub">Step through a real MCP exchange. '
    "Watch an agent discover tools, decide what to do, and call them — one message at a time.</p>",
    unsafe_allow_html=True,
)


# ============================================================
# Sidebar — scenario picker + controls
# ============================================================

scenarios = available_scenarios()

if not scenarios:
    st.error("No MCP scenarios found in `data/mcp_scenarios/`. The repo is missing data files.")
    st.stop()

with st.sidebar:
    st.markdown("### ⚙️ Demo Controls")

    scenario_path = st.selectbox(
        "Scenario",
        options=scenarios,
        format_func=lambda p: p.stem.replace("_", " ").title(),
    )

    scenario = load_scenario(scenario_path)

    st.caption(scenario.get("description", ""))

    st.markdown("---")
    st.markdown("**▶ Playback**")

    # Init or reset state per scenario
    state_key = f"mcp_step_{scenario_path.stem}"
    if state_key not in st.session_state:
        st.session_state[state_key] = 0

    current_step = st.session_state[state_key]
    total_steps = len(scenario["steps"])

    c1, c2 = st.columns(2)
    with c1:
        if st.button("◀ Back", use_container_width=True, disabled=(current_step == 0)):
            st.session_state[state_key] = max(0, current_step - 1)
            st.rerun()
    with c2:
        if st.button(
            "Next ▶",
            use_container_width=True,
            disabled=(current_step >= total_steps),
            type="primary",
        ):
            st.session_state[state_key] = min(total_steps, current_step + 1)
            st.rerun()

    if st.button("🔄 Restart", use_container_width=True):
        st.session_state[state_key] = 0
        st.rerun()

    st.markdown(f"**Step {min(current_step, total_steps)} of {total_steps}**")
    progress = current_step / total_steps if total_steps else 0
    st.progress(progress)


# ============================================================
# Main pane
# ============================================================

# User's request at the top
st.markdown("### 🎯 The user's request")
st.info(f"💬 *{scenario['user_request']}*")

st.markdown("---")

# All steps — render as a stack. Active step is expanded; done steps are summarised; pending are dimmed.
st.markdown("### 📡 MCP exchange")

for i, step in enumerate(scenario["steps"], start=1):
    if i < current_step:
        # Already revealed — show as collapsed done card
        st.markdown(
            f'<div class="step-done">'
            f'<strong>✓ Step {i}.</strong> {step["title"]}'
            f'</div>',
            unsafe_allow_html=True,
        )

    elif i == current_step:
        # Active step — show in full
        st.markdown(
            f'<div class="step-active">'
            f'<strong>Step {i}.</strong> {step["title"]}<br>'
            f'<small style="color: #555">{step["description"]}</small>'
            f'</div>',
            unsafe_allow_html=True,
        )

        # Direction indicator
        if step.get("direction") == "agent_to_server":
            st.markdown(
                '<div style="margin: 0.5rem 0;">'
                '<span class="actor-agent">🤖 Agent</span>'
                '<span class="arrow">→</span>'
                '<span class="actor-server">🔌 MCP server</span>'
                '</div>',
                unsafe_allow_html=True,
            )

        # Two columns: request | response
        req_col, resp_col = st.columns(2)
        with req_col:
            st.markdown("**📤 Request (agent → server)**")
            st.code(json.dumps(step["message"], indent=2), language="json")
        with resp_col:
            st.markdown("**📥 Response (server → agent)**")
            st.code(json.dumps(step["server_response"], indent=2), language="json")

        # Inline annotation for the FIRST step — explain JSON-RPC briefly
        if i == 1:
            with st.expander("📚 What is this format? (JSON-RPC 2.0)"):
                st.markdown(
                    """
MCP uses **JSON-RPC 2.0** under the hood — a simple message format that pairs
each request with a response by ID.

Every request has:
- `jsonrpc`: always `"2.0"`
- `id`: a number the response will echo back, so requests and replies can be matched
- `method`: what to do (e.g. `tools/list`, `tools/call`)
- `params`: arguments, if any

The protocol is transport-agnostic — these messages can flow over stdio, HTTP,
WebSockets, or any other channel. That's part of why MCP scales.
"""
                )

    else:
        # Pending — show dimmed
        st.markdown(
            f'<div class="step-pending">'
            f'<strong>Step {i}.</strong> {step["title"]}'
            f'</div>',
            unsafe_allow_html=True,
        )


# Summary at the end
if current_step >= total_steps:
    st.markdown("---")
    st.markdown(
        f'<div class="scenario-summary">'
        f'<strong>🎬 Scenario complete</strong><br>'
        f'{scenario["summary"]}'
        f'</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# Footer — lecture context
# ============================================================

st.markdown("---")

with st.expander("📖 How this demo fits the Module 1 lecture"):
    st.markdown(
        """
**Where this lands in the deck:** after slide 22 (*What MCP actually does* — architecture diagram).

**The bridge line:** *"That diagram is abstract. Let me show you a real MCP server and a real agent calling it."*

**The teaching arc:**
1. Start at Step 0, run the user request
2. Hit **Next ▶** for tool discovery — point out: the agent didn't know what tools existed until it asked
3. Next for the calendar call — point out: structured arguments, structured response
4. Next for contact lookup — point out: the agent decided to chain a second tool
5. Next for email draft — point out: the agent composed a coherent reply using earlier results
6. Land on the summary: *no custom integration code was written by the agent's developers*

**What students should walk away with:**
- MCP messages are simple JSON. There's no magic.
- The agent's *reasoning* is what selects and chains tools — the protocol just makes them available.
- N tools + M agents used to mean N×M custom integrations. With MCP it's N+M.

**Why a simulator, not a live server:** classroom reliability + the ability to step
through each message. For a real implementation walkthrough, point students at
[modelcontextprotocol.io](https://modelcontextprotocol.io).
"""
    )
