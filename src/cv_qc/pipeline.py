from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class InspectionResult:
  frame_id: str
  anomaly_score: float
  defect_flag: bool
  passed_preflight: bool


def preflight_frame(frame: np.ndarray, min_std: float = 5.0) -> bool:
  if frame.ndim not in (2, 3) or frame.size == 0:
    return False
  return float(np.std(frame)) >= min_std


def score_frame(
    frame_id: str,
    frame: np.ndarray,
    reference_mean: float,
    threshold: float = 0.25,
) -> InspectionResult:
  ok = preflight_frame(frame)
  if not ok:
    return InspectionResult(
        frame_id=frame_id,
        anomaly_score=1.0,
        defect_flag=True,
        passed_preflight=False,
    )
  norm = frame.astype(np.float32)
  if norm.max() > 1.0:
    norm = norm / 255.0
  score = abs(float(norm.mean()) - reference_mean)
  return InspectionResult(
      frame_id=frame_id,
      anomaly_score=score,
      defect_flag=score >= threshold,
      passed_preflight=True,
  )
