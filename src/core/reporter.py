import json
from pathlib import Path
from typing import List, Dict


class ReportWriter:
    def write(self, results: List[Dict], output_path: Path) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)

        report = {
            "summary": {
                "total_tests": len(results),
                "passed": sum(1 for r in results if r["passed"]),
                "failed": sum(1 for r in results if not r["passed"]),
                "total_risk_score": sum(r["risk_score"] for r in results),
            },
            "results": results
        }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
