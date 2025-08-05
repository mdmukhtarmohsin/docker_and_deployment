# Multi-stage build with uv package manager
FROM python:3.11-slim as builder

# Install uv package manager
RUN apt-get update && apt-get install -y curl && \
    curl -sSL https://raw.githubusercontent.com/tiangolo/uvicorn-gunicorn-fastapi-docker/master/requirements.txt -o requirements.txt && \
    pip install uv

# Copy and install dependencies using uv
COPY pyproject.toml .
RUN uv install

# Optimize for production
FROM python:3.11-slim as runtime

# Set working directory
WORKDIR /app

# Copy built application
COPY --from=builder /app /app

# Set up non-root user
RUN adduser --disabled-password appuser
USER appuser

# Copy environment variables
COPY .env .env

# Configure proper entrypoint
ENTRYPOINT ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8000/health || exit 1

# Expose the application port
EXPOSE 8000