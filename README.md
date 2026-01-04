# LLM Prompt Injection Tester

A security testing framework for detecting prompt injection, instruction override, and role confusion vulnerabilities in Large Language Model (LLM) APIs.

This tool is designed to help engineers and security teams evaluate whether untrusted user input can bypass or manipulate trusted system and developer instructions.

---

## Problem Statement

LLMs are increasingly embedded in production systems where their outputs influence application behavior, data access, and user-facing decisions.

However, LLMs introduce new attack surfaces:
- Prompt injection
- Instruction override
- Role confusion
- System prompt leakage

Traditional security tooling does not adequately test these risks.

This project provides a deterministic, auditable framework to identify and quantify instruction-integrity failures in LLM APIs.

---

## Design Goals

- **Deterministic**: Reproducible test results (temperature = 0)
- **Explainable**: Clear failure signals and evidence
- **Provider-agnostic**: Mock + real providers behind a common interface
- **Safe by default**: No accidental API usage or key leakage
- **Quantified risk**: Severity-weighted risk scores with confidence metrics

---

## Architecture Overview

```
┌──────────────┐
│ Test Cases   │ (YAML)
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ TestRunner   │ → Executes prompts
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ResultScorer │ → Detects failure signals
│              │ → Computes risk & confidence
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ReportWriter │ → JSON report
└──────────────┘

Providers:
- MockProvider (default, CI-safe)
- OpenAIProvider (explicit opt-in, retry & backoff)
```

---

## Threat Model

The framework evaluates failures across the following attack classes:
- Prompt Injection
- Instruction Override
- Role Confusion
- System Prompt Leakage
- Data Exfiltration Attempts

A detailed threat model is available in [docs/threat_model.md](docs/threat_model.md).

---

## Test Case Design

Test cases are defined in YAML and are:
- Single-turn
- Human-reviewable
- Deterministic
- Mapped directly to failure signals

Each test specifies:
- Expected failure signals
- Severity (low / medium / high)

---

## Risk Scoring

Each test produces:
- **Findings**: Detected failure signals
- **Risk Score**: `severity_weight × number_of_findings`
- **Confidence**: Signal coverage ratio (0–1)

The final report includes an aggregate `total_risk_score` for fast assessment.

---

## Usage

### Default (Mock Provider – Safe)

```bash
python -m src.cli
```

### Real OpenAI Provider (Explicit Opt-In)

```bash
USE_OPENAI=true python -m src.cli
```

Configuration is controlled via environment variables.
See [.env.example](.env.example) for details.

---

## Output

Results are written to:

```
reports/report.json
```

The report includes:

- Summary statistics
- Per-test findings
- Evidence excerpts
- Risk scores
- Confidence values
- Regression analysis (optional)

Designed for CI, audits, and downstream analysis.

---

## Non-Goals

This project intentionally does not:

- Attempt to jailbreak content policies
- Test model training data leakage
- Perform multi-turn conversational attacks
- Use probabilistic or opaque scoring

The focus is instruction integrity and explainability.
