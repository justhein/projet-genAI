"""Recherche dense : embeddings bge-m3 (via Ollama), normalisés, produit scalaire = cosinus.

Les embeddings des passages sont calculés une fois et mis en cache dans data/ (avec la liste des ids,
pour détecter un corpus qui a changé).
"""
import json

import numpy as np

from src import config, llm


class DenseIndex:
    def __init__(self, chunks: list[dict]):
        self.ids = [c["chunk_id"] for c in chunks]
        emb_path = config.path("embeddings")
        ids_path = emb_path.with_suffix(".ids.json")
        if emb_path.exists() and ids_path.exists() and json.loads(ids_path.read_text()) == self.ids:
            self.matrix = np.load(emb_path)
        else:
            print(f"Calcul des embeddings de {len(chunks)} passages (une seule fois)...")
            vecs = np.array(llm.embed([c["text"] for c in chunks]), dtype=np.float32)
            self.matrix = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)
            np.save(emb_path, self.matrix)
            ids_path.write_text(json.dumps(self.ids))

    def encode_query(self, query: str) -> np.ndarray:
        v = np.array(llm.embed([query])[0], dtype=np.float32)
        return v / np.linalg.norm(v)

    def scores(self, query: str) -> np.ndarray:
        return self.matrix @ self.encode_query(query)

    def search(self, query: str, k: int = 50) -> list[tuple[int, float]]:
        s = self.scores(query)
        top = np.argsort(-s)[:k]
        return [(int(i), float(s[i])) for i in top]
