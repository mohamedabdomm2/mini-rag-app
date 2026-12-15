from .LLMEnums import LLMEnums
from .providers import OpenAIProvider, CoHereProvider

class LLMProviderFactory:

    def __init__(self, config: dict):
        self.config = config

    def create(self, provider: str):
        if provider == LLMEnums.OPENAI.value:
            return OpenAIProvider(
                api_key=self.config.get("OPENAI_API_KEY"),
                api_url=self.config.get("OPENAI_API_URL"),
                default_input_max_characters=self.config.get("DEFAULT_INPUT_MAX_CHARACTERS"),
                default_generation_max_output_tokens=self.config.get("DEFAULT_GENERATION_MAX_OUTPUT_TOKENS"),
                default_generation_temperature=self.config.get("DEFAULT_GENERATION_TEMPERATURE")                 
            )

        if provider == LLMEnums.COHERE.value:
            return CoHereProvider(
                api_key=self.config.get("COHERE_API_KEY"),
                api_url=self.config.get("COHERE_API_URL"),
                default_input_max_characters=self.config.get("DEFAULT_INPUT_MAX_CHARACTERS"),
                default_generation_max_output_tokens=self.config.get("DEFAULT_GENERATION_MAX_OUTPUT_TOKENS"),
                default_generation_temperature=self.config.get("DEFAULT_GENERATION_TEMPERATURE")                 
            )

        return None 