from llm_sdk import Small_LLM_Model

class ModelCient:
    """Provide a simple interface to the language model."""
    def __init__(self, model_name:str = "Qwen/Qwen3-0.6B") -> None:
        self.model = Small_LLM_Model(model_name)