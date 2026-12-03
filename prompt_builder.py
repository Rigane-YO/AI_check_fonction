import json

from src.models import FunctionDefinition

def build_prompt(
        user_propmt:str,
        functions: list[FunctionDefinition],
)->str:
    """Build the instructions sent to the language model."""

    functions_data = [
        function.model_dump()
        for function in functions
    ]

    functions_json = json.dumps(
        functions_data,
        indent=2,
        ensure_ascii=False,
    )

    return f"""
You are a function-calling assistant.

Your task is to select the most appropriate function
and extract its arguments from the user's request.

Available functions:
{functions_json}

User request:
{user_propmt}

Return only a JSON object containing:
- "name": the selected function name.
- "parameters": the extracted arguments.

Do not execute the function.
Do not include explanations or additional text.
"""