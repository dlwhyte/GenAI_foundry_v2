"""
GenAI Foundry v2 — Home Page
MIT Professional Education: Applied Generative AI for Digital Transformation

Landing page for the course-wide demo collection. Each module's demos
live under pages/ and are surfaced in the Streamlit sidebar.
"""

import streamlit as st

st.set_page_config(
    page_title="GenAI Foundry v2",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---- Custom styling (MIT-aligned palette) ----
st.markdown(
    """
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #A91D37;
        margin-bottom: 0.25rem;
    }
    .sub-header {
        font-size: 1.15rem;
        color: #555;
        margin-bottom: 2rem;
    }
    .module-card {
        background-color: #fafafa;
        border-radius: 8px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 0.75rem;
        border-left: 4px solid #A91D37;
    }
    .module-card-planned {
        background-color: #f5f5f5;
        border-radius: 8px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 0.75rem;
        border-left: 4px solid #cccccc;
        color: #888;
    }
    .status-pill {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 0.15rem 0.6rem;
        border-radius: 999px;
        margin-left: 0.5rem;
        vertical-align: middle;
    }
    .status-live { background: #d4edda; color: #155724; }
    .status-planned { background: #e9ecef; color: #6c757d; }
    .status-progress { background: #fff3cd; color: #856404; }
</style>
""",
    unsafe_allow_html=True,
)

# ---- Header ----
st.markdown('<p class="main-header">🎓 GenAI Foundry v2</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Hands-on demos for the MIT PE course <em>Applied Generative AI for Digital Transformation</em> — 2026 curriculum.</p>',
    unsafe_allow_html=True,
)

# ---- Welcome note ----
st.markdown(
    """
Welcome. This is the demo collection that accompanies the lecture series.
Each module has one or more interactive applications you can run during class
or explore on your own.

**Pick a demo from the sidebar on the left to get started**, or read the module
overview below to see what's available.
"""
)

# ---- Status callout ----
st.info(
    """
🚧 **This repository is under active development.**
New modules are added as the course progresses. If a module below shows
*Planned*, it isn't built yet — check back as the term moves forward.
"""
)

st.markdown("---")

# ---- Module list ----
st.markdown("## Modules")

modules = [
    {
        "num": 1,
        "title": "The AI Moment",
        "blurb": "What makes this moment different. The transformer story, the Klarna reality check, and the rise of agent infrastructure (MCP).",
        "demos": [
            "**LLM Live Demo** — see a model summarize a real document in seconds",
            "**Cost Calculator** — what does this actually cost at scale?",
            "**MCP Explorer** — how agents reach the tools where real work happens",
        ],
        "status": "in_progress",
    },
    {
        "num": 2,
        "title": "TBD",
        "blurb": "Module 2 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
    {
        "num": 3,
        "title": "TBD",
        "blurb": "Module 3 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
    {
        "num": 4,
        "title": "TBD",
        "blurb": "Module 4 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
    {
        "num": 5,
        "title": "TBD",
        "blurb": "Module 5 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
    {
        "num": 6,
        "title": "TBD",
        "blurb": "Module 6 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
    {
        "num": 7,
        "title": "TBD",
        "blurb": "Module 7 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
    {
        "num": 8,
        "title": "TBD",
        "blurb": "Module 8 content is being finalized.",
        "demos": [],
        "status": "planned",
    },
]

status_meta = {
    "live": ("Available", "status-live"),
    "in_progress": ("In progress", "status-progress"),
    "planned": ("Planned", "status-planned"),
}

for m in modules:
    card_class = "module-card" if m["status"] != "planned" else "module-card-planned"
    label, pill_class = status_meta[m["status"]]
    demos_html = ""
    if m["demos"]:
        demos_html = "<ul>" + "".join(f"<li>{d}</li>" for d in m["demos"]) + "</ul>"
    st.markdown(
        f"""
        <div class="{card_class}">
        <h4 style="margin: 0;">Module {m['num']} — {m['title']}
            <span class="status-pill {pill_class}">{label}</span>
        </h4>
        <p style="margin: 0.5rem 0;">{m['blurb']}</p>
        {demos_html}
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---- Footer ----
st.markdown("---")
st.markdown(
    """
<div style="text-align: center; color: #666; font-size: 0.9rem;">
<p>MIT Professional Education — <em>Applied Generative AI for Digital Transformation</em></p>
<p>
  GenAI Foundry v2 · 2026 ·
  <a href="https://github.com/dlwhyte/GenAI_foundry_v2" target="_blank">GitHub</a> ·
  <a href="https://github.com/dlwhyte/GenAI_foundry" target="_blank">v1 (archived)</a>
</p>
</div>
""",
    unsafe_allow_html=True,
)
