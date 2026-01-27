# app/service/code_generate_service.py
from app.clients.openai_client import OpenAIClient
from app.prompts.loader import PromptRegistry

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
    
    json_schema = {
        "type": "object",
        "properties": {
            "code": {
                "type": "string",
                "description": "Executable Python code as a single string"
            },
            "explain": {
                "type": "string",
                "description": "Explanation of how the files were processed and outputs generated"
            }
        },
        "required": ["code", "explain"],
        "additionalProperties": False
    }
    
    return client.response_json(input_text, json_schema)