from llm_sdk import Small_LLM_Model

class ModelCient:
    """Provide a simple interface to the language model."""
    def __init__(self, model_name:str = "Qwen/Qwen3-0.6B") -> None:
        self.model = Small_LLM_Model(model_name)
    def encode (self, text: str) -> list[int]:
        """Convert text into a sequence of token IDs."""
        return self._model.encode(text).tolist()[0]

    def decode(self, token_ids: list[int]) -> str :
        """Convert token IDs back into text."""
        return self._model.decode(token_ids)
    def get_logits(self, token_ids: list[int]) -> list[float]:
        """Get the model's scores for the next token."""
        return self._model.get_logits_from_input_ids(token_ids)