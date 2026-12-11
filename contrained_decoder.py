
from enum import Enum

from src.model_client import ModelClient
from src.models import FunctionDefinition


class ParseState(Enum):
    """Represent the current position in the JSON structure."""

    START = "start"
    NAME = "name"
    PARAMETERS = "parameters"
    DONE = "done"


class ConstrainedDecoder:
    """Generate text while restricting the allowed next tokens."""

    def __init__(
        self,
        model: ModelClient,
        functions: list[FunctionDefinition],
    ) -> None:
        self._model = model
        self._functions = functions
        self._state = ParseState.START

    def select_token(
        self,
        logits: list[float],
        allowed_tokens: set[int],
    ) -> int:
        """Select the highest-scoring token among allowed tokens."""

        if not allowed_tokens:
            raise ValueError("No tokens are allowed.")

        return max(
            allowed_tokens,
            key=lambda token_id: logits[token_id],
        )

    def get_token_ids(self, text: str) -> list[int]:
        """Return the ordered token IDs produced by a piece of text."""

        return self._model.encode(text)

    def get_allowed_tokens(self) -> set[int]:
        """Return tokens allowed by the current parser state."""

        if self._state == ParseState.START:
            return set(self.get_token_ids("{"))

        raise ValueError(
            f"No token rules defined for state: {self._state.value}"
        )

    def advance(self, token_id: int) -> None:
        """Update the parser state after consuming a token."""

        token = self._model.decode([token_id])

        if self._state == ParseState.START and token == "{":
            self._state = ParseState.NAME
