"""Retrieval evaluation: does search put the right section near the top?"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from .chunker import Chunk
from .index import DocIndex


@dataclass
class Question:
    q: str
    doc: str
    heading: list[str]  # any of these substrings in the chunk heading counts as correct

    def matches(self, chunk: Chunk) -> bool:
        return chunk.doc == self.doc and any(h in chunk.heading for h in self.heading)


def load_questions(path: str | Path) -> list[Question]:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [Question(**json.loads(line)) for line in lines if line.strip()]


def evaluate(index: DocIndex, questions: list[Question], k: int = 5) -> dict:
    """hit@1, hit@3 and mean reciprocal rank (MRR) over the top k results."""
    hit1 = hit3 = 0
    rr_sum = 0.0
    misses = []
    for q in questions:
        hits = index.search(q.q, k=k)
        rank = next((i + 1 for i, h in enumerate(hits) if q.matches(h.chunk)), None)
        if rank == 1:
            hit1 += 1
        if rank and rank <= 3:
            hit3 += 1
        if rank:
            rr_sum += 1 / rank
        else:
            misses.append(q.q)
    n = len(questions)
    return {
        "questions": n,
        "hit@1": hit1 / n,
        "hit@3": hit3 / n,
        "mrr": rr_sum / n,
        "misses": misses,
    }
