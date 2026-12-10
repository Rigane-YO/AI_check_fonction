from typing import Any

from pydantic import BaseModel

class TypeDefinition(BaseModel):
    type: str

class FunctionDefinition(BaseModel):
    name:str
    description: str
    parameters: dict[str, TypeDefinition]
    returns: TypeDefinition

class FunctionCalResult(BaseModel):
    """Represent the result of a function-calling request."""

    prompt:str
    name:str
    parameters: dict[str, Any]