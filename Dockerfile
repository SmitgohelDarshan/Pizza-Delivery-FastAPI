# Python base image
FROM python:3.15-slim

# Set working directory
WORKDIR /app

# Install uv
RUN pip install --no-cache-dir uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install production dependencies
RUN uv sync --frozen --no-dev --no-install-project

# Add virtual environment to PATH
ENV PATH="/app/.venv/bin:$PATH"

# Copy application files
COPY app ./app

# Copy Alembic migration files
COPY alembic ./alembic
COPY alembic.ini ./

# Expose FastAPI port
EXPOSE 8000

# Start FastAPI
CMD ["sh", "-c", "fastapi run app/main.py --host 0.0.0.0 --port ${PORT:-8000}"]