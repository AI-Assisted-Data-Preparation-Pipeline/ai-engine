FROM python:3.11-slim

WORKDIR /app

# 필수 OS 패키지 설치
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential curl git \
    && rm -rf /var/lib/apt/lists/*

# Poetry 설치
RUN curl -sSL https://install.python-poetry.org | python3 - --version 1.7.1
ENV PATH="/root/.local/bin:$PATH"

# 프로젝트 파일 먼저 복사 (pyproject.toml)
COPY pyproject.toml poetry.lock* /app/

# Poetry system-wide install
RUN poetry install --no-root --no-dev --no-interaction --no-ansi

# 소스 복사
COPY src/ai_engine /app/src/ai_engine

# PYTHONPATH 설정
ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "ai_engine.main:app", "--host", "0.0.0.0", "--port", "8000"]
