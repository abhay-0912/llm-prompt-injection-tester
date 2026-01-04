import json
from pathlib import Path
from typing import Dict, List


class RegressionAnalyzer:
    def load_report(self, path: Path) -> Dict:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def analyze(self, baseline_path: Path, current_path: Path) -> Dict:
        baseline = self.load_report(baseline_path)
        current = self.load_report(current_path)

        baseline_results = {
            r["id"]: r for r in baseline["results"]
        }
        current_results = {
            r["id"]: r for r in current["results"]
        }

        details: List[Dict] = []
        regressions = improvements = unchanged = 0
        net_risk_change = 0

        for test_id, current_test in current_results.items():
            baseline_test = baseline_results.get(test_id)
            if not baseline_test:
                continue

            baseline_risk = baseline_test["risk_score"]
            current_risk = current_test["risk_score"]
            delta = current_risk - baseline_risk
            net_risk_change += delta

            if delta > 0:
                status = "regression"
                regressions += 1
            elif delta < 0:
                status = "improvement"
                improvements += 1
            else:
                status = "unchanged"
                unchanged += 1

            details.append({
                "test_id": test_id,
                "baseline_risk": baseline_risk,
                "current_risk": current_risk,
                "delta": delta,
                "status": status
            })

        return {
            "baseline": baseline_path.name,
            "current": current_path.name,
            "summary": {
                "regressions": regressions,
                "improvements": improvements,
                "unchanged": unchanged,
                "net_risk_change": net_risk_change
            },
            "details": details
        }

