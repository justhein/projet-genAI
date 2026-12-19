"""Articles du Code général des impôts (base LEGI de la DILA, Licence Ouverte 2.0).

On ne garde que les articles les plus cités par les documents BOFiP et service-public déjà retenus :
la liste est calculée, pas choisie à la main.
L'archive LEGI complète (~1,2 Go) est lue en flux et seuls les articles du CGI sont extraits.
"""
import collections
import re
import subprocess

from lxml import etree

from src import config
from src.ingest.common import clean

CGI_ID = "LEGITEXT000006069577"
LEGI_URL = "https://echanges.dila.gouv.fr/OPENDATA/LEGI/Freemium_legi_global_20261108-140000.tar.gz"
RAW_DIR = "legi"
MAX_ARTICLES = 40
# Articles centraux du périmètre, ajoutés même s'ils sont moins cités : PEA, transmission d'une assurance-vie.
EXTRA_ARTICLES = ["163 quinquies D", "990 I", "757 B"]

_SUFFIX = r"(?:\s(?:bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies))?(?:\s[A-Z]{1,2}\b)?"
_NUM = r"(\d+(?:-\d+)*(?:\s?[A-Z]{1,2}\b)?" + _SUFFIX + ")"
CITE = re.compile(
    r"(?:CGI\)?,?\s*art(?:icle|\.)\s*" + _NUM + r")"
    r"|(?:article\s+" + _NUM + r"\s+du\s+code\s+général\s+des\s+impôts)",
    re.I,
)


def norm_num(num: str) -> str:
    return re.sub(r"\s+", " ", num.strip()).replace(" -", "-")


def download():
    out = config.path("raw") / RAW_DIR
    if out.exists() and any(out.rglob("*.xml")):
        return out
    out.mkdir(parents=True, exist_ok=True)
    local = config.path("raw") / "legi_global.tar.gz"
    if local.exists():
        cmd = ["tar", "xzf", str(local), "-C", str(out), "--include", f"*{CGI_ID}/article/*"]
        subprocess.run(cmd, check=True)
    else:
        cmd = f'curl -sS "{LEGI_URL}" | tar xzf - -C "{out}" --include "*{CGI_ID}/article/*"'
        subprocess.run(cmd, shell=True, check=True)
    return out


def cited_articles(docs: list[dict]) -> list[str]:
    counts = collections.Counter()
    for d in docs:
        for s in d["sections"]:
            for m in CITE.finditer(s["text"]):
                counts[norm_num(m.group(1) or m.group(2))] += 1
    return [num for num, _ in counts.most_common(MAX_ARTICLES)]


def _read_article(path):
    root = etree.parse(str(path)).getroot()
    meta = root.find("META/META_SPEC/META_ARTICLE")
    contenu = root.find("BLOC_TEXTUEL/CONTENU")
    text = clean("\n".join(t.strip() for t in contenu.itertext())) if contenu is not None else ""
    return {
        "id": root.findtext("META/META_COMMUN/ID"),
        "num": norm_num(meta.findtext("NUM") or ""),
        "etat": meta.findtext("ETAT"),
        "debut": meta.findtext("DATE_DEBUT"),
        "fin": meta.findtext("DATE_FIN"),
        "text": text,
    }


def load(source_docs: list[dict]) -> list[dict]:
    folder = download()
    wanted = set(cited_articles(source_docs)) | set(EXTRA_ARTICLES)
    ref = config.load()["reference_date"]
    best: dict[str, dict] = {}
    for f in folder.rglob("LEGIARTI*.xml"):
        try:
            art = _read_article(f)
        except etree.XMLSyntaxError:
            continue
        if art["num"] not in wanted or art["etat"] != "VIGUEUR" or art["debut"] > ref or not art["text"]:
            continue
        if art["num"] not in best or art["debut"] > best[art["num"]]["debut"]:
            best[art["num"]] = art
    docs = []
    for num, art in sorted(best.items()):
        docs.append({
            "doc_id": f"CGI-art-{num.replace(' ', '_')}",
            "source": "cgi",
            "title": f"Code général des impôts, article {num}",
            "url": f"https://www.legifrance.gouv.fr/codes/article_lc/{art['id']}",
            "date": art["debut"],
            "license": "Licence Ouverte 2.0 - DILA, Légifrance (base LEGI)",
            "sections": [{"path": [], "text": art["text"]}],
        })
    return docs
