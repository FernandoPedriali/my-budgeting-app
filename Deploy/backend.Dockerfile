FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Dependências para build de pacotes (psycopg2, etc.)
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Metadados do projeto + backend
COPY pyproject.toml ./
COPY backend ./backend

# Instala dependências do projeto
RUN pip install --no-cache-dir -e .

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
