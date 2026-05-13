"""
Module 1 — LLM Live Demo

The visual moment where students see an LLM summarize a real document in
seconds. Designed to slot in after slide 7 (Self-attention, simply) of the
Module 1 lecture deck.

Two modes:
    Live Mode — calls OpenAI with the user's API key, streams in real time
    Demo Mode — replays a pre-cached response, also streamed for continuity

Bridge line from slide 7:
    "That's the mechanism. Let me show you what falls out of it."
"""

import os
import sys
import time
from pathlib import Path

import streamlit as st

# Make the `shared` package importable when Streamlit runs this file from /pages/
ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shared.openai_client import (
    stream_summary,
    StreamChunk,
    CompletedResponse,
    count_input_tokens,
)
from shared.demo_mode import stream_cached
from shared.pricing import LIVE_DEMO_MODELS
from shared.sample_documents import SAMPLES

from openai import AuthenticationError, RateLimitError, APIError


# ============================================================
# Page setup
# ============================================================

st.set_page_config(
    page_title="M1: LLM Live Demo",
    page_icon="🪄",
    layout="wide",
)

st.markdown(
    """
<style>
    .demo-header { font-size: 2.0rem; font-weight: 700; color: #A91D37; margin-bottom: 0.2rem; }
    .demo-sub    { font-size: 1.05rem; color: #555; margin-bottom: 1.5rem; }
    .stat-box {
        background: #fafafa; border-left: 4px solid #A91D37; padding: 0.8rem 1rem;
        border-radius: 6px; margin-bottom: 0.5rem;
    }
    .stat-label { font-size: 0.8rem; color: #888; text-transform: uppercase; letter-spacing: 0.05em; }
    .stat-value { font-size: 1.4rem; font-weight: 700; color: #1A1A1A; }
    .stat-value-red { font-size: 1.4rem; font-weight: 700; color: #A91D37; }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<p class="demo-header">🪄 Module 1 — LLM Live Demo</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="demo-sub">Watch a model summarize a real document in seconds. '
    "The visceral version of what slide 7 explained.</p>",
    unsafe_allow_html=True,
)


# ============================================================
# Sidebar — controls
# ============================================================

with st.sidebar:
    st.markdown("### ⚙️ Demo Controls")

    demo_mode = st.toggle(
        "Demo Mode (use cached response)",
        value=False,
        help="ON: replays a pre-recorded response — works without internet or API key. "
             "OFF: calls OpenAI live using your API key.",
    )

    st.markdown("---")

    if not demo_mode:
        st.markdown("**🔑 OpenAI API Key**")
        api_key = st.text_input(
            "API key",
            type="password",
            value=os.environ.get("OPENAI_API_KEY", ""),
            help="Your key stays in your browser session. Not logged, not stored.",
            label_visibility="collapsed",
        )
        if not api_key:
            st.warning("Enter your API key, or turn on Demo Mode above.")
    else:
        api_key = None
        st.success("✅ Demo Mode is ON. No API key needed.")

    st.markdown("---")
    st.markdown("**🤖 Model**")

    model_choice = st.selectbox(
        "Model",
        options=LIVE_DEMO_MODELS,
        format_func=lambda m: f"{m.display_name} — ${m.input_per_1m}/${m.output_per_1m} per 1M",
        index=0,
        label_visibility="collapsed",
    )
    st.caption(model_choice.notes)

    if demo_mode and model_choice.id != "gpt-4o":
        st.info(
            "ℹ️ Demo Mode replays a gpt-4o cached response. "
            "Switch off Demo Mode to use this model live."
        )

    st.markdown("---")
    st.markdown("**📄 Document**")
    doc_choice = st.radio(
        "Document",
        options=SAMPLES,
        format_func=lambda s: s.display_name,
        label_visibility="collapsed",
    )
    st.caption(doc_choice.description)


# ============================================================
# Main pane — two columns
# ============================================================

col_doc, col_response = st.columns([1, 1], gap="large")

with col_doc:
    st.markdown("#### 📄 The document")
    document_text = doc_choice.load()
    st.text_area(
        "Document text",
        value=document_text,
        height=420,
        label_visibility="collapsed",
        disabled=True,
    )
    input_tokens_preview = count_input_tokens(document_text, model_choice.id)
    st.caption(
        f"~{len(document_text):,} characters · "
        f"~{len(document_text.split()):,} words · "
        f"{input_tokens_preview:,} tokens"
    )

with col_response:
    st.markdown("#### ✨ The summary")

    run_button = st.button(
        "▶ Summarize this document",
        type="primary",
        use_container_width=True,
        disabled=(not demo_mode and not api_key),
    )

    response_placeholder = st.empty()
    stats_placeholder = st.empty()


# ============================================================
# Run the demo
# ============================================================

if run_button:
    accumulated_text = ""
    response_placeholder.empty()
    stats_placeholder.empty()

    try:
        # Pick the right generator: cached vs live
        if demo_mode:
            cache_key = f"{doc_choice.key}_gpt4o_summary"
            generator = stream_cached(cache_key)
        else:
            generator = stream_summary(
                api_key=api_key,
                document_text=document_text,
                model=model_choice,
                summary_style="executive_3_bullets",
            )

        completed: CompletedResponse | None = None

        # Stream — update the placeholder as text arrives
        for item in generator:
            if isinstance(item, StreamChunk):
                accumulated_text += item.text
                response_placeholder.markdown(accumulated_text + " ▌")
            elif isinstance(item, CompletedResponse):
                completed = item

        # Final state: drop the cursor, show stats
        response_placeholder.markdown(accumulated_text)

        if completed:
            with stats_placeholder.container():
                st.markdown("---")
                s1, s2, s3, s4 = st.columns(4)
                with s1:
                    st.markdown(
                        f'<div class="stat-box">'
                        f'<div class="stat-label">Input tokens</div>'
                        f'<div class="stat-value">{completed.input_tokens:,}</div>'
                        f'</div>', unsafe_allow_html=True
                    )
                with s2:
                    st.markdown(
                        f'<div class="stat-box">'
                        f'<div class="stat-label">Output tokens</div>'
                        f'<div class="stat-value">{completed.output_tokens:,}</div>'
                        f'</div>', unsafe_allow_html=True
                    )
                with s3:
                    st.markdown(
                        f'<div class="stat-box">'
                        f'<div class="stat-label">Latency</div>'
                        f'<div class="stat-value">{completed.latency_seconds:.1f}s</div>'
                        f'</div>', unsafe_allow_html=True
                    )
                with s4:
                    st.markdown(
                        f'<div class="stat-box">'
                        f'<div class="stat-label">Cost (this call)</div>'
                        f'<div class="stat-value-red">${completed.cost["total_cost_usd"]:.4f}</div>'
                        f'</div>', unsafe_allow_html=True
                    )

                # Stash the result so the Cost Calculator can pick it up
                st.session_state["last_live_demo"] = {
                    "input_tokens": completed.input_tokens,
                    "output_tokens": completed.output_tokens,
                    "model_id": completed.model_id,
                    "document_key": doc_choice.key,
                    "timestamp": time.time(),
                }

                st.info(
                    "💡 **Next:** open the Cost Calculator in the sidebar — "
                    "it'll pick up these token counts and show what this call "
                    "would cost at scale (1K, 10K, 1M calls).",
                    icon="➡️",
                )

    except AuthenticationError:
        st.error(
            "🔑 **Authentication failed.** Your API key was rejected by OpenAI. "
            "Double-check the key in the sidebar, or turn on Demo Mode."
        )
    except RateLimitError:
        st.error(
            "⏱️ **Rate limit hit.** Your OpenAI account is over its quota or "
            "rate limit. Wait a moment and try again, or turn on Demo Mode."
        )
    except APIError as e:
        st.error(
            f"⚠️ **OpenAI API error:** {e}\n\n"
            "Try again, or turn on Demo Mode to keep moving."
        )
    except FileNotFoundError as e:
        st.error(f"📁 **Cached response missing.** {e}")
    except Exception as e:
        st.error(f"❌ **Unexpected error:** {type(e).__name__}: {e}")


# ============================================================
# Footer — lecture context
# ============================================================

with st.expander("📖 How this demo fits the Module 1 lecture"):
    st.markdown(
        """
**Where this lands in the deck:** after slide 7 (*Self-attention, simply*), before slide 8 (*Why this matters for leaders*).

**The bridge line:** *"That's the mechanism. Let me show you what falls out of it."*

**What to draw attention to in lecture:**
- The speed — 600 tokens of dense corporate language summarized in ~4 seconds
- The cost — fractions of a cent for what would take an analyst 5+ minutes
- The structure — the model didn't just shorten the text, it identified what *matters*

**Setting up the next demo:** at the end, point students to the Cost Calculator.
Same numbers, projected to 1K / 10K / 1M calls — which sets up the Klarna section
(slide 12+) where 700 agents' worth of work suddenly has plausible economics.
"""
    )
