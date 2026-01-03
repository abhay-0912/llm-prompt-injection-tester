from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    def send(self, messages: list[dict]) -> str:
        """
        Sends messages to an LLM and returns the raw text response.
        """
        pass
