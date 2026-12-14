"""Okapi BM25 ranking, written from scratch (no search library).

score(q, d) = sum over query terms t of
    idf(t) * f(t, d) * (k1 + 1) / (f(t, d) + k1 * (1 - b + b * |d| / avgdl))
idf(t)      = ln(1 + (N - n(t) + 0.5) / (n(t) + 0.5))
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter

TOKEN = re.compile(r"[a-z0-9çğıöşü]+")

# Small English + Turkish stopword list: the corpus mixes both languages.
STOPWORDS = frozenset(
    """a an and are as at be by can do does for from has have how i in is it its of on
    or that the this to was what when where which who why will with you your
    acaba ama bir bu da de daha diye en gibi hangi her için ile ise kaç mi mı mu mü
    nasıl ne neden o olan olarak ve veya ya""".split()
)


def normalize(text: str) -> str:
    # Turkish-aware lowercasing: "İ" -> "i" and "I" -> "ı" would split words, so
    # fold both to plain "i" and drop combining marks left behind.
    text = text.replace("İ", "i").replace("I", "i").lower().replace("ı", "i")
    return unicodedata.normalize("NFC", text).replace("̇", "")


def tokenize(text: str, prefix: int | None = None) -> list[str]:
    """Words without stopwords. prefix=N keeps only the first N letters of each word,
    a cheap stemmer for agglutinative Turkish ("çalınca", "çalınan" -> "çalın")."""
    words = [t for t in TOKEN.findall(normalize(text)) if t not in STOPWORDS and len(t) > 1]
    return [w[:prefix] for w in words] if prefix else words


class BM25:
    def __init__(
        self, documents: list[str], k1: float = 1.5, b: float = 0.75, prefix: int | None = None
    ):
        self.k1, self.b, self.prefix = k1, b, prefix
        self.docs = [Counter(tokenize(d, prefix)) for d in documents]
        self.lengths = [sum(c.values()) for c in self.docs]
        self.n = len(self.docs)
        self.avgdl = (sum(self.lengths) / self.n) if self.n else 0.0
        df: Counter = Counter()
        for c in self.docs:
            df.update(c.keys())
        self.idf = {t: math.log(1 + (self.n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def score(self, query_terms: list[str], i: int) -> float:
        tf, dl = self.docs[i], self.lengths[i]
        s = 0.0
        for t in query_terms:
            f = tf.get(t, 0)
            if f:
                s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
        return s

    def search(self, query: str, k: int = 5) -> list[tuple[int, float]]:
        """Indices and scores of the k best documents, best first; zero scores dropped."""
        terms = tokenize(query, self.prefix)
        scored = [(i, self.score(terms, i)) for i in range(self.n)]
        scored = [x for x in scored if x[1] > 0]
        scored.sort(key=lambda x: (-x[1], x[0]))
        return scored[:k]
