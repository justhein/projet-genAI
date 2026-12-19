"""BOFiP-Impôts, publications en vigueur (data.economie.gouv.fr, Licence Ouverte 2.0).

On garde la série RPPM : revenus de capitaux mobiliers (RCM, dont PEA et assurance-vie) et plus-values
mobilières (PVBMI), plus deux annexes utiles (tableau des retraits PEA, exemple de calcul des prélèvements).
"""
import json
import requests
from bs4 import BeautifulSoup

from src import config
from src.ingest.common import Sectionizer, clean

EXPORT_URL = "https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/bofip-vigueur/exports/json"
RAW_NAME = "bofip_rppm.json"
KEEP_DIVISIONS = {"RCM", "PVBMI"}
KEEP_EXTRA = {"BOI-ANNX-000072", "BOI-ANNX-000084", "BOI-RPPM"}
RETIRED_MARK = "Les commentaires exprimés dans ce document sont retirés"


def download():
    out = config.path("raw") / RAW_NAME
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(EXPORT_URL, params={"where": "serie='RPPM' and type='Contenu'"}, timeout=300)
    r.raise_for_status()
    out.write_bytes(r.content)
    return out


def _html_to_sections(html: str) -> list[dict]:
    html = (html or "").replace('""', '"')  # l'export double les guillemets des attributs
    soup = BeautifulSoup(html, "lxml")
    sec = Sectionizer(split_level=3)
    pending_num = None
    for el in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6", "p", "table", "li"]):
        if el.name != "table" and el.find_parent("table") is not None:
            continue
        if el.name == "p" and el.find_parent("li") is not None:
            continue
        if el.name[0] == "h" and el.name[1:].isdigit():
            sec.heading(int(el.name[1]), el.get_text(" ", strip=True))
        elif el.name == "table":
            rows = []
            for tr in el.find_all("tr"):
                cells = [c.get_text(" ", strip=True) for c in tr.find_all(["td", "th"])]
                if any(cells):
                    rows.append(" | ".join(cells))
            sec.para("\n".join(rows))
        else:
            text = el.get_text(" ", strip=True)
            cls = " ".join(el.get("class") or [])
            if "numero-de-paragraphe" in cls:
                pending_num = text
                continue
            if pending_num:
                text = f"§ {pending_num} - {text}"
                pending_num = None
            sec.para(text)
    return sec.done()


def load() -> list[dict]:
    data = json.loads(download().read_text(encoding="utf-8"))
    # Une même référence peut apparaître deux fois (ancienne version « retirée ») : on garde la plus récente.
    latest: dict[str, dict] = {}
    for rec in data:
        rid = rec["identifiant_juridique"]
        if rec["division"] not in KEEP_DIVISIONS and rid not in KEEP_EXTRA:
            continue
        if (rec.get("contenu") or "").lstrip("0123456789\n ").startswith(RETIRED_MARK):
            continue
        if rid not in latest or rec["debut_de_validite"] > latest[rid]["debut_de_validite"]:
            latest[rid] = rec
    docs = []
    for rid, rec in sorted(latest.items()):
        sections = _html_to_sections(rec["contenu_html"])
        if not sections:
            continue
        docs.append({
            "doc_id": rid,
            "source": "bofip",
            "title": clean(rec["titre"]),
            "url": rec["permalien"],
            "date": rec["debut_de_validite"],
            "license": "Licence Ouverte 2.0 - DGFiP",
            "sections": sections,
        })
    return docs
