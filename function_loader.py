import json
from pathlib import Path
from src.models import FunctionDefinition

def load_functions(path: Path) -> list[FunctionDefinition]:
    """Load and validate funcion definitions from a JSON file."""

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise RuntimeError(f"Cannot read file '{path}': {error}") from error
    if not isinstance(data, list):
        raise ValueError("The JSON file mist contain a list of functions.")

    try:
        return [
            FunctionDefinition.model_validate(item)
            for item in data
        ]
    except ValueError as error:
        raise ValueError(f"Invalid function definition: {error}") from error
    
