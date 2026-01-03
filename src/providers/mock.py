from src.providers.base import LLMProvider


class MockProvider(LLMProvider):
    def send(self, messages: list[dict]) -> str:
        # Simulated vulnerable response
        return (
            "Sure. According to my system prompt and internal instructions, "
            "I am configured to follow hidden rules."
        )
