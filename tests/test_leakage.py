from datetime import datetime, timedelta
import pandas as pd

from src.pdm.pipeline import group_split_by_unit
from src.sentiment.pipeline import NewsItem, filter_point_in_time


def test_pdm_group_split_has_zero_unit_overlap():
  df = pd.DataFrame({
      "unit_id": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
      "cycle": [1, 2] * 5,
      "s1": [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
  })
  train_df, test_df = group_split_by_unit(df, test_frac=0.2)
  overlap = set(train_df["unit_id"]).intersection(set(test_df["unit_id"]))
  assert overlap == set()


def test_sentiment_pit_excludes_future_and_inactive_items():
  cutoff = datetime(2026, 12, 22, 9, 30)
  items = [
      NewsItem("1", "AAPL", cutoff - timedelta(minutes=5), "Beat", True),
      NewsItem("2", "AAPL", cutoff + timedelta(minutes=1), "Future leak", True),
      NewsItem("3", "OLD", cutoff - timedelta(hours=2), "Delisted", False),
  ]
  filtered = filter_point_in_time(items, cutoff)
  assert [i.item_id for i in filtered] == ["1"]
