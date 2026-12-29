---
name: Search-Engine
description: Use when building or tuning full-text search, an inverted index, tokenising, TF-IDF or BM25 ranking, fuzzy or prefix matching, or when results are missing, duplicated or badly ordered (arama motoru, arama sonuçları, sıralama). Not for a plain search input or a SQL LIKE filter.
---

# Search Engine

## Core model

Search is two pipelines that must agree: text to terms at index time, text to terms at query time. The index maps each term to the documents that hold it, and ranking weighs rare terms above common ones. **Most relevance trouble is in the tokeniser, not in the scoring formula.** Check the terms before you touch weights.

## Build order

1. **Tokeniser**, one function used by both sides. Prove: a table of inputs and tokens.
2. **Brute-force scorer over all documents.** Keep it: it is the oracle.
3. **Inverted index: term to (document, count, positions).** Prove: the same ranking as brute force.
4. **BM25 (k1 about 1.2, b about 0.75), top k with a heap.** Prove: a rare term outranks a common one.
5. **Persistence as immutable segments, merged later.** Prove: a restart changes nothing.
6. **Updates and deletes.** Prove: a changed document no longer matches its old words.
7. **Phrases, prefixes, typos, filters**, one at a time, each measured on a judged query set.

Before building, ask whether SQLite FTS5 or Postgres full-text search is enough. It often is.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Obvious match is missing | The two sides tokenise differently, or punctuation sticks to words | One shared function; print the terms of both |
| Turkish words do not match | Default lowercasing breaks I, ı, İ and i | Fold I, ı, İ and i to one letter on both sides (Turkish lowercasing alone turns `WINDOWS` into `wındows`), and a deliberate rule for accents |
| Query returns nothing | All its words were stop words | Fall back to the full query, or drop the stop list |
| Negative scores | `ln(N/(1+df))` for words that are in every document | `ln(1 + (N-df+0.5)/(df+0.5))` |
| Short or long documents always win | No length normalisation | BM25 |
| NaN or a crash | Zero-length document or query | Score 0 |
| Same document listed twice | Per-term lists concatenated | Accumulate scores by document id |
| Old words still match | Postings left behind on update | Delete by a document-to-terms list, or tombstone it; fix N and df |
| Indexing slows as it grows | A whole file is rewritten for each document | Buffer in memory, write segments, merge |
| Order changes between runs | Equal scores | Break ties by document id |
| Page 2 repeats page 1 | Ties, or the index changed between pages | Cursor of (score, id), read from one index snapshot: new documents move every score |
| Crawl never ends | No visited set, or endless URLs | Normalise URLs, cap depth and pages, obey robots.txt, limit the rate per host |

### "Results are bad" on an existing system

1. Collect 20 to 50 real queries with the result that should come first.
2. For each miss, find the layer: not indexed, terms do not match, filtered out, or ranked low. Use the engine's explain output.
3. Fix the commonest layer, then run the whole set again. A change that helps one query usually harms others.

## Invariants

- `df(t)` equals the number of live postings of `t`, and N equals the live documents.
- Postings are sorted by document id, one entry per document.
- Every posting's document exists or is tombstoned.
- Scores are finite, and ordering is deterministic.

## Prove it

- [ ] Index ranking equals brute-force ranking on random corpora
- [ ] The order in which documents are added does not change scores
- [ ] Judged query set tracked with MRR or nDCG, before and after
- [ ] Indexing time measured at ten times the demo size

## Beyond search

- Rewriting a whole file at each update is quadratic in disguise.
- When two pipelines must agree, make them call the same function.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
