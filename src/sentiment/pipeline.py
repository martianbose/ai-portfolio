from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import hashlib
import pandas as pd


@dataclass(frozen=True)
class NewsItem:
  item_id: str
  ticker: str
  ingest_time: datetime
  headline: str
  active_constituent: bool


def filter_point_in_time(
    items: list[NewsItem], decision_time: datetime
) -> list[NewsItem]:
  return [
      item
      for item in items
      if item.active_constituent and item.ingest_time <= decision_time
  ]


def deduplicate_headlines(items: list[NewsItem]) -> list[NewsItem]:
  seen: set[str] = set()
  out: list[NewsItem] = []
  for item in items:
    digest = hashlib.sha256(
        f"{item.ticker}:{item.headline.strip().lower()}".encode()
    ).hexdigest()[:16]
    if digest not in seen:
      seen.add(digest)
      out.append(item)
  return out


def aggregate_sentiment(
    df: pd.DataFrame, score_col: str = "score", window: int = 5
) -> pd.Series:
  return (
      df.sort_values("decision_time")[score_col]
      .rolling(window, min_periods=1)
      .mean()
  )
