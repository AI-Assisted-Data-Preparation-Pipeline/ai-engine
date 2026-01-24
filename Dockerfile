FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*
COPY pyproject.toml /app/
RUN pip install --no-cache-dir poetry
RUN poetry install --no-root --no-interaction --no-ansi
COPY src/ai_engine /app/src/ai_engine
EXPOSE 8000
ENV PYTHONPATH=/app/src
CMD ["python", "-m", "uvicorn", "ai_engine.main:app", "--host", "0.0.0.0", "--port", "8000"]
