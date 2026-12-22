import numpy as np

from src.cv_qc.pipeline import preflight_frame, score_frame
from src.rag.pipeline import DocumentChunk, chunk_text, retrieve_and_answer


def test_rag_acl_blocks_unauthorized_docs():
  chunks = chunk_text(
      "doc1", "finance", "Quarterly revenue grew 12%. Audit sign-off complete."
  )
  chunks += [DocumentChunk("secret", "exec", "Confidential M&A target details.")]
  resp = retrieve_and_answer("M&A target", user_acl="finance", corpus=chunks)
  assert resp.grounded is False
  assert resp.citations == []


def test_cv_preflight_flags_blank_frame():
  blank = np.zeros((64, 64), dtype=np.uint8)
  assert preflight_frame(blank) is False
  res = score_frame("f0", blank, reference_mean=0.5)
  assert res.defect_flag is True
