"""Découpage des sections en passages (chunks) avec des identifiants stables.

chunk_id = {doc_id}#{slug du chemin de section}#{n}. Le jeu de test référence ces identifiants.
Le texte indexé commence par le titre du document et le chemin de section, pour que BM25 et les
embeddings voient le contexte (« PEA > Retraits > Avant 5 ans »).
"""
from src.ingest.common import slug

MIN_WORDS = 25


def _split_words(text: str, max_words: int, overlap: int) -> list[str]:
    """Fenêtre glissante de max_words mots, avec overlap mots de chevauchement.

    Les sauts de ligne sont gardés (collés au mot qui les suit) pour que les tableaux restent lisibles.
    """
    words = text.replace("\n", "\n ").split(" ")
    words = [w for w in words if w]
    if len(words) <= max_words:
        return [text]
    step = max_words - overlap
    parts = []
    for start in range(0, len(words), step):
        parts.append(" ".join(words[start:start + max_words]).replace("\n ", "\n"))
        if start + max_words >= len(words):
            break
    return parts


def chunk_docs(docs: list[dict], max_words: int = 350, overlap: int = 50) -> list[dict]:
    chunks = []
    for d in docs:
        seen: dict[str, int] = {}
        carry = ""  # phrase d'introduction trop courte (« Cela dépend de l'âge du contrat : »), recollée à la suite
        for idx, s in enumerate(d["sections"]):
            text = (carry + "\n" + s["text"]).strip() if carry else s["text"]
            carry = ""
            if len(text.split()) < MIN_WORDS and idx + 1 < len(d["sections"]):
                carry = text
                continue
            key = slug(s["path"][-1], 50) if s["path"] else "intro"
            for part in _split_words(text, max_words, overlap):
                n = seen.get(key, 0)
                seen[key] = n + 1
                header = " > ".join([d["title"]] + s["path"])
                chunks.append({
                    "chunk_id": f"{d['doc_id']}#{key}#{n}",
                    "doc_id": d["doc_id"],
                    "source": d["source"],
                    "title": d["title"],
                    "section": " > ".join(s["path"]),
                    "url": d["url"],
                    "text": f"{header}\n{part}",
                })
    return chunks
