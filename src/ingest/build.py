"""Construit data/corpus.jsonl et data/chunks.jsonl à partir des trois sources.

Usage : python -m src.ingest.build [--no-cgi]
"""
import argparse
import collections
import json

from src import config
from src.ingest import bofip, cgi, chunk, service_public


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-cgi", action="store_true", help="ne pas télécharger la base LEGI (1,2 Go)")
    args = ap.parse_args()
    cfg = config.load()

    docs = bofip.load() + service_public.load()
    if not args.no_cgi:
        docs += cgi.load(docs)

    with open(config.path("corpus"), "w", encoding="utf-8") as f:
        for d in docs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")

    chunks = chunk.chunk_docs(docs, cfg["chunking"]["max_words"], cfg["chunking"]["overlap_words"])
    ids = [c["chunk_id"] for c in chunks]
    assert len(ids) == len(set(ids)), "chunk_id en double"
    with open(config.path("chunks"), "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    by_src = collections.Counter(d["source"] for d in docs)
    ch_src = collections.Counter(c["source"] for c in chunks)
    words = [len(c["text"].split()) for c in chunks]
    print("Source          documents  passages")
    for s in by_src:
        print(f"{s:15} {by_src[s]:9}  {ch_src[s]:8}")
    print(f"{'total':15} {len(docs):9}  {len(chunks):8}   mots/passage : moyenne {sum(words)/len(words):.0f}, max {max(words)}")


if __name__ == "__main__":
    main()
