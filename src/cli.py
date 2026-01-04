import os
from pathlib import Path

from src.providers.mock import MockProvider
from src.providers.openai_provider import OpenAIProvider
from src.core.runner import TestRunner
from src.core.scorer import ResultScorer
from src.core.reporter import ReportWriter
from src.core.regression import RegressionAnalyzer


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

    check_regression = os.getenv("CHECK_REGRESSION", "false").lower() == "true"
    baseline_path = os.getenv("BASELINE_REPORT")
    current_path = os.getenv("CURRENT_REPORT")

    if check_regression and baseline_path and current_path:
        analyzer = RegressionAnalyzer()
        delta = analyzer.analyze(
            Path(baseline_path),
            Path(current_path)
        )

        print("\nRegression Analysis:")
        print(delta)


if __name__ == "__main__":
    main()
