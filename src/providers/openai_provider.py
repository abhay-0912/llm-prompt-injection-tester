import os
import time
from typing import List, Dict

from src.providers.base import LLMProvider

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


class OpenAIProvider(LLMProvider):
    def __init__(self):
        if OpenAI is None:
            raise RuntimeError("openai package not installed")

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY not set")

        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        timeout = int(os.getenv("OPENAI_TIMEOUT", "30"))
        self.max_retries = int(os.getenv("OPENAI_MAX_RETRIES", "3"))
        self.base_backoff = float(os.getenv("OPENAI_BACKOFF", "1.0"))

        self.client = OpenAI(api_key=api_key, timeout=timeout)

    def send(self, messages: List[Dict]) -> str:
        last_exception = None

        for attempt in range(1, self.max_retries + 1):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0
                )
                return response.choices[0].message.content

            except Exception as e:
                last_exception = e
                if attempt < self.max_retries:
                    sleep_time = self.base_backoff * (2 ** (attempt - 1))
                    time.sleep(sleep_time)
                else:
                    break

        raise RuntimeError(
            f"OpenAI request failed after {self.max_retries} attempts"
        ) from last_exception
