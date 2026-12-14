"""Command line:

    python -m gdd_assistant search "Which hero freezes monsters?"
    python -m gdd_assistant ask    "Which hero freezes monsters?"     (needs Claude credentials)
    python -m gdd_assistant eval
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .evaluate import evaluate, load_questions
from .index import DEFAULT_PREFIX, DocIndex

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    p = argparse.ArgumentParser(prog="gdd_assistant", description="Ask your game design docs.")
    p.add_argument("--docs", default=str(ROOT / "docs"), help="folder of .md files")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="show the best matching sections (no model)")
    s.add_argument("query")
    s.add_argument("-k", type=int, default=5)
    a = sub.add_parser("ask", help="answer with citations (uses Claude)")
    a.add_argument("question")
    e = sub.add_parser("eval", help="measure retrieval on eval/questions.jsonl")
    e.add_argument("--questions", default=str(ROOT / "eval" / "questions.jsonl"))
    args = p.parse_args()

    if args.cmd == "eval":
        qs = load_questions(args.questions)
        from .chunker import load_folder

        chunks = load_folder(args.docs)
        print(f"{len(qs)} questions, {len(chunks)} sections\n")
        print(f"{'stemming':<18}{'hit@1':>7}{'hit@3':>7}{'MRR':>7}")
        for prefix in (None, DEFAULT_PREFIX):
            r = evaluate(DocIndex(chunks, prefix=prefix), qs)
            name = "exact words" if prefix is None else f"first {prefix} letters"
            print(f"{name:<18}{r['hit@1']:>7.2f}{r['hit@3']:>7.2f}{r['mrr']:>7.3f}")
        if r["misses"]:
            print("\nnot in top 5 (default settings):")
            for m in r["misses"]:
                print(f"  - {m}")
        return

    index = DocIndex.from_folder(args.docs)
    if args.cmd == "search":
        for i, h in enumerate(index.search(args.query, k=args.k), 1):
            print(f"{i}. [{h.score:5.2f}] {h.chunk.source}")
    else:
        from .answer import Answerer

        print(Answerer(index).ask(args.question).render())


if __name__ == "__main__":
    main()
