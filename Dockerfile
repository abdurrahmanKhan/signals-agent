# SignalLens Docker Image
# Builds a containerized ADK agent for SignalLens
# 
# Usage:
#   docker build -t signalens-agent .
#   docker run --env-file .env -p 8080:8080 signalens-agent

FROM python:3.11-slim

WORKDIR /app

# Create non-root user for security
RUN useradd -m myuser
USER myuser

# Add user pip directory to PATH
ENV PATH="/home/myuser/.local/bin:${PATH}"

# Copy and install dependencies
COPY --chown=myuser:myuser requirements.txt /app/requirements.txt
RUN python -m pip install --no-cache-dir -r /app/requirements.txt

# Copy application code
COPY --chown=myuser:myuser signalens /app/agents/signalens

# Google Cloud and ADK Configuration
# Configure these via environment variables or .env file:
# GOOGLE_CLOUD_PROJECT: Your GCP project ID
# GOOGLE_CLOUD_LOCATION: BigQuery location (e.g., us-central1)
# TOOLBOX_URL: MCP Toolbox server URL
ENV GOOGLE_GENAI_USE_VERTEXAI=true

# Expose ADK API server port
EXPOSE 8080

# Start ADK API server
# - Port: 8080
# - Session storage: In-memory (stateless)
# - Artifact storage: In-memory (stateless)
CMD ["adk", "api_server", "--port=8080", "--host=0.0.0.0", "--session_service_uri=memory://", "--artifact_service_uri=memory://", "/app/agents"]