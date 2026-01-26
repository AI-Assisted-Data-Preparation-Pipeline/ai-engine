FROM python:3.11-slim

RUN apt-get update \
 && apt-get install -y curl \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app


COPY pyproject.toml poetry.lock ./
RUN pip install poetry \
&& poetry config virtualenvs.create false \
&& poetry install --only main --no-interaction


COPY app ./app


CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]