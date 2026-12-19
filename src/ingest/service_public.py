"""Fiches pratiques service-public.gouv.fr, flux XML « vosdroits » v3.5 (DILA, Licence Ouverte 2.0).

On garde le thème « Argent - Impôts - Consommation » : le sous-thème Épargne (livrets, PEA, assurance-vie),
les prélèvements sociaux, et les fiches Impôts qui parlent de revenus de placement.
Les blocs conditionnels (Situation, Cas) deviennent des sections titrées pour garder le sens des conditions.
"""
import io
import re
import zipfile
import requests
from lxml import etree

from src import config
from src.ingest.common import Sectionizer, clean

ZIP_URL = "https://lecomarquage.service-public.gouv.fr/vdd/3.5/part/zip/vosdroits-latest.zip"
RAW_DIR = "vosdroits"

THEME_ARGENT = "N19803"
KEEP_SUBTHEMES = {"Épargne"}
DROP_DOSSIERS = {"Épargne salariale, participation et intéressement"}
KEEP_DOSSIERS = {"Prélèvements sociaux (CSG, CRDS)"}
KEYWORDS = re.compile(
    r"placement|capitaux mobiliers|\bPEA\b|assurance[- ]vie|valeurs mobilières|dividende|intérêts"
    r"|prélèvement forfaitaire|épargne|livret|revenus? du patrimoine|compte[- ]titres",
    re.I,
)

# Ajouts et retraits manuels, décidés une fois sur les titres (pas sur les réponses du jeu de test).
EXTRA_IDS = {"F1419", "F34328", "F21035"}  # barème de l'IR, calcul de l'IR, épargne des mineurs
DROP_IDS = {"F1225", "F17625", "F34102", "F2971", "F34175", "F14709", "F18", "F22394", "F487"}

LEVELS = {"Situation": 1, "Chapitre": 2, "SousChapitre": 3, "Cas": 4}
SKIP = {
    "Questionnaire", "FilDAriane", "DossierPere", "SousDossierPere", "Theme", "SousThemePere",
    "ServiceEnLigne", "PourEnSavoirPlus", "Reference", "QuiPeutMAider", "OuSAdresser", "Source",
    "Definition", "Abreviation", "Condition", "Titre", "TitreRiche", "InformationComplementaire",
    "Montant", "LienWeb", "Partenaire", "Actualite", "QuestionReponse", "CommentFaireSi",
    "VoirAussi", "ServiceEnLigneComplementaire", "Avertissement", "SurTitre", "Audience", "Canal",
}
ENCADRES = {"ASavoir": "À savoir", "ANoter": "À noter", "Attention": "Attention"}


def download():
    out = config.path("raw") / RAW_DIR
    if out.exists() and any(out.glob("F*.xml")):
        return out
    out.mkdir(parents=True, exist_ok=True)
    r = requests.get(ZIP_URL, timeout=300)
    r.raise_for_status()
    zipfile.ZipFile(io.BytesIO(r.content)).extractall(out)
    return out


def _text(el) -> str:
    return clean(" ".join(t for t in el.itertext()))


def _table(el) -> str:
    rows = []
    title = el.find("Titre")
    if title is not None:
        rows.append(_text(title))
    for rang in el.iter("Rangée", "Rang", "Rangee"):
        cells = [_text(c) for c in rang if c.tag == "Cellule"]
        if any(cells):
            rows.append(" | ".join(cells))
    return "\n".join(rows)


def _walk(el, sec: Sectionizer, depth: int = 0):
    """depth = profondeur structurelle courante. Un Cas imbriqué dans un Cas descend d'un niveau,
    pour garder la condition parente dans le chemin de section (« Primes après 2017 > Contrat de 8 ans »)."""
    tag = el.tag
    if not isinstance(tag, str) or tag in SKIP or tag.startswith("{"):
        return
    if tag in LEVELS:
        level = max(LEVELS[tag], depth + 1) if tag == "Cas" else LEVELS[tag]
        title = el.find("Titre")
        sec.heading(level, _text(title) if title is not None else "")
        for child in el:
            _walk(child, sec, level)
    elif tag == "Paragraphe":
        sec.para(_text(el))
    elif tag == "Liste":
        sec.para("\n".join("- " + _text(item) for item in el if item.tag == "Item"))
    elif tag == "Tableau":
        sec.para(_table(el))
    elif tag in ENCADRES:
        title = el.find("Titre")
        body = " ".join(_text(c) for c in el if c.tag not in ("Titre",))
        head = f"{ENCADRES[tag]} ({_text(title)})" if title is not None else ENCADRES[tag]
        sec.para(f"{head} : {body}")
    else:
        for child in el:
            _walk(child, sec, depth)


def _keep(root) -> bool:
    if root.get("ID") in EXTRA_IDS:
        return True
    if root.get("ID") in DROP_IDS:
        return False
    theme = root.find("Theme")
    if theme is None or theme.get("ID") != THEME_ARGENT:
        return False
    sous_theme = (root.findtext("SousThemePere") or "").strip()
    dossier = (root.findtext("DossierPere/Titre") or "").strip()
    if dossier in DROP_DOSSIERS:
        return False
    if sous_theme in KEEP_SUBTHEMES or dossier in KEEP_DOSSIERS:
        return True
    if sous_theme.startswith("Impôts"):
        meta = (root.findtext("{http://purl.org/dc/elements/1.1/}title") or "") + " " + \
               (root.findtext("{http://purl.org/dc/elements/1.1/}description") or "")
        return bool(KEYWORDS.search(meta))
    return False


def load() -> list[dict]:
    folder = download()
    docs = []
    dc = "{http://purl.org/dc/elements/1.1/}"
    for f in sorted(folder.glob("F*.xml")):
        root = etree.parse(str(f)).getroot()
        if not _keep(root):
            continue
        sec = Sectionizer(split_level=8)
        for child in root:
            _walk(child, sec)
        sections = sec.done()
        if not sections:
            continue
        docs.append({
            "doc_id": "SP-" + root.get("ID"),
            "source": "service-public",
            "title": clean(root.findtext(dc + "title")),
            "url": root.get("spUrl"),
            "date": (root.findtext(dc + "date") or "").replace("modified ", ""),
            "license": "Licence Ouverte 2.0 - DILA, service-public.gouv.fr",
            "sections": sections,
        })
    return docs
