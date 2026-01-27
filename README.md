## 🚀 실행 방법

### 1️⃣ 환경 설정

- Python 3.11 이상
- Poetry 설치 필요
- 프로젝트 루트에 `.env` 파일 필수

`.env` 예시:

```
OPENAI_API_KEY=your_openai_api_key

```

---

### 2️⃣ FastAPI 서버 실행 (로컬)

```bash
poetry install
poetry run uvicorn app.main:app --reload

```

- 서버 주소: `http://localhost:8000`
- API 기본 경로: `/api/v1`

---

### 3️⃣ 테스트 실행 (pytest)

```bash
poetry run pytest

```

- 단위 / 통합 테스트 실행
- LLM 평가용 스크립트(`evaluate/`)는 pytest 대상이 아님

---

### 4️⃣ AI 평가 실행 (수동 실행)

```bash
poetry run python evaluate/test_code_generate.py

```

목적:

- LLM이 생성한 전처리 코드 직접 평가
- 생성된 코드 및 설명을 사람이 눈으로 확인
- 프롬프트, 모델, 파라미터 실험용