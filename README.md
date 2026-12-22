# AI Portfolio: 4 End-to-End Production Architectures

Four production AI tracks structured around a **5-State Lifecycle** (*Initiation -> Planning -> Execution -> Monitoring -> Delivery*): Predictive Maintenance (`src/pdm`), Knowledge-Base RAG (`src/rag`), CV Quality Control (`src/cv_qc`), and Market Sentiment (`src/sentiment`).

## Lifecycle Flowchart

```mermaid
flowchart LR
    S1["1. Initiation"] --> S2["2. Planning"] --> S3["3. Execution"] --> S4["4. Monitoring"] --> S5["5. Delivery"]
    S4 -. "Drift / Gate Fail" .-> S2
```

## Contents

| Track | Contract / Focus | Gate |
| :--- | :--- | :--- |
| `src/pdm` | Asset-grouped splits & RUL | RMSE <= 16.0 cycles |
| `src/rag` | ACL filtering & citations | Faithfulness >= 0.90 |
| `src/cv_qc` | OpenCV preflight & anomaly score | AUROC >= 0.97 |
| `src/sentiment` | Point-in-time cutoffs & dedupe | 0 leakage failures |

## Repro

```zsh
.venv/bin/pytest tests/ && .venv/bin/python evals/run_eval.py --track all --baseline-out evals/reports/baseline.json
```
