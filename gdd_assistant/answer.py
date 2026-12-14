"""Answer a question from retrieved sections, with citations checked by the API.

Retrieved chunks go to Claude as `search_result` content blocks with citations
enabled. Claude's answer comes back as text blocks; each cited claim carries
`search_result_location` citations that point at the exact block and quote the
text it relied on. Sources are therefore produced by the API, not typed out by
the model, so an answer cannot cite a section it was never given.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field

from .index import DocIndex, Hit

DEFAULT_MODEL = "claude-opus-5-5"

SYSTEM = """You answer questions about a studio's game design documents.

- Use only the search results in the user's message. If they do not contain the answer, say that the documents do not cover it; do not guess.
- Keep the answer short: one to four sentences, or a short list when the question asks for several things.
- Answer in the language of the question, even when the documents are in another language.
- Quote exact numbers, names, keys and file names as they appear in the documents."""


class AnswerRefusedError(RuntimeError):
    """The model declined to answer (stop_reason == "refusal")."""


@dataclass
class Source:
    number: int          # [1], [2], ... in the answer text
    doc: str
    heading: str
    quotes: list[str] = field(default_factory=list)


@dataclass
class Answer:
    text: str
    sources: list[Source]
    retrieved: list[Hit]

    def render(self) -> str:
        lines = [self.text.strip(), ""]
        for s in self.sources:
            lines.append(f"[{s.number}] {s.doc} § {s.heading}")
            for q in s.quotes[:2]:
                lines.append(f'      "{" ".join(q.split())[:160]}"')
        return "\n".join(lines)


def build_search_results(hits: list[Hit]) -> list[dict]:
    return [
        {
            "type": "search_result",
            "source": h.chunk.id,
            "title": f"{h.chunk.doc} § {h.chunk.heading}",
            "content": [{"type": "text", "text": h.chunk.text}],
            "citations": {"enabled": True},
        }
        for h in hits
    ]


def assemble(content: list, hits: list[Hit]) -> tuple[str, list[Source]]:
    """Join the text blocks and turn citations into numbered [n] markers."""
    by_index: dict[int, Source] = {}
    parts: list[str] = []
    for block in content:
        if getattr(block, "type", None) != "text":
            continue
        parts.append(block.text)
        markers = []
        for c in getattr(block, "citations", None) or []:
            if getattr(c, "type", None) != "search_result_location":
                continue
            idx = c.search_result_index
            if not 0 <= idx < len(hits):
                continue
            src = by_index.get(idx)
            if src is None:
                chunk = hits[idx].chunk
                src = by_index[idx] = Source(len(by_index) + 1, chunk.doc, chunk.heading)
            if c.cited_text and c.cited_text not in src.quotes:
                src.quotes.append(c.cited_text)
            if f"[{src.number}]" not in markers:
                markers.append(f"[{src.number}]")
        if markers:
            parts.append("".join(markers))
    text = "".join(parts)
    return text, sorted(by_index.values(), key=lambda s: s.number)


class Answerer:
    def __init__(self, index: DocIndex, client=None, model: str | None = None, k: int = 4):
        import anthropic

        self.index = index
        self.client = client or anthropic.Anthropic()
        self.model = model or os.environ.get("GDD_MODEL", DEFAULT_MODEL)
        self.k = k

    def ask(self, question: str) -> Answer:
        hits = self.index.search(question, k=self.k)
        if not hits:
            return Answer("The documents do not mention anything matching this question.", [], [])
        response = self.client.beta.messages.create(
            model=self.model,
            max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            output_config={"effort": "medium"},
            system=SYSTEM,
            messages=[
                {
                    "role": "user",
                    "content": [
                        *build_search_results(hits),
                        {"type": "text", "text": question},
                    ],
                }
            ],
        )
        if response.stop_reason == "refusal":
            raise AnswerRefusedError("The model declined to answer this question.")
        text, sources = assemble(response.content, hits)
        if response.stop_reason == "max_tokens":
            text += " [answer cut off]"
        return Answer(text, sources, hits)
