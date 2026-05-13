# Project Notes

Internal working notes for building out GenAI Foundry v2.
Not student-facing — for Dave's reference (and any future TAs).

---

## Architecture decisions

### Why a new repo (not a branch or subfolder)
- Course curriculum is changing wholesale, not incrementally
- Past students need v1 to stay frozen and discoverable
- New repo = clean dependency tree, no compatibility constraints
- Old repo gets a one-line pointer in its README; otherwise untouched

### Why Python 3.11 (not 3.12 or 3.13)
- CrewAI, FAISS, some MCP-adjacent libs lag the latest Python
- 3.11 is the sweet spot for "modern but compatible with everything"
- Revisit before each course offering

### Why Streamlit (still)
- Familiar to past students who used v1
- Lets non-developers explore via the sidebar without learning a framework
- Quick to author new demos as the course evolves
- Trade-off: not ideal for the MCP Explorer's request/response inspection — may need a custom component there

### Demo Mode is non-negotiable
- Every demo MUST work without an API key, via cached responses
- Lecture Wi-Fi fails. APIs have outages. Demo Mode is the safety net.
- Pattern: `shared/demo_mode.py` provides `get_response(key, live_fn)` —
  if `DEMO_MODE=true` env or sidebar toggle is on, return cached; else
  call `live_fn` and cache the result.

---

## Module 1 — current build plan

### Demo 1: LLM Live Demo
**Slot in deck:** after slide 7
**Time on screen:** 2-3 minutes

Build order:
1. Single-shot prompt with OpenAI + Anthropic clients
2. Streaming response display
3. Token counter sidebar (input + output, running cost)
4. Sample document library (10-K excerpt, news article, course PDF page)
5. Demo Mode with 3 pre-cached responses
6. Clear "what's happening right now" annotations during the stream

Key UX decision: keep the prompt visible while the response streams.
Audience needs to see both at once.

### Demo 2: Cost Calculator
**Slot in deck:** after slide 11
**Time on screen:** 4-5 minutes

Reuse v1 logic but:
- Drop the "scenarios" tab (didn't earn its screen)
- Pull token counts directly from Demo 1 via session state
- Refresh pricing for: GPT-4o, GPT-4o-mini, GPT-5 (if released by Q3), Claude Opus 4.7, Claude Sonnet 4.6, Claude Haiku 4.5, Gemini 2.5 Pro/Flash, Llama 3.3, Mistral Large
- Visualize the cliff between frontier and cheap models at 1M-call scale
- Show: "this Live Demo call cost $X. At 1M/month, it's $Y."

### Demo 3: MCP Explorer
**Slot in deck:** after slide 22
**Time on screen:** 5-7 minutes

This is the headline demo of Module 1. Worth real investment.

- Use the MCP Python SDK (https://github.com/modelcontextprotocol/python-sdk)
- Bundle a simple local MCP server with 2-3 useful tools (file read, web fetch, calculator)
- UI shows: connect → discover tools → inspect schema → call tool → see response
- Chain demo: tool 1 output flows into tool 2 input, all decided by the model
- Demo Mode: pre-recorded JSON of a full interaction

---

## Slide → Demo cue sheet

Live this in `slides/SLIDE_DEMO_MAPPING.md` once it exists. For now:

| Slide | After | Demo | Bridge line |
|---|---|---|---|
| 7 | Self-attention, simply | LLM Live Demo | "That's the mechanism. Let me show you what falls out of it." |
| 11 | Co-Pilot Principle (Doniz) | Cost Calculator | "Doniz says judgment is the secret sauce — but is this economically viable at scale?" |
| 22 | What MCP actually does | MCP Explorer | "That diagram is abstract. Let me show you a real one." |

---

## What to do next (in priority order)

1. Create the GitHub repo `GenAI_foundry_v2` (public, MIT license)
2. Push this scaffold
3. Add the one-line pointer to v1's README
4. Build Demo 1 (LLM Live Demo) — fastest path to having something working
5. Build Demo 2 (Cost Calculator) — port + refresh from v1
6. Build Demo 3 (MCP Explorer) — biggest investment, schedule carefully
7. As Modules 2-8 firm up, add their pages

---

## Things to revisit before going live with students

- [ ] Pricing tables in Cost Calculator: lock to a snapshot date in the UI
- [ ] MCP SDK version: pin to the version you tested with
- [ ] API key handling: confirm sidebar input doesn't leak into logs
- [ ] Docker image size: keep under 1.5 GB if possible
- [ ] Beginner guide: walk through Docker setup with screenshots from your actual machine
- [ ] Test on Windows, macOS, Linux at least once each before classroom use
