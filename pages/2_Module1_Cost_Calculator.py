"""
Module 1 — LLM Cost Calculator

The economics behind the Klarna story. Takes a per-call cost (either from
the Live Demo via session state, or manually entered) and projects it
across model choices and call volumes.

Designed to slot in after slide 11 (Co-Pilot Principle) of the Module 1
lecture deck.

Bridge line from slide 11:
    "Doniz says judgment is the secret sauce. But there's another question
     lurking underneath — is this economically viable at scale?"
"""

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shared.pricing import ALL_MODELS


# ============================================================
# Page setup
# ============================================================

st.set_page_config(
    page_title="M1: Cost Calculator",
    page_icon="💰",
    layout="wide",
)

st.markdown(
    """
<style>
    .demo-header { font-size: 2.0rem; font-weight: 700; color: #A91D37; margin-bottom: 0.2rem; }
    .demo-sub    { font-size: 1.05rem; color: #555; margin-bottom: 1.5rem; }
    .big-stat {
        background: #fafafa; border-left: 4px solid #A91D37; padding: 1rem 1.2rem;
        border-radius: 6px; margin-bottom: 0.6rem;
    }
    .big-stat-label { font-size: 0.78rem; color: #888; text-transform: uppercase; letter-spacing: 0.05em; }
    .big-stat-value { font-size: 1.7rem; font-weight: 700; color: #1A1A1A; line-height: 1.1; }
    .big-stat-value-red { font-size: 1.7rem; font-weight: 700; color: #A91D37; line-height: 1.1; }
    .source-banner {
        background: #FFF7E6; border-left: 4px solid #E0B060; padding: 0.7rem 1rem;
        border-radius: 6px; margin-bottom: 1rem;
        font-size: 0.95rem;
    }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<p class="demo-header">💰 Module 1 — LLM Cost Calculator</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="demo-sub">One call costs a fraction of a cent. '
    "At a million calls a day, that fraction becomes a budget decision.</p>",
    unsafe_allow_html=True,
)


# ============================================================
# Sidebar — inputs (handoff from Live Demo OR manual)
# ============================================================

handoff = st.session_state.get("last_live_demo")

with st.sidebar:
    st.markdown("### ⚙️ Inputs")

    if handoff:
        st.markdown(
            f'<div class="source-banner">📥 <strong>Picked up from Live Demo</strong><br>'
            f'<small>{handoff["input_tokens"]:,} in / {handoff["output_tokens"]:,} out '
            f'· model: {handoff["model_id"]}</small></div>',
            unsafe_allow_html=True,
        )
        default_in = handoff["input_tokens"]
        default_out = handoff["output_tokens"]
        if st.button("🔄 Clear and enter manually", use_container_width=True):
            st.session_state.pop("last_live_demo", None)
            st.rerun()
    else:
        st.info(
            "💡 Tip: run the **Live Demo** first and these numbers will fill in "
            "automatically. Or enter your own below.",
            icon="ℹ️",
        )
        default_in = 600
        default_out = 200

    input_tokens = st.number_input(
        "Input tokens per call",
        min_value=1, max_value=200_000, value=default_in, step=50,
        help="How many tokens are in the prompt + document the model receives.",
    )
    output_tokens = st.number_input(
        "Output tokens per call",
        min_value=1, max_value=10_000, value=default_out, step=10,
        help="How long the model's response is. Output is typically 4× more expensive than input.",
    )

    st.markdown("---")
    st.markdown("**📈 Call volume**")
    volume = st.select_slider(
        "Calls per month",
        options=[1_000, 10_000, 100_000, 1_000_000, 10_000_000],
        value=1_000_000,
        format_func=lambda v: f"{v:,}",
    )


# ============================================================
# Build the cost table
# ============================================================

rows = []
for m in ALL_MODELS:
    c = m.cost_for(input_tokens, output_tokens)
    rows.append({
        "Model": m.display_name,
        "Provider": m.provider,
        "Input $/1M": m.input_per_1m,
        "Output $/1M": m.output_per_1m,
        "Per-call cost (USD)": c["total_cost_usd"],
        "model_id": m.id,
    })

df = pd.DataFrame(rows).sort_values("Per-call cost (USD)").reset_index(drop=True)

cheapest = df.iloc[0]
priciest = df.iloc[-1]
spread = priciest["Per-call cost (USD)"] / cheapest["Per-call cost (USD)"] if cheapest["Per-call cost (USD)"] > 0 else 0


# ============================================================
# Per-call cost
# ============================================================

st.markdown("### Cost of a single call")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f'<div class="big-stat">'
        f'<div class="big-stat-label">Cheapest per call</div>'
        f'<div class="big-stat-value">${cheapest["Per-call cost (USD)"]:.5f}</div>'
        f'<small>{cheapest["Model"]}</small>'
        f'</div>', unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="big-stat">'
        f'<div class="big-stat-label">Most expensive per call</div>'
        f'<div class="big-stat-value">${priciest["Per-call cost (USD)"]:.5f}</div>'
        f'<small>{priciest["Model"]}</small>'
        f'</div>', unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="big-stat">'
        f'<div class="big-stat-label">Spread</div>'
        f'<div class="big-stat-value-red">{spread:.0f}×</div>'
        f'<small>same task, same prompt</small>'
        f'</div>', unsafe_allow_html=True,
    )

fig_call = px.bar(
    df,
    x="Per-call cost (USD)",
    y="Model",
    orientation="h",
    color="Provider",
    color_discrete_sequence=["#A91D37", "#1A4D7A", "#666666"],
    text=df["Per-call cost (USD)"].map(lambda v: f"${v:.5f}"),
)
fig_call.update_traces(textposition="outside")
fig_call.update_layout(
    yaxis_title="",
    xaxis_title="USD per call",
    height=300,
    margin=dict(l=10, r=80, t=10, b=10),
    showlegend=False,
)
st.plotly_chart(fig_call, use_container_width=True)


# ============================================================
# Scale projection
# ============================================================

st.markdown("---")
st.markdown(f"### Cost at scale: **{volume:,} calls / month**")

df["Monthly cost (USD)"] = df["Per-call cost (USD)"] * volume
df["Annual cost (USD)"] = df["Monthly cost (USD)"] * 12

cheapest_monthly = df.iloc[0]["Monthly cost (USD)"]
priciest_monthly = df.iloc[-1]["Monthly cost (USD)"]
monthly_diff = priciest_monthly - cheapest_monthly

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f'<div class="big-stat">'
        f'<div class="big-stat-label">Cheapest, per month</div>'
        f'<div class="big-stat-value">${cheapest_monthly:,.0f}</div>'
        f'<small>{df.iloc[0]["Model"]}</small>'
        f'</div>', unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="big-stat">'
        f'<div class="big-stat-label">Most expensive, per month</div>'
        f'<div class="big-stat-value">${priciest_monthly:,.0f}</div>'
        f'<small>{df.iloc[-1]["Model"]}</small>'
        f'</div>', unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="big-stat">'
        f'<div class="big-stat-label">Difference</div>'
        f'<div class="big-stat-value-red">${monthly_diff:,.0f}/mo</div>'
        f'<small>${monthly_diff * 12:,.0f}/year</small>'
        f'</div>', unsafe_allow_html=True,
    )

# Volume sweep — show how cost grows across volumes for every model
volumes = [1_000, 10_000, 100_000, 1_000_000, 10_000_000]
sweep_rows = []
for m in ALL_MODELS:
    per_call = m.cost_for(input_tokens, output_tokens)["total_cost_usd"]
    for v in volumes:
        sweep_rows.append({"Model": m.display_name, "Calls / month": v, "Monthly cost": per_call * v})
sweep_df = pd.DataFrame(sweep_rows)

fig_sweep = px.line(
    sweep_df,
    x="Calls / month",
    y="Monthly cost",
    color="Model",
    log_x=True,
    log_y=True,
    markers=True,
    color_discrete_sequence=["#A91D37", "#1A4D7A", "#999999"],
)
fig_sweep.update_layout(
    height=380,
    margin=dict(l=10, r=10, t=30, b=10),
    yaxis_title="Monthly cost (USD, log scale)",
    xaxis_title="Calls per month (log scale)",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)
fig_sweep.add_vline(
    x=volume,
    line_dash="dash",
    line_color="#A91D37",
    annotation_text=f"You are here: {volume:,}",
    annotation_position="top right",
    annotation_font_color="#A91D37",
)
st.plotly_chart(fig_sweep, use_container_width=True)


# ============================================================
# Detail table + export
# ============================================================

st.markdown("---")
st.markdown("### Full breakdown")

display_df = df[[
    "Model", "Provider", "Input $/1M", "Output $/1M",
    "Per-call cost (USD)", "Monthly cost (USD)", "Annual cost (USD)",
]].copy()
display_df["Per-call cost (USD)"] = display_df["Per-call cost (USD)"].map(lambda v: f"${v:.6f}")
display_df["Monthly cost (USD)"] = display_df["Monthly cost (USD)"].map(lambda v: f"${v:,.2f}")
display_df["Annual cost (USD)"] = display_df["Annual cost (USD)"].map(lambda v: f"${v:,.2f}")
display_df["Input $/1M"] = display_df["Input $/1M"].map(lambda v: f"${v:.2f}")
display_df["Output $/1M"] = display_df["Output $/1M"].map(lambda v: f"${v:.2f}")

st.dataframe(display_df, use_container_width=True, hide_index=True)

csv_bytes = df.drop(columns=["model_id"]).to_csv(index=False).encode("utf-8")
st.download_button(
    "📥 Download as CSV",
    data=csv_bytes,
    file_name=f"llm_costs_{input_tokens}in_{output_tokens}out_{volume}calls.csv",
    mime="text/csv",
    use_container_width=False,
)


# ============================================================
# Footer — lecture context
# ============================================================

with st.expander("📖 How this demo fits the Module 1 lecture"):
    st.markdown(
        """
**Where this lands in the deck:** after slide 11 (*Co-Pilot Principle*), before slide 12
(*Klarna section divider*).

**The bridge line:** *"Doniz says judgment is the secret sauce. But there's another
question lurking underneath — is this economically viable at scale?"*

**The teaching arc:**
1. Show the per-call cost — fractions of a cent
2. Push the volume slider to 1M/month — suddenly real money
3. Highlight the spread — same task, 10–100× cost variance by model choice
4. Pivot to Klarna: "this is the math that made replacing 700 agents look obvious in 2024"

**Pricing snapshot:** May 2026. Verify before each course offering. Models and pricing
are defined in `shared/pricing.py`.
"""
    )
