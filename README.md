# GDD Assistant

Ask questions about your game design documents and get short answers with verified sources.

The shape of an answer (illustrative output; the citation comes from the API, see below):

```
$ python -m gdd_assistant ask "Which hero freezes monsters?"
The Monk[1]: his ultimate Stillness freezes monsters.

[1] last-wall.md § Last Wall > Heroes
      "| Monk | chi wave through a whole lane, slows | Stillness (freeze) |"
```

A small retrieval-augmented generation (RAG) pipeline:

1. **Chunk** every Markdown file by heading, keeping the breadcrumb (`Last Wall > Heroes`) and ignoring `#` lines inside code blocks.
2. **Retrieve** the best sections with **BM25, implemented from scratch** in `bm25.py`, with Turkish-aware lowercasing and a measured prefix stemmer.
3. **Answer** with Claude. The retrieved sections are sent as `search_result` blocks with citations enabled, so every cited claim comes back linked by the API to the exact section and the text it quotes. Sources are not typed out by the model, so it cannot cite a section it was never given.

The sample corpus in `docs/` is the READMEs of my own games ([Colony Crew](https://github.com/UlassKasikci/colony-crew), [Last Wall](https://github.com/UlassKasikci/last-wall), [Tozlu Kasaba](https://github.com/UlassKasikci/tozlu-kasaba), [NeonRonin](https://github.com/UlassKasikci/neon-ronin), [Desktop Legends](https://github.com/UlassKasikci/desktop-legends)): 6 files, 49 sections, in English and Turkish.

## Retrieval evaluation

`eval/questions.jsonl` holds 27 hand-written questions (20 English, 7 Turkish), each labelled with the section that answers it. The questions are paraphrased, not copied from the docs. `python -m gdd_assistant eval` reports:

| Tokens | hit@1 | hit@3 | MRR |
|---|---|---|---|
| exact words | 0.74 | 0.93 | 0.827 |
| **first 4 letters** (default) | **0.81** | **0.96** | **0.877** |

Turkish is agglutinative: *çalınca*, *çalınan* and *çalar* are different words to an exact-match index. Cutting every word to its first few letters is a cheap stemmer that works well for Turkish. I measured prefix lengths 4 to 7: 4 scored best, and it helped in both languages (Turkish hit@1 0.71 → 0.86, English 0.75 → 0.80). With only 27 questions, one question moves hit@1 by about 0.04, so these numbers show a direction, not a precise gain.

The question still missed at top 5, "How strong is gravity on Veyra?", fails because the doc only says "Physics at 0.73 g". That is a vocabulary gap, the known limit of lexical search; embedding-based retrieval, or letting the model rewrite the query, would be the next step, and the same eval would show whether it helps.

`hit@k`: share of questions whose labelled section is in the top k. `MRR`: mean of 1/rank of that section (0 when it is not in the top 5).

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python -m gdd_assistant search "Haydut parayı çalarsa ne olur?"   # retrieval only, no key needed
python -m gdd_assistant eval                                      # the table above
python -m gdd_assistant ask "Which hero freezes monsters?"        # needs Claude credentials
```

For `ask`, sign in with `ant auth login` (Anthropic CLI) or set `ANTHROPIC_API_KEY` from console.anthropic.com. `GDD_MODEL` overrides the model (default `claude-opus-5-5`). Point `--docs` at any folder of `.md` files to use your own documents.

## Tests

```bash
pytest -q
```

14 tests, no network: chunking (breadcrumbs, code fences, long sections), BM25 ranking and length normalisation, Turkish normalisation, the metrics, a regression guard on the real corpus (hit@1 ≥ 0.80, hit@3 ≥ 0.95), the exact request sent to Claude, and how citations turn into numbered sources.

## Layout

```
gdd_assistant/
  chunker.py     Markdown -> heading-scoped chunks
  bm25.py        Okapi BM25, tokenizer, Turkish normalisation, prefix stemming
  index.py       DocIndex: chunks + BM25
  answer.py      Claude call with search_result blocks and citations
  evaluate.py    hit@1, hit@3, MRR
  __main__.py    search / ask / eval commands
docs/            sample corpus
eval/            labelled questions
tests/
```
