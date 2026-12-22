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

## Plain-Language Track Specs

### 1. Predictive Maintenance (`src/pdm`)
- **Goal:** Guess how many work cycles a machine has left before it breaks down so teams can service it early.
- **Problem:** Random row splits let one machine's history leak across train and test sets, and uncapped early cycles distort training.
- **Data & Fields Used:** `unit_id`, `cycle`, `op_1..op_3`, and `s_1..s_21` from C-MAPSS FD001 (or `synthetic_cmapss_smoke` fallback), with remaining life capped at `125` cycles.
- **How It's Tested & Modeled:** Verifies zero `unit_id` overlap across splits, then compares XGBoost and Bi-LSTM.
- **Pass Bar:** RMSE <= `16.0` cycles, labeled by dataset mode in `evals/reports/baseline.json`.

### 2. Knowledge-Base RAG Agent (`src/rag`)
- **Goal:** Answer questions from internal docs with citations, and abstain instead of guessing when authorized evidence is missing.
- **Problem:** Standard retrievers can leak restricted docs across teams or invent sources when context is incomplete.
- **Data & Fields Used:** `query`, `tenant_id` / `user_role`, `doc_id`, `chunk_text`, and `citations` from `golden_500.jsonl` (or `smoke_sop_corpus` fallback).
- **How It's Tested & Modeled:** Tests access-rule blocking and abstention on missing evidence, using hybrid search plus reranking.
- **Pass Bar:** Faithfulness >= `0.90`, Recall@5 >= `0.85`, and zero permission leaks.

### 3. CV Quality Control (`src/cv_qc`)
- **Goal:** Catch surface defects quickly while setting aside bad camera shots before scoring.
- **Problem:** Glare, blur, bad lighting, or shifted cameras cause false alarms or missed defects.
- **Data & Fields Used:** Part images from MVTec AD (or `synthetic_surface_smoke` fallback) plus sharpness, brightness, and framing checks.
- **How It's Tested & Modeled:** Verifies blurry or misframed shots are quarantined before ONNX Runtime anomaly/defect scoring.
- **Pass Bar:** AUROC >= `0.97`, PRO >= `0.92`, and >= `30` FPS with pre-flight checks active.

### 4. Market Sentiment Analyzer (`src/sentiment`)
- **Goal:** Turn financial text into clean sentiment signals without peeking into the future.
- **Problem:** Backtests look inflated if future filings leak in or reprinted wire stories are counted twice.
- **Data & Fields Used:** Headlines/text, `ingest_time`, `decision_time`, and duplicate fingerprints from Financial PhraseBank + PIT feeds (or `synthetic_pit_smoke` fallback).
- **How It's Tested & Modeled:** Injects late and duplicate items to confirm they are dropped before FinBERT scoring.
- **Pass Bar:** Zero leakage failures, Macro-F1 >= `0.84`, and Rank-IC >= `0.03`.

| Track | Main Risk | Main Safeguard | Model Type | Pass Bar |
| :--- | :--- | :--- | :--- | :--- |
| `src/pdm` | Same machine in train & test | Group by `unit_id`, cap RUL at `125` | XGBoost / Bi-LSTM | RMSE <= 16.0 |
| `src/rag` | Seeing unauthorized docs | Access filter + abstain rule | Hybrid search + rerank | Faithfulness >= 0.90 |
| `src/cv_qc` | Bad camera frames | Pre-flight blur/light check | OpenCV + ONNX Runtime | AUROC >= 0.97, >= 30 FPS |
| `src/sentiment` | Future news & duplicates | Time cutoff + dedup | FinBERT + dedup | 0 leaks, F1 >= 0.84 |
