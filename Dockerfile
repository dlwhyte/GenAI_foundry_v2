# GenAI Foundry v2 — Dockerfile
# Python 3.11 is the safest pin: TensorFlow, CrewAI, and several MCP-adjacent
# libraries are not yet fully compatible with 3.13.

FROM python:3.11-slim

# Stop Python from buffering stdout/stderr (better logs in containers)
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Install system deps that some Python packages need at build time.
# Kept minimal — add here only if a new dep needs a compiler/header.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps first for better layer caching.
# Editing application code won't invalidate the pip-install layer.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code (everything else)
COPY . .

# Streamlit defaults
EXPOSE 8501

# Healthcheck — useful in production-like setups and for `docker ps` status
HEALTHCHECK --interval=30s --timeout=10s --start-period=20s --retries=3 \
    CMD curl --fail http://localhost:8501/_stcore/health || exit 1

CMD ["streamlit", "run", "Home.py", \
     "--server.port=8501", \
     "--server.address=0.0.0.0", \
     "--server.headless=true", \
     "--browser.gatherUsageStats=false"]
