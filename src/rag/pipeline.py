from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class DocumentChunk:
  doc_id: str
  acl_group: str
  text: str


@dataclass(frozen=True)
class RAGResponse:
  answer: str
  citations: list[str]
  grounded: bool


def chunk_text(
    doc_id: str, acl_group: str, text: str, max_chars: int = 500
) -> list[DocumentChunk]:
  sentences = [
      s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()
  ]
  chunks: list[DocumentChunk] = []
  buf = ""
  for sent in sentences:
    candidate = f"{buf} {sent}".strip() if buf else sent
    if len(candidate) <= max_chars:
      buf = candidate
    else:
      if buf:
        chunks.append(
            DocumentChunk(doc_id=doc_id, acl_group=acl_group, text=buf)
        )
      buf = sent
  if buf:
    chunks.append(DocumentChunk(doc_id=doc_id, acl_group=acl_group, text=buf))
  return chunks


def retrieve_and_answer(
    query: str,
    user_acl: str,
    corpus: list[DocumentChunk],
    top_k: int = 5,
) -> RAGResponse:
  allowed = [c for c in corpus if c.acl_group == user_acl]
  q_terms = {t.lower() for t in re.findall(r"\w+", query) if len(t) >= 2}
  scored = sorted(
      allowed,
      key=lambda c: sum(1 for t in q_terms if t in c.text.lower()),
      reverse=True,
  )[:top_k]
  hits = [c for c in scored if any(t in c.text.lower() for t in q_terms)]
  if not hits:
    return RAGResponse(
        answer="Insufficient authorized evidence to answer this query.",
        citations=[],
        grounded=False,
    )
  citations = [f"{c.doc_id}:{i}" for i, c in enumerate(hits)]
  summary = " ".join(c.text for c in hits[:2])
  return RAGResponse(answer=summary, citations=citations, grounded=True)
