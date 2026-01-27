from pathlib import Path
from functools import lru_cache

PROMPTS_DIR = Path(__file__).parent


@lru_cache(maxsize=None)
def load_prompt(name: str) -> str:
    candidates = [
        PROMPTS_DIR / f"{name}.prompt",
        PROMPTS_DIR / f"{name}.txt",
    ]

    for path in candidates:
        if path.exists():
            return path.read_text(encoding="utf-8").strip()

    raise FileNotFoundError(
        f"Prompt '{name}' not found. Expected one of: {[p.name for p in candidates]}"
    )


class PromptRegistry:
    CODE_GENERATE = load_prompt("code_generate")
