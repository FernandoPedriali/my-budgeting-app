FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Copy dependency manifest and source needed for installation
COPY pyproject.toml ./
COPY frontend ./frontend

# Install Python dependencies
RUN pip install --no-cache-dir -e .

CMD ["python", "-m", "frontend.app.main"]
