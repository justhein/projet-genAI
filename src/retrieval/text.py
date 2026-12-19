"""Tokenisation française pour BM25 : minuscules, accents retirés, mots vides retirés, chiffres gardés.

Les montants « 150 000 » et les numéros d'article « 150-0 A » sont recollés pour rester des tokens utiles.
"""
import re
import unicodedata

STOPWORDS = set("""
a au aux avec ce ces cette dans de des du elle en et est eux il ils je la le les leur lui ma mais me meme
mes moi mon ne nos notre nous on ou par pas pour qu que qui sa se ses son sur ta te tes toi ton tu un une
vos votre vous c d j l m n s t y ete etre avoir ai as avons avez ont sont suis es sera seront etait
ceci cela ca dont si plus tres tout tous toute toutes comme lorsque quand alors ainsi donc car ni soit
peut peuvent doit doivent faut il elle celui celle ceux celles quel quelle quels quelles combien comment
""".split())

_NUM_SPACE = re.compile(r"(?<=\d)[ \u00a0\u202f.](?=\d{3}\b)")
_TOKEN = re.compile(r"[a-z0-9]+(?:-[0-9a-z]+)*")


def strip_accents(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def tokenize(text: str) -> list[str]:
    text = _NUM_SPACE.sub("", text)        # 150 000 -> 150000
    text = strip_accents(text.lower()).replace("'", " ").replace("’", " ")
    toks = _TOKEN.findall(text)
    out = []
    for t in toks:
        if t in STOPWORDS or (len(t) == 1 and not t.isdigit()):
            continue
        out.append(t)
        if "-" in t and not t[0].isdigit():  # « assurance-vie » indexe aussi « assurance » et « vie »
            out.extend(p for p in t.split("-") if p and p not in STOPWORDS)
    return out
