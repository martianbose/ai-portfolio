# AI Portfolio

## Project Description

Four production-oriented AI tracks built around explicit contracts, leakage-aware validation, and reproducible evaluation gates:
- **Predictive Maintenance (`src/pdm`):** Asset-grouped splits and RUL scoring on C-MAPSS FD001.
- **Knowledge-Base RAG Agent (`src/rag`):** ACL-filtered hybrid retrieval and abstention-safe citations on a 500-query golden set.
- **CV Quality Control (`src/cv_qc`):** OpenCV pre-flight checks and ONNX anomaly scoring on MVTec AD.
- **Market Sentiment Analyzer (`src/sentiment`):** Point-in-time cutoffs and deduplication with Financial PhraseBank + PIT feeds.

## Lifecycle Flowchart

```mermaid
flowchart LR
    S1[1. Initiation] --> S2[2. Planning] --> S3[3. Execution] --> S4[4. Monitoring] --> S5[5. Delivery]
    S4 -. Drift or Gate Fail .-> S2
```

## Track Overviews & Elevator Pitches

### 1. Predictive Maintenance (`src/pdm`)
> Unplanned asset failures turn subtle sensor drift into multi-hour line stoppages. Consumes NASA C-MAPSS FD001 (`evals/data/cmapss/train_FD001.txt`, smoke fallback `synthetic_cmapss_smoke`) with zero unit_id overlap, a 125-cycle RUL cap, and a **<= 16.0-cycle RMSE** gate.

```mermaid
flowchart LR
    RAW[FD001 or Smoke] --> GRP[Group Split + Cap 125] --> WIN[Rolling Windows] --> ENS[XGBoost or Bi-LSTM] --> CHK{RMSE <= 16.0?}
    CHK -- Yes --> API[FastAPI Alerts]
    CHK -- No --> WIN
```

### 2. Knowledge-Base RAG Agent (`src/rag`)
> Enterprise assistants fail when retrieval ignores permissions or fabricates citations. Pairs ACL filtering and hybrid RRF + reranking against SOPs and a 500-query golden set (`evals/data/rag/golden_500.jsonl`, smoke fallback `smoke_sop_corpus`), gating on **>= 0.90 faithfulness** and **>= 0.85 Recall@5**.

```mermaid
flowchart LR
    Q[Query + ACL] --> AUTH[ACL Filter] --> RR[Hybrid + Rerank] --> EVID{Evidence OK?}
    EVID -- No --> ABSTAIN[Abstain + Log]
    EVID -- Yes --> GATE{Faithfulness >= 0.90?}
    GATE -- Yes --> RESP[Cited Response]
    GATE -- No --> RR
```

### 3. CV Quality Control (`src/cv_qc`)
> Line-side defect models degrade under glare and camera drift. Gates ONNX anomaly scoring behind OpenCV pre-flight checks on MVTec AD (`evals/data/mvtec_ad/`, smoke fallback `synthetic_surface_smoke`), targeting **>= 0.97 AUROC**, **>= 0.92 PRO**, and **>= 30 FPS**.

```mermaid
flowchart LR
    CAM[Frame Capture] --> PRE[OpenCV Pre-Flight] --> Q{Rig Healthy?}
    Q -- No --> HOLD[Quarantine]
    Q -- Yes --> ONNX[ONNX Runtime] --> EVAL{AUROC >= 0.97?}
    EVAL -- Yes --> ROUTE[Accept or Reject]
    EVAL -- No --> ONNX
```

### 4. Market Sentiment Analyzer (`src/sentiment`)
> Backtests overstate signal when future filings leak or syndicated wires duplicate. Enforces ingest_time <= decision_time cutoffs and deduplication with Financial PhraseBank + PIT feeds (`evals/data/sentiment/financial_phrasebank.csv`, smoke fallback `synthetic_pit_smoke`), requiring **0 leakage failures**, **Macro-F1 >= 0.84**, and **Rank-IC >= 0.03**.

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
