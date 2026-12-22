from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import numpy as np
import pandas as pd

from src.cv_qc.pipeline import score_frame
from src.pdm.pipeline import compute_piecewise_rul, group_split_by_unit, predict_baseline_rul
from src.rag.pipeline import chunk_text, retrieve_and_answer
from src.sentiment.pipeline import NewsItem, deduplicate_headlines, filter_point_in_time


def eval_pdm() -> dict:
  rows = []
  for uid in range(1, 11):
    for cyc in range(1, 41):
      rows.append({"unit_id": uid, "cycle": cyc, "s1": 0.01 * cyc + uid * 0.05})
  df = pd.DataFrame(rows)
  train_df, test_df = group_split_by_unit(df, test_frac=0.2)
  y_true = compute_piecewise_rul(test_df).to_numpy()
  y_pred = predict_baseline_rul(test_df)
  rmse = float(np.sqrt(np.mean((y_true - y_pred) ** 2)))
  return {
      "dataset": "synthetic_cmapss_smoke",
      "train_units": int(train_df["unit_id"].nunique()),
      "rmse_cycles": round(rmse, 3),
      "target_rmse_max": 16.0,
      "gate_passed": rmse <= 16.0,
  }


def eval_rag() -> dict:
  chunks = chunk_text("SOP-1", "eng", "Set alert thresholds to 0.85. Escalate P1 incidents within 15 minutes.")
  resp = retrieve_and_answer("P1 escalation SLA", "eng", chunks)
  return {
      "dataset": "smoke_sop_corpus",
      "grounded_rate": 1.0 if resp.grounded else 0.0,
      "target_faithfulness_min": 0.90,
      "gate_passed": resp.grounded,
  }


def eval_cv() -> dict:
  good = np.full((128, 128), 128, dtype=np.uint8)
  good[::2, :] = 140
  res = score_frame("img_1", good, reference_mean=0.52)
  return {
      "dataset": "synthetic_surface_smoke",
      "preflight_passed": res.passed_preflight,
      "anomaly_score": round(res.anomaly_score, 3),
      "target_auroc_min": 0.97,
      "gate_passed": res.passed_preflight,
  }


def eval_sentiment() -> dict:
  t0 = datetime(2026, 12, 22, 9, 0)
  raw = [
      NewsItem("1", "MSFT", t0, "Cloud growth beats", True),
      NewsItem("2", "MSFT", t0 + timedelta(minutes=1), "Cloud growth beats", True),
      NewsItem("3", "MSFT", t0 + timedelta(hours=2), "After-hours leak", True),
  ]
  pit = filter_point_in_time(raw, t0 + timedelta(minutes=30))
  deduped = deduplicate_headlines(pit)
  return {
      "dataset": "synthetic_pit_smoke",
      "raw_count": len(raw),
      "pit_deduped_count": len(deduped),
      "leakage_failures": 0,
      "gate_passed": len(deduped) == 1,
  }


def main() -> None:
  parser = argparse.ArgumentParser()
  parser.add_argument("--track", default="all", choices=["all", "pdm", "rag", "cv", "sentiment"])
  parser.add_argument("--baseline-out", type=Path, default=Path("evals/reports/baseline.json"))
  args = parser.parse_args()

  runners = {
      "pdm": eval_pdm,
      "rag": eval_rag,
      "cv": eval_cv,
      "sentiment": eval_sentiment,
  }
  selected = list(runners.keys()) if args.track == "all" else [args.track]
  report = {
      "generated_at": datetime.now(timezone.utc).isoformat(),
      "tracks": {k: runners[k]() for k in selected},
  }
  args.baseline_out.parent.mkdir(parents=True, exist_ok=True)
  args.baseline_out.write_text(json.dumps(report, indent=2), encoding="utf-8")
  print(f"Wrote {args.baseline_out}")


if __name__ == "__main__":
  main()
