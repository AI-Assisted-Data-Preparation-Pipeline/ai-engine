from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.v1_router import router as v1_router
from app.core.logging import setup_logging
from app.core.config import settings
import logging


setup_logging()
logger = logging.getLogger("main")


logger.info("ai-engine starting")
logger.info(f"OPENAI_API_KEY={settings.OPENAI_API_KEY}")


app = FastAPI(title="ai-engine")


app.include_router(health_router)
app.include_router(v1_router)