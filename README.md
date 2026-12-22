# AI Portfolio

## Project Description

Four production-oriented AI tracks with explicit contracts and leakage tests: `src/pdm`, `src/rag`, `src/cv_qc`, and `src/sentiment`.

## Flowchart

```mermaid
flowchart LR
    S1[1. Initiation] --> S2[2. Planning]
    S2 --> S3[3. Execution]
    S3 --> S4[4. Monitoring]
    S4 --> S5[5. Delivery]
    S4 -. Drift .-> S2
```

## Repro

.venv/bin/pytest tests/ && .venv/bin/python evals/run_eval.py --track all --baseline-out evals/reports/baseline.json
