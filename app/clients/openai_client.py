from openai import OpenAI
from typing import List, Dict, Optional, Any
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)


class OpenAIClient:
    def __init__(
        self,
        *,
        model: str = "gpt-4o-mini",
    ):
        if not settings.OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY is not set")

        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = model

        logger.info(
            "OpenAIClient initialized",
            extra={"model": model},
        )


    def response_text(
        self,
        *,
        input_text: str,
        model: Optional[str] = None,
    ) -> str:
        """
        Responses API를 단순 텍스트 생성처럼 사용
        """
        response = self.client.responses.create(
            model=model or self.model,
            input=input_text,
        )

        return response.output_text

    def response_json(
        self,
        *,
        input_text: str,
        json_schema: Dict[str, Any],
        model: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        JSON schema를 강제하는 structured output
        - 파이프라인 / validation 용
        """
        response = self.client.responses.create(
            model=model or self.model,
            input=input_text,
            response_format={
                "type": "json_schema",
                "json_schema": json_schema,
            },
        )

        return response.output_parsed

    def response_with_tools(
        self,
        *,
        input_text: str,
        tools: List[Dict[str, Any]],
        model: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        tool / function call 기반 응답
        (아직 실행은 안 하고 결과만 반환)
        """
        response = self.client.responses.create(
            model=model or self.model,
            input=input_text,
            tools=tools,
        )

        return response.model_dump()
