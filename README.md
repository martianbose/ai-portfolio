# AI Portfolio

## Project Description

Four production-oriented AI tracks built around explicit contracts, leakage-aware validation, and reproducible evaluation gates:

- **Predictive Maintenance (`src/pdm`):** Asset-grouped splits and RUL scoring (target RMSE <= 16.0 cycles; smoke baseline: 2.819 cycles).
- **Knowledge-Base RAG Agent (`src/rag`):** ACL-filtered retrieval and citation-grounded responses (target faithfulness >= 0.90; smoke baseline: 1.0).
- **CV Quality Control (`src/cv_qc`):** OpenCV pre-flight checks and anomaly scoring (target AUROC >= 0.97; smoke baseline: 0.005).
- **Market Sentiment Analyzer (`src/sentiment`):** Point-in-time cutoff filtering and deduplication (0 leakage failures; smoke baseline: 3 -> 1 deduped).

## Flowchart

```mermaid
flowchart LR
    S1["1. Initiation"] --> S2["2. Planning"] --> S3["3. Execution"] --> S4["4. Monitoring"] --> S5["5. Delivery"]
    S4 -. "Drift / Gate Fail" .-> S2
```

## Datasets

| Track | Benchmark | Local Path (Gitignored) | Active Baseline |
| :--- | :--- | :--- | :--- |
| `pdm` | NASA C-MAPSS FD001 | `evals/data/cmapss/train_FD001.txt` | `synthetic_cmapss_smoke` |
| `rag` | 500-query golden Q&A + SOPs | `evals/data/rag/golden_500.jsonl` | `smoke_sop_corpus` |
| `cv` | MVTec AD (surface subset) | `evals/data/mvtec_ad/` | `synthetic_surface_smoke` |
| `sentiment` | Financial PhraseBank + PIT feeds | `evals/data/sentiment/financial_phrasebank.csv` | `synthetic_pit_smoke` |

## Repro

```zsh
.venv/bin/pytest tests/ && .venv/bin/python evals/run_eval.py --track all --baseline-out evals/reports/baseline.json
```
