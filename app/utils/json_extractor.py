import json
import re
from typing import Any, Dict


class LLMJsonParseError(RuntimeError):
    pass


def extract_json_object(text: str) -> Dict[str, Any]:
    """
    LLM 응답에서 JSON 객체만 최대한 안전하게 추출
    우선순위:
    1. ```json ... ``` 코드블록
    2. 가장 바깥 { ... } JSON 객체
    """

    # 1️⃣ ```json ... ``` 코드블록 우선
    codeblock_pattern = re.compile(
        r"```json\s*(\{.*?\})\s*```",
        re.DOTALL | re.IGNORECASE,
    )
    match = codeblock_pattern.search(text)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError as e:
            raise LLMJsonParseError("JSON code block found but invalid") from e

    # 2️⃣ fallback: 가장 바깥 JSON 객체 추출
    brace_pattern = re.compile(
        r"(\{.*\})",
        re.DOTALL,
    )
    match = brace_pattern.search(text)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError as e:
            raise LLMJsonParseError("Braced JSON found but invalid") from e

    # 3️⃣ 완전 실패
    raise LLMJsonParseError("No JSON object found in LLM response")
