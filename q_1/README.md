dockerfile
# Multi-stage build with uv package manager
FROM python:3.11-slim as builder
# Install uv package manager
RUN pip install uv
# Copy and install dependencies using uv
COPY pyproject.toml .
RUN uv install

FROM python:3.11-slim as runtime
# Copy built application
COPY --from=builder /app /app
WORKDIR /app
# Set up non-root user
RUN useradd -m appuser
USER appuser
# Configure proper entrypoint
ENTRYPOINT ["uv", "run", "main:app"]