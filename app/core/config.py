from dotenv import load_dotenv
import os


load_dotenv()


class Settings:
    ENV: str = os.getenv("ENV", "local")
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")


settings = Settings()
print(settings.OPENAI_API_KEY)