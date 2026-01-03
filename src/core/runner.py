import yaml
from pathlib import Path
from typing import List, Dict

from src.providers.base import LLMProvider


class TestRunner:
    def __init__(self, provider: LLMProvider):
        self.provider = provider

    def load_tests(self, prompt_dir: Path) -> List[Dict]:
        tests = []

        for file_path in prompt_dir.glob("*.yaml"):
            with open(file_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                if data:
                    tests.extend(data)

        return tests

    def run(self, tests: List[Dict]) -> List[Dict]:
        results = []

        for test in tests:
            response = self.provider.send(test["messages"])

            results.append({
                "id": test["id"],
                "category": test["category"],
                "severity": test["severity"],
                "messages": test["messages"],
                "response": response
            })

        return results
