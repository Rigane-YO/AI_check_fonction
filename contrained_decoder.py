
from enum import Enum

from src.token_trie import TokenTrie
from src.model_client import ModelClient
from src.models import FunctionDefinition


class ParseState(Enum):
    """Represent the current position in the JSON structure."""

    START = "start"
    NAME_KEY = "name_key"
    NAME_COLON = "name_colon"
    NAME_VALUE = "name_value"
    PARAMETERS_KEY = "parameters_key"
    PARAMETERS_value = "parameters_value"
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
        self._function_prefix: list[int] = []

        self._function_trie = self.build_function_trie()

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
        """Return token IDs produced by a piece of text."""

        return self._model.encode(text)

    def get_allowed_tokens(self) -> set[int]:
        """Return tokens allowed by the current parser state."""

        if self._state == ParseState.START:
            return set(self.get_token_ids("{"))

        if self._state == ParseState.NAME:
            return self.get_allowed_function_tokens()

        raise ValueError(
            f"No token rules defined for state: {self._state.value}"
        )

    def advance(self, token_id: int) -> None:
        """Update the parser state after consuming a token."""

        token = self._model.decode([token_id])

        if self._state == ParseState.START and token == "{":
            self._state = ParseState.NAME

        elif self._state == ParseState.NAME:
            self._function_prefix.append(token_id)

    def build_function_trie(self) -> TokenTrie:
        """Build a trie containing all available function names."""

        trie = TokenTrie()

        for function in self._functions:
            tokens = self._model.encode(function.name)
            trie.insert(tokens)

        return trie

    def get_allowed_function_tokens(self) -> set[int]:
        """Return valid next tokens for the current function-name prefix."""

        return self._function_trie.get_next_tokens(
            self._function_prefix
        )

    def generate_next_token(
        self,
        token_ids: list[int],
    ) -> int:
        """Generate the next token while respecting decoding constraints."""

        logits = self._model.get_logits(token_ids)

        allowed_tokens = self.get_allowed_tokens()

        return self.select_token(
            logits,
            allowed_tokens,
        )

def generate(
    self,
    prompt: str,
    max_tokens: int = 200,
) -> str:
    """Generate constrained output from a user prompt."""

    token_ids = self._model.encode(prompt)
    generated_tokens = []

    for _ in range(max_tokens):
        # 1. Generate the next token
        next_token = self.generate_next_token(token_ids)

        # 2. Add the token to both lists
        token_ids.append(next_token)
        generated_tokens.append(next_token)

        # 3. Update the parser state
        self.advance(next_token)

        # 4. Stop when generation is complete
        if self._state == ParseState.DONE:
            break

    return self._model.decode(generated_tokens)