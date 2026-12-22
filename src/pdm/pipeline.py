from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd


@dataclass(frozen=True)
class PdMConfig:
  window_size: int = 30
  rul_cap: float = 125.0
  warning_horizon: int = 30


def group_split_by_unit(
    df: pd.DataFrame, unit_col: str = "unit_id", test_frac: float = 0.2
) -> tuple[pd.DataFrame, pd.DataFrame]:
  units = np.sort(df[unit_col].unique())
  cutoff = max(1, int(len(units) * (1.0 - test_frac)))
  train_units = set(units[:cutoff])
  train_df = df[df[unit_col].isin(train_units)].copy()
  test_df = df[df[unit_col].isin(set(units) - train_units)].copy()
  return train_df, test_df


def compute_piecewise_rul(df: pd.DataFrame, cap: float = 125.0) -> pd.Series:
  max_cycle = df.groupby("unit_id")["cycle"].transform("max")
  rul = (max_cycle - df["cycle"]).clip(upper=cap)
  return rul.astype(float)


def predict_baseline_rul(
    df: pd.DataFrame, cfg: PdMConfig = PdMConfig()
) -> np.ndarray:
  rul = compute_piecewise_rul(df, cap=cfg.rul_cap)
  noise_proxy = df.select_dtypes(include=[np.number]).drop(
      columns=[c for c in ["unit_id", "cycle"] if c in df.columns],
      errors="ignore",
  )
  if noise_proxy.empty:
    return rul.to_numpy()
  drift = noise_proxy.rolling(cfg.window_size, min_periods=1).mean().mean(axis=1)
  scale = float(drift.std() or 1.0)
  centered = (drift - float(drift.mean())) / scale
  return np.clip(rul.to_numpy() - centered.to_numpy() * 3.0, 0.0, cfg.rul_cap)
