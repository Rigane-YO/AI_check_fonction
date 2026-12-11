from enum import Enum
from src.models_client import ModelCient

class ContrainedDecoder:
    """Generate text while restricting the """
    def __init__(self, model: ModelCient) -> None:
        self._model = model
        self._state = ParseState.START
    
    def select_token(
        self,
        logits:list[float],
        allowed_tokens: set[int],
    ) -> int :
        """select the highest-scoring token among the allowed tokens."""
        if not allowed_tokens:
            raise ValueError("No tokens are allowed.")
        return max(
            allowed_tokens,
            key=lambda token_id: logits[token_id],
        )

    def get_token_ids(self, text: str) -> set[int]:
        """Returns the token IDS produces by a piece of text"""
        tokens_ids = self._model.encode(text)
        return set(tokens_ids)

    def get_allowed_tokens(self) ->set[int]:
        """Return the tokens allowd by the current parser state"""
        if self._state == ParseState.START:
            return self.get_token_ids("{")
        raise ValueError(
            f"No token rules defined for state: {self._state.value}"
        )

class ParseState(Enum):
    """Represent the current position in the json structure."""
    START = "start"
    NAME = "name"
    PARAMETERS = "parameters"
    Done = "done"

