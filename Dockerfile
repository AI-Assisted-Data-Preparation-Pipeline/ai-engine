# 1. 베이스 이미지
FROM python:3.11-slim

# 2. 작업 디렉토리
WORKDIR /app

# 3. 필수 OS 패키지 설치
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 4. Poetry 설치
RUN curl -sSL https://install.python-poetry.org | python3 - \
    && ln -s /root/.local/bin/poetry /usr/local/bin/poetry

# 5. pyproject.toml + poetry.lock 먼저 복사 (캐시 활용)
COPY pyproject.toml poetry.lock* /app/

# 6. Poetry 설정: virtualenv 끄고 system site-packages에 설치
RUN poetry config virtualenvs.create false \
    && poetry install --no-root --no-dev --no-interaction --no-ansi

# 7. 소스코드 복사
COPY src/ai_engine /app/src/ai_engine

# 8. 모듈 검색 경로
ENV PYTHONPATH=/app/src

# 9. 포트
EXPOSE 8000

# 10. 실행
CMD ["python", "-m", "uvicorn", "ai_engine.main:app", "--host", "0.0.0.0", "--port", "8000"]
