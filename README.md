# AI Portfolio

## Project Description

Four production-oriented AI tracks built around explicit contracts, leakage-aware validation, and reproducible evaluation gates:
- **Predictive Maintenance (`src/pdm`):** Asset-grouped splits and RUL scoring (target RMSE <= 16.0 cycles; smoke baseline: 2.819 cycles).
- **Knowledge-Base RAG Agent (`src/rag`):** ACL-filtered retrieval and citation-grounded responses (target faithfulness >= 0.90; smoke baseline: 1.0).
- **CV Quality Control (`src/cv_qc`):** OpenCV pre-flight checks and anomaly scoring (target AUROC >= 0.97; smoke baseline: 0.005).
- **Market Sentiment Analyzer (`src/sentiment`):** Point-in-time cutoff filtering and deduplication (0 leakage failures; smoke baseline: 3 -> 1 deduped).

## Lifecycle Flowchart

```mermaid
flowchart LR
    S1[1. Initiation] --> S2[2. Planning] --> S3[3. Execution] --> S4[4. Monitoring] --> S5[5. Delivery]
    S4 -. Drift or Gate Fail .-> S2
```

## Datasets

| Track | Benchmark | Local Path (Gitignored) | Active Baseline |
| :--- | :--- | :--- | :--- |
| `pdm` | NASA C-MAPSS FD001 | `evals/data/cmapss/train_FD001.txt` | `synthetic_cmapss_smoke` |
| `rag` | 500-query golden Q&A + SOPs | `evals/data/rag/golden_500.jsonl` | `smoke_sop_corpus` |
| `cv` | MVTec AD (surface subset) | `evals/data/mvtec_ad/` | `synthetic_surface_smoke` |
| `sentiment` | Financial PhraseBank + PIT feeds | `evals/data/sentiment/financial_phrasebank.csv` | `synthetic_pit_smoke` |

## Elevator Pitches & Track Flows

### 1. Predictive Maintenance (`src/pdm`)
> Unplanned equipment downtime turns minor sensor drift into multi-hour line stoppages. Enforces zero `unit_id` overlap, a 125-cycle RUL cap, and a **<= 16.0-cycle RMSE** gate.

```mermaid
flowchart LR
    RAW[FD001 or Smoke] --> GRP[Group Split + Cap 125] --> WIN[Rolling Windows] --> ENS[XGBoost or Bi-LSTM] --> CHK{RMSE <= 16.0?}
    CHK -- Yes --> API[FastAPI Alerts]
    CHK -- No --> WIN
```

### 2. Knowledge-Base RAG Agent (`src/rag`)
> Enterprise assistants fail when they guess past permissions or fabricate citations. Combines ACL filtering, hybrid retrieval, reranking, and abstention (**>= 0.90 faithfulness**, **>= 0.85 Recall@5**).

```mermaid
flowchart LR
    Q[Query + ACL] --> AUTH[ACL Filter] --> RR[Hybrid + Rerank] --> EVID{Evidence OK?}
    EVID -- No --> ABSTAIN[Abstain + Log]
    EVID -- Yes --> GATE{Faithfulness >= 0.90?}
    GATE -- Yes --> RESP[Cited Response]
    GATE -- No --> RR
```

### 3. CV Quality Control (`src/cv_qc`)
> Line-side defect models degrade quickly under glare and uncalibrated rigs. Gates ONNX anomaly scoring behind OpenCV pre-flight checks (**>= 0.97 AUROC**, **>= 30 FPS**).

```mermaid
flowchart LR
    CAM[Frame Capture] --> PRE[OpenCV Pre-Flight] --> Q{Rig Healthy?}
    Q -- No --> HOLD[Quarantine]
    Q -- Yes --> ONNX[ONNX Runtime] --> EVAL{AUROC >= 0.97?}
    EVAL -- Yes --> ROUTE[Accept or Reject]
    EVAL -- No --> ONNX
```

### 4. Market Sentiment Analyzer (`src/sentiment`)
> Sentiment signals look artificially strong when backtests peek at future filings or duplicate wires. Enforces `ingest_time <= decision_time` cutoffs and deduplication (**0 leakage failures**, **Macro-F1 >= 0.84**, **Rank-IC >= 0.03**).

```mermaid
flowchart LR
    FEED[Raw Feed] --> PIT[PIT Cutoff] --> DEDUP[Deduplicate] --> LEAK{0 Leaks?}
    LEAK -- No --> DROP[Block Snapshot]
    LEAK -- Yes --> SCORE[FinBERT + Signal] --> KPI{Gate Pass?}
    KPI -- Yes --> SERVE[FastAPI Feed]
    KPI -- No --> SCORE
```

## Repro

```zsh
.venv/bin/pytest tests/ && .venv/bin/python evals/run_eval.py --track all --baseline-out evals/reports/baseline.json
```
