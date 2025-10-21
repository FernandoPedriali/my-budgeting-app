FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install system dependencies required for building wheels (and optional postgres client)
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy project metadata and source before installing
COPY pyproject.toml ./
COPY backend ./backend

# Install Python dependencies
RUN pip install --no-cache-dir -e .

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
