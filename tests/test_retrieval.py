from pathlib import Path

import pytest

from gdd_assistant.bm25 import BM25, normalize, tokenize
from gdd_assistant.chunker import MAX_CHARS, chunk_markdown, load_folder
from gdd_assistant.evaluate import Question, evaluate, load_questions
from gdd_assistant.index import DocIndex

ROOT = Path(__file__).resolve().parent.parent

DOC = """# Game

Intro text.

## Combat

Swords and shields.

### Bosses

The dragon breathes fire.

```bash
# not a heading, this is a shell comment
```

## Saving

Progress is stored in save.json.
"""


def test_chunks_follow_headings_with_breadcrumbs():
    chunks = chunk_markdown("game.md", DOC)
    assert [c.heading for c in chunks] == [
        "Game",
        "Game > Combat",
        "Game > Combat > Bosses",
        "Game > Saving",
    ]
    assert chunks[0].title == "Game"
    assert chunks[2].id == "game.md#2"


def test_heading_inside_code_fence_is_ignored():
    bosses = chunk_markdown("game.md", DOC)[2]
    assert "# not a heading" in bosses.text


def test_long_sections_are_split_on_paragraphs():
    long = "# T\n\n" + "\n\n".join("word " * 60 for _ in range(10))
    chunks = chunk_markdown("t.md", long)
    assert len(chunks) > 1
    assert all(len(c.text) <= MAX_CHARS for c in chunks)


def test_turkish_normalization_and_stopwords():
    assert normalize("İSTASYON Işık") == "istasyon işik"
    assert tokenize("Tren istasyonu hangi seviyede açılıyor?") == ["tren", "istasyonu", "seviyede", "açiliyor"]
    assert tokenize("çalınca çalınan", prefix=4) == ["çali", "çali"]


def test_bm25_prefers_rare_matching_terms():
    bm = BM25(["the cat sat", "the dog sat", "a dragon breathes fire"])
    assert bm.search("dragon", k=3)[0][0] == 2
    assert bm.search("unrelated words", k=3) == []


def test_bm25_length_normalisation():
    short = "dragon"
    long = "dragon " + "filler " * 200
    bm = BM25([long, short])
    assert bm.search("dragon")[0][0] == 1


def test_evaluate_metrics():
    chunks = chunk_markdown("game.md", DOC)
    index = DocIndex(chunks, prefix=None)
    qs = [
        Question("Where is progress stored?", "game.md", ["Saving"]),
        Question("Who breathes fire?", "game.md", ["Bosses"]),
        Question("What about multiplayer?", "game.md", ["Network"]),
    ]
    r = evaluate(index, qs)
    assert r["hit@1"] == pytest.approx(2 / 3)
    assert r["misses"] == ["What about multiplayer?"]


def test_real_corpus_meets_baseline():
    """Guards against regressions: numbers from the README, rounded down."""
    index = DocIndex(load_folder(ROOT / "docs"))
    r = evaluate(index, load_questions(ROOT / "eval" / "questions.jsonl"))
    assert r["questions"] == 27
    assert r["hit@1"] >= 0.80
    assert r["hit@3"] >= 0.95
