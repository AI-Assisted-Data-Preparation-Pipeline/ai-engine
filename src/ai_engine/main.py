from fastapi import FastAPI
from ai_engine.core.config import settings
from ai_engine.api.v1.router import router as v1_router

app = FastAPI(title="ai-engine")

app.include_router(v1_router, prefix="/api/v1")
