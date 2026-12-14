"""A searchable index over a folder of Markdown design docs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .bm25 import BM25
from .chunker import Chunk, load_folder

DEFAULT_PREFIX = 4  # best hit@1 and MRR on eval/questions.jsonl, see README


@dataclass
class Hit:
    chunk: Chunk
    score: float


class DocIndex:
    def __init__(self, chunks: list[Chunk], prefix: int | None = DEFAULT_PREFIX):
        self.chunks = chunks
        # The heading is searched too: it often names the topic the body never repeats.
        self.bm25 = BM25([f"{c.heading}\n{c.text}" for c in chunks], prefix=prefix)

    @classmethod
    def from_folder(cls, folder: str | Path, prefix: int | None = DEFAULT_PREFIX) -> "DocIndex":
        chunks = load_folder(folder)
        if not chunks:
            raise ValueError(f"No Markdown files with content in {folder}")
        return cls(chunks, prefix=prefix)

    def search(self, query: str, k: int = 5) -> list[Hit]:
        return [Hit(self.chunks[i], s) for i, s in self.bm25.search(query, k)]
