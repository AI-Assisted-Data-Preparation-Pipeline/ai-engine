# app/service/code_generate_service.py
from app.clients.openai_client import OpenAIClient
from app.prompts.loader import PromptRegistry
from app.utils.json_extractor import extract_json_object, LLMJsonParseError

def generate_code(
        file_names: list[str],
        user_input: str,
        ) -> dict[str, any] :
    client = OpenAIClient()

    input_text = f"""
{PromptRegistry.CODE_GENERATE}

=== INPUT FILES ===
{", ".join(file_names)}

=== USER REQUIREMENTS ===
{user_input}
"""
    
    response_text = client.response_text(input_text=input_text)

    try:
        result = extract_json_object(response_text)
    except LLMJsonParseError as e:
        raise RuntimeError(
            "LLM response could not be parsed as JSON"
        ) from e

    if "code" not in result or "explain" not in result:
        raise RuntimeError(
            f"Invalid JSON schema from LLM: keys={result.keys()}"
        )

    return result