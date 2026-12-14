"""Answerer request shape and citation handling, with a stub client (no network)."""

from types import SimpleNamespace as NS

import pytest

from gdd_assistant.answer import AnswerRefusedError, Answerer, assemble, build_search_results
from gdd_assistant.chunker import chunk_markdown
from gdd_assistant.index import DocIndex

DOC = """# Last Wall

## Heroes

The Monk's ultimate, Stillness, freezes monsters.

## Wall

Stars: 75% wall health = 3, 40% = 2.
"""


class StubMessages:
    def __init__(self, response):
        self.response, self.kwargs, self.calls = response, None, 0

    def create(self, **kwargs):
        self.kwargs, self.calls = kwargs, self.calls + 1
        return self.response


def cite(index, quote):
    return NS(type="search_result_location", search_result_index=index, cited_text=quote,
              source="x", title="x", start_block_index=0, end_block_index=0)


def stub(content, stop_reason="end_turn"):
    messages = StubMessages(NS(stop_reason=stop_reason, content=content))
    return NS(beta=NS(messages=messages)), messages


@pytest.fixture
def index():
    return DocIndex(chunk_markdown("last-wall.md", DOC), prefix=None)


def test_search_results_have_citations_enabled(index):
    blocks = build_search_results(index.search("Monk ultimate"))
    assert blocks[0]["type"] == "search_result"
    assert blocks[0]["citations"] == {"enabled": True}
    assert blocks[0]["title"] == "last-wall.md § Last Wall > Heroes"
    assert blocks[0]["content"][0]["text"].startswith("The Monk's ultimate")


def test_request_shape(index):
    client, messages = stub([NS(type="text", text="The Monk.", citations=None)])
    Answerer(index, client=client).ask("Which hero freezes monsters?")
    kw = messages.kwargs
    assert kw["model"] == "claude-opus-5-5"
    assert kw["fallbacks"] == "default"
    assert "server-side-fallback-2026-07-01" in kw["betas"]
    content = kw["messages"][0]["content"]
    assert content[-1] == {"type": "text", "text": "Which hero freezes monsters?"}
    assert all(b["type"] == "search_result" for b in content[:-1])


def test_citations_become_numbered_sources(index):
    hits = index.search("Monk freezes stars wall", k=2)
    heroes = next(i for i, h in enumerate(hits) if "Heroes" in h.chunk.heading)
    wall = 1 - heroes
    content = [
        NS(type="thinking", thinking=""),
        NS(type="text", text="The Monk's Stillness freezes monsters", citations=[cite(heroes, "Stillness, freezes monsters.")]),
        NS(type="text", text=", and 75% wall health gives 3 stars", citations=[cite(wall, "75% wall health = 3")]),
        NS(type="text", text=".", citations=None),
    ]
    text, sources = assemble(content, hits)
    assert text == "The Monk's Stillness freezes monsters[1], and 75% wall health gives 3 stars[2]."
    assert [(s.number, s.heading) for s in sources] == [(1, "Last Wall > Heroes"), (2, "Last Wall > Wall")]
    assert sources[0].quotes == ["Stillness, freezes monsters."]


def test_out_of_range_citation_is_ignored(index):
    hits = index.search("Monk", k=1)
    text, sources = assemble([NS(type="text", text="x", citations=[cite(7, "q")])], hits)
    assert text == "x" and sources == []


def test_no_hits_skips_the_model(index):
    client, messages = stub([])
    answer = Answerer(index, client=client).ask("multiplayer netcode")
    assert messages.calls == 0
    assert "do not mention" in answer.text


def test_refusal_raises(index):
    client, _ = stub([], stop_reason="refusal")
    with pytest.raises(AnswerRefusedError):
        Answerer(index, client=client).ask("Which hero freezes monsters?")
