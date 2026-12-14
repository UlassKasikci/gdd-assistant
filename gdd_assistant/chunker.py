"""Split Markdown design docs into heading-scoped chunks."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from pathlib import Path

HEADING = re.compile(r"^(#{1,4})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
MAX_CHARS = 1500  # long sections are split on paragraph boundaries


@dataclass(frozen=True)
class Chunk:
    id: str          # "last-wall.md#3"
    doc: str         # "last-wall.md"
    title: str       # the document's H1, e.g. "Last Wall"
    heading: str     # breadcrumb of the section, e.g. "Last Wall > Code map"
    text: str

    @property
    def source(self) -> str:
        return f"{self.doc} § {self.heading}"

    def to_dict(self) -> dict:
        return asdict(self)


def _split_long(text: str, limit: int = MAX_CHARS) -> list[str]:
    if len(text) <= limit:
        return [text]
    parts, current = [], ""
    for para in re.split(r"\n\s*\n", text):
        if current and len(current) + len(para) + 2 > limit:
            parts.append(current.strip())
            current = ""
        current += para + "\n\n"
    if current.strip():
        parts.append(current.strip())
    return parts


def chunk_markdown(doc: str, markdown: str) -> list[Chunk]:
    """One chunk per section (heading + its body); headings inside code fences are ignored."""
    title = doc
    stack: list[tuple[int, str]] = []   # (level, heading text)
    sections: list[tuple[str, list[str]]] = []
    body: list[str] = []
    in_fence = False

    def flush():
        crumb = " > ".join(h for _, h in stack) or title
        text = "\n".join(body).strip()
        if text:
            sections.append((crumb, text))

    for line in markdown.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
        m = None if in_fence else HEADING.match(line)
        if m:
            flush()
            body = []
            level, text = len(m.group(1)), m.group(2).strip()
            if level == 1 and title == doc:
                title = text
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, text))
        else:
            body.append(line)
    flush()

    chunks: list[Chunk] = []
    for crumb, text in sections:
        for piece in _split_long(text):
            chunks.append(Chunk(f"{doc}#{len(chunks)}", doc, title, crumb, piece))
    return chunks


def load_folder(folder: str | Path) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(Path(folder).glob("*.md")):
        chunks.extend(chunk_markdown(path.name, path.read_text(encoding="utf-8")))
    return chunks
