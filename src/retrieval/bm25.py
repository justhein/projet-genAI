"""BM25 (Okapi) écrit sans framework : index inversé + score de Robertson/Spärck Jones.

score(q, d) = Σ_t idf(t) · tf(t,d)·(k1+1) / (tf(t,d) + k1·(1 − b + b·|d|/avgdl))
idf(t) = ln(1 + (N − df(t) + 0.5) / (df(t) + 0.5))
"""
import collections
import math

from src.retrieval.text import tokenize


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.N = len(docs)
        self.doc_len = []
        self.postings: dict[str, list[tuple[int, int]]] = collections.defaultdict(list)
        for i, text in enumerate(docs):
            toks = tokenize(text)
            self.doc_len.append(len(toks))
            for term, tf in collections.Counter(toks).items():
                self.postings[term].append((i, tf))
        self.avgdl = sum(self.doc_len) / max(self.N, 1)
        self.idf = {t: math.log(1 + (self.N - len(p) + 0.5) / (len(p) + 0.5)) for t, p in self.postings.items()}

    def scores(self, query: str) -> dict[int, float]:
        acc: dict[int, float] = collections.defaultdict(float)
        for term in set(tokenize(query)):
            if term not in self.postings:
                continue
            idf = self.idf[term]
            for i, tf in self.postings[term]:
                norm = self.k1 * (1 - self.b + self.b * self.doc_len[i] / self.avgdl)
                acc[i] += idf * tf * (self.k1 + 1) / (tf + norm)
        return acc

    def search(self, query: str, k: int = 50) -> list[tuple[int, float]]:
        s = self.scores(query)
        return sorted(s.items(), key=lambda x: -x[1])[:k]
