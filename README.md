# AI Portfolio

## Project Description

Four production-oriented AI tracks built around explicit contracts, leakage-aware validation, and reproducible evaluation gates:

- **Predictive Maintenance (`src/pdm`):** Asset-grouped splits and RUL scoring (target RMSE <= 16.0 cycles).
- **Knowledge-Base RAG Agent (`src/rag`):** ACL-filtered retrieval and citation-grounded responses (target faithfulness >= 0.90).
- **CV Quality Control (`src/cv_qc`):** OpenCV pre-flight checks and anomaly scoring (target AUROC >= 0.97).
- **Market Sentiment Analyzer (`src/sentiment`):** Point-in-time cutoff filtering and deduplication with zero leakage failures.

## Flowchart

```mermaid
flowchart LR
    S1["1. Initiation"] --> S2["2. Planning"] --> S3["3. Execution"] --> S4["4. Monitoring"] --> S5["5. Delivery"]
    S4 -. "Drift / Gate Fail" .-> S2
```

## Contents

| Path | Purpose |
| :--- | :--- |
| `src/` | Track pipelines (`pdm`, `rag`, `cv_qc`, `sentiment`) |
| `evals/run_eval.py` | Offline gate runner writing `evals/reports/baseline.json` |
| `tests/` | Contract and leakage pytest suites |
| `.github/workflows/ci.yml` | Automated CI on `main` pushes and PRs |

## Repro

```zsh
.venv/bin/pytest tests/ && .venv/bin/python evals/run_eval.py --track all --baseline-out evals/reports/baseline.json
```
