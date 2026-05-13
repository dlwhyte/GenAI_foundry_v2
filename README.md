# GenAI Foundry v2

**Hands-on demos for the MIT Professional Education course *Applied Generative AI for Digital Transformation*** — 2026 curriculum.

This repository contains interactive Streamlit applications that accompany the eight modules of the course. Each demo is designed to be run live during lectures and explored independently by students afterward.

---

## ⚠️ Looking for the previous version?

The 2024–2025 course materials are preserved at **[GenAI_foundry](https://github.com/dlwhyte/GenAI_foundry)**. That repository is no longer actively developed but remains available for students who completed the earlier version of the course.

This repo (`v2`) is a clean rebuild aligned with the revised 2026 curriculum.

---

## Modules

| # | Module | Demo(s) | Status |
|---|--------|---------|--------|
| 1 | The AI Moment | LLM Live Demo, Cost Calculator, MCP Explorer | 🟢 In progress |
| 2 | _TBD_ | _TBD_ | ⚪ Planned |
| 3 | _TBD_ | _TBD_ | ⚪ Planned |
| 4 | _TBD_ | _TBD_ | ⚪ Planned |
| 5 | _TBD_ | _TBD_ | ⚪ Planned |
| 6 | _TBD_ | _TBD_ | ⚪ Planned |
| 7 | _TBD_ | _TBD_ | ⚪ Planned |
| 8 | _TBD_ | _TBD_ | ⚪ Planned |

---

## Quick Start

### Option 1: Docker (recommended)

The fastest way to run everything without worrying about Python versions or dependencies.

```bash
git clone https://github.com/dlwhyte/GenAI_foundry_v2.git
cd GenAI_foundry_v2
docker build -t genai-foundry-v2 .
docker run -p 8501:8501 genai-foundry-v2
```

Then open **http://localhost:8501** in your browser.

📘 New to Docker? See [`DOCKER_GUIDE.md`](DOCKER_GUIDE.md) for a step-by-step setup with screenshots.

### Option 2: Local Python

If you'd rather run Python directly:

```bash
git clone https://github.com/dlwhyte/GenAI_foundry_v2.git
cd GenAI_foundry_v2
python -m venv venv
source venv/bin/activate          # macOS/Linux
# venv\Scripts\activate           # Windows
pip install -r requirements.txt
streamlit run Home.py
```

Requires **Python 3.11 or 3.12** (3.13 is not yet supported by all dependencies).

---

## API Keys

Some demos call OpenAI or Anthropic APIs. To use those features:

1. Get a key from [platform.openai.com](https://platform.openai.com) or [console.anthropic.com](https://console.anthropic.com)
2. Either:
   - Enter it in the sidebar of the relevant demo (it stays in your browser session), **or**
   - Set it as an environment variable before launching:
     ```bash
     export OPENAI_API_KEY="sk-..."
     export ANTHROPIC_API_KEY="sk-ant-..."
     ```

Every demo includes a **Demo Mode** that runs without any API key, using cached responses. This guarantees the demo works during lectures even if Wi-Fi is unreliable or an API is having a bad day.

---

## Repository Structure

```
GenAI_foundry_v2/
├── Home.py                          # Landing page (course overview)
├── pages/
│   ├── 1_Module1_LLM_Live_Demo.py
│   ├── 2_Module1_Cost_Calculator.py
│   ├── 3_Module1_MCP_Explorer.py
│   └── ...                          # added per module as course progresses
├── shared/                          # reusable helpers (api clients, formatters)
├── data/                            # cached responses for Demo Mode
├── Dockerfile
├── requirements.txt
├── DOCKER_GUIDE.md                  # beginner-friendly Docker setup
├── BEGINNERS_GUIDE.md               # local Python setup with no prior knowledge assumed
└── README.md                        # this file
```

Each demo is a single Streamlit page under `pages/`. Streamlit auto-discovers them and renders the sidebar. The numeric prefix (`1_`, `2_`, ...) controls display order.

---

## For Students

- You do **not** need to grade well on any of these demos. They are supplementary.
- You do **not** need to install anything to follow along in lecture.
- If you want to explore after class, follow the Quick Start above. The Docker path is the most reliable.
- If something breaks, check the relevant module's troubleshooting section first. If you're still stuck, open an Issue on this repo or email me.

## For Instructors / TAs

- Every demo has a **Demo Mode** toggle. Use it during lectures for guaranteed-to-work, scripted walkthroughs.
- Pre-cached responses live in `data/demo_responses/`. To add new ones, see [`shared/demo_mode.py`](shared/demo_mode.py).
- The lecture deck (`AGAI_Module1_The_AI_Moment.pptx`) references these demos at specific slide breaks. See `slides/SLIDE_DEMO_MAPPING.md` for the cue sheet.

---

## License

MIT License — see [`LICENSE`](LICENSE).

## Maintainer

David Whyte — Learning Facilitator, MIT Professional Education.
