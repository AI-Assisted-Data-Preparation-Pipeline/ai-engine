from pydantic_settings import BaseSettings
from ai_engine.core.env import get_env

class Settings(BaseSettings):
    app_env: str = "dev"
    app_name: str = "ai-engine"
    log_level: str = "DEBUG"
    openai_api_key: str

    class Config:
        env_file = f".env.{get_env()}"

settings = Settings()
