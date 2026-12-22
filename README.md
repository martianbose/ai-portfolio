# AI Portfolio

## Elevator Pitch

> Most ML portfolios stop at notebook accuracy. This four-track AI engineering repository proves models can survive production with asset-grouped splits, permission-aware retrieval, camera-health gates, and point-in-time cutoffs verified by automated tests.

## Project Description

Four tracks with explicit contracts and reproducible evaluation gates: `src/pdm`, `src/rag`, `src/cv_qc`, and `src/sentiment`.

## Lifecycle Flowchart

![5-State AI Lifecycle](docs/lifecycle.svg)

```mermaid
flowchart LR
    S1["1. Initiation"] --> S2["2. Planning"] --> S3["3. Execution"] --> S4["4. Monitoring"] --> S5["5. Delivery"]
    S4 -. "Drift or Gate Fail" .-> S2
```

## Walkthrough

1. Check contracts and diagrams. 2. Run `.venv/bin/pytest tests/`. 3. Inspect `evals/reports/baseline.json`. 4. Drop real benchmarks into gitignored `evals/data/`.

## Tracks

### 1. Predictive Maintenance (`src/pdm`)
```mermaid
flowchart LR
    RAW["FD001 or Smoke"] --> GRP["Group Split + Cap 125"] --> WIN["Rolling Windows"] --> ENS["XGBoost or Bi-LSTM"] --> CHK{"RMSE <= 16.0?"}
    CHK -- "Yes" --> API["FastAPI Alerts"]
    CHK -- "No" --> WIN
```

### 2. Knowledge-Base RAG Agent (`src/rag`)
```mermaid
flowchart LR
    Q["Query + ACL"] --> AUTH["ACL Filter"] --> RR["Hybrid + Rerank"] --> EVID{"Evidence OK?"}
    EVID -- "No" --> ABSTAIN["Abstain + Log"]
    EVID -- "Yes" --> GATE{"Faithfulness >= 0.90?"}
    GATE -- "Yes" --> RESP["Cited Response"]
    GATE -- "No" --> RR
```

### 3. CV Quality Control (`src/cv_qc`)
```mermaid
flowchart LR
    CAM["Frame Capture"] --> PRE["OpenCV Pre-Flight"] --> Q{"Rig Healthy?"}
    Q -- "No" --> HOLD["Quarantine"]
    Q -- "Yes" --> ONNX["ONNX Runtime"] --> EVAL{"AUROC >= 0.97?"}
    EVAL -- "Yes" --> ROUTE["Accept or Reject"]
    EVAL -- "No" --> ONNX
```

### 4. Market Sentiment Analyzer (`src/sentiment`)
```mermaid
flowchart LR
    FEED["Raw Feed"] --> PIT["PIT Cutoff"] --> DEDUP["Deduplicate"] --> LEAK{"0 Leaks?"}
    LEAK -- "No" --> DROP["Block Snapshot"]
    LEAK -- "Yes" --> SCORE["FinBERT + Signal"] --> KPI{"Gate Pass?"}
    KPI -- "Yes" --> SERVE["FastAPI Feed"]
    KPI -- "No" --> SCORE
```

## Repro

```zsh
.venv/bin/pytest tests/ && .venv/bin/python evals/run_eval.py --track all --baseline-out evals/reports/baseline.json
```
