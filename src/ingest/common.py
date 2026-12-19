"""Outils partagés par les scripts d'ingestion : nettoyage de texte et regroupement en sections."""
import re
import unicodedata

_WS = re.compile(r"[ \t\u00a0\u202f]+")


def clean(text: str) -> str:
    text = unicodedata.normalize("NFC", text or "")
    text = _WS.sub(" ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r" ([.,)])(?=\s|$)", r"\1", text)
    text = re.sub(r"\( ", "(", text)
    return text.strip()


def slug(text: str, maxlen: int = 40) -> str:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:maxlen].rstrip("-") or "intro"


class Sectionizer:
    """Reçoit une suite d'événements (titre de niveau n, ou paragraphe) et produit des sections.

    Une nouvelle section commence à chaque titre de niveau <= split_level. Les titres plus profonds
    restent dans le texte de la section, sur leur propre ligne.
    """

    def __init__(self, split_level: int):
        self.split_level = split_level
        self.stack: list[str] = []      # titres courants, indexés par niveau-1
        self.sections: list[dict] = []
        self._buf: list[str] = []

    def heading(self, level: int, title: str):
        title = clean(title)
        if not title:
            return
        if level <= self.split_level:
            self._flush()
            self.stack = self.stack[: level - 1]
            while len(self.stack) < level - 1:
                self.stack.append("")
            self.stack.append(title)
        else:
            self._buf.append(f"\n{title}\n")

    def para(self, text: str):
        text = clean(text)
        if text:
            self._buf.append(text)

    def _flush(self):
        text = clean("\n".join(self._buf))
        if text:
            self.sections.append({"path": [s for s in self.stack if s], "text": text})
        self._buf = []

    def done(self) -> list[dict]:
        self._flush()
        return self.sections
