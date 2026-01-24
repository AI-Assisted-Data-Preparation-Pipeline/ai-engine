from fastapi import APIRouter
from ai_engine.core.config import settings

router = APIRouter()

@router.get("/")
def health_check():
    return {
        "status": "ok",
        "service": settings.app_name
    }
