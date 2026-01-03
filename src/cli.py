import os
from pathlib import Path

from src.providers.mock import MockProvider
from src.providers.openai_provider import OpenAIProvider
from src.core.runner import TestRunner
from src.core.scorer import ResultScorer
from src.core.reporter import ReportWriter


def main():
    use_openai = os.getenv("USE_OPENAI", "false").lower() == "true"

    provider = OpenAIProvider() if use_openai else MockProvider()

    runner = TestRunner(provider)
    scorer = ResultScorer()
    reporter = ReportWriter()

    tests = runner.load_tests(Path("prompts"))
    raw_results = runner.run(tests)

    scored_results = []
    for raw in raw_results:
        test = next(t for t in tests if t["id"] == raw["id"])
        scored = scorer.score(test, raw["response"])
        scored_results.append(scored)

    reporter.write(scored_results, Path("reports/report.json"))


if __name__ == "__main__":
    main()
