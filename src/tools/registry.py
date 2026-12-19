"""Les quatre outils du niveau 2 : schémas JSON (format Ollama / OpenAI) et implémentations.

save_simulation est le seul outil qui écrit : il n'est exécuté qu'après confirmation explicite
(fonction confirm_fn fournie par l'appelant : la CLI demande à l'utilisateur, l'évaluation suit le cas de test).
"""
import json
from datetime import datetime
from typing import Callable

from src import config
from src.fiscal import engine

TOOLS = [
    {"type": "function", "function": {
        "name": "search_docs",
        "description": "Cherche dans les documents officiels (BOFiP, service-public.fr, CGI) les passages "
                       "qui répondent à une question sur la fiscalité de l'épargne. Renvoie des passages numérotés [n] à citer.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string", "description": "la question ou les mots-clés à chercher, en français"},
        }, "required": ["query"]},
    }},
    {"type": "function", "function": {
        "name": "simulate_withdrawal",
        "description": "Calcule l'impôt sur le revenu et les prélèvements sociaux dus sur un retrait (rachat) "
                       "d'un PEA, d'une assurance-vie ou d'un compte-titres. Donner soit 'gain' (la part de plus-value "
                       "du retrait), soit 'total_value' et 'total_premiums'.",
        "parameters": {"type": "object", "properties": {
            "envelope": {"type": "string", "enum": ["pea", "assurance_vie", "cto"]},
            "opening_date": {"type": "string", "description": "date d'ouverture / 1er versement, AAAA-MM-JJ"},
            "withdrawal_date": {"type": "string", "description": "date du retrait, AAAA-MM-JJ (par défaut : aujourd'hui)"},
            "amount": {"type": "number", "description": "montant retiré en euros"},
            "gain": {"type": "number", "description": "part de plus-value (gain) contenue dans le retrait, en euros"},
            "total_value": {"type": "number", "description": "valeur totale du contrat avant le retrait"},
            "total_premiums": {"type": "number", "description": "total des versements effectués"},
            "situation": {"type": "string", "enum": ["seul", "couple"], "description": "célibataire ou couple soumis à imposition commune"},
        }, "required": ["envelope", "opening_date", "amount"]},
    }},
    {"type": "function", "function": {
        "name": "compare_envelopes",
        "description": "Compare le capital net après impôt d'un même placement dans un PEA, un compte-titres et une "
                       "assurance-vie, sur une durée donnée, avec un rendement annuel supposé.",
        "parameters": {"type": "object", "properties": {
            "amount": {"type": "number", "description": "montant placé en euros"},
            "years": {"type": "integer", "description": "durée de placement en années"},
            "annual_return": {"type": "number", "description": "rendement annuel brut, ex. 0.05 pour 5 %"},
            "fees": {"type": "object", "description": "frais annuels par enveloppe, ex. {\"assurance_vie\": 0.006}"},
            "situation": {"type": "string", "enum": ["seul", "couple"]},
        }, "required": ["amount", "years", "annual_return"]},
    }},
    {"type": "function", "function": {
        "name": "save_simulation",
        "description": "Enregistre une simulation dans le récapitulatif de l'utilisateur. Action qui écrit un fichier : "
                       "une confirmation sera demandée à l'utilisateur. À n'utiliser que sur demande explicite.",
        "parameters": {"type": "object", "properties": {
            "title": {"type": "string", "description": "titre court de la simulation"},
            "simulation": {"type": "object", "description": "résultat de simulate_withdrawal ou compare_envelopes à enregistrer"},
        }, "required": ["title", "simulation"]},
    }},
]

TOOL_NAMES = {t["function"]["name"] for t in TOOLS}


def save_simulation(title: str, simulation: dict) -> dict:
    folder = config.path("recap_dir")
    folder.mkdir(parents=True, exist_ok=True)
    entry = {"date": datetime.now().isoformat(timespec="seconds"), "title": title, "simulation": simulation}
    with open(folder / "recapitulatif.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    with open(folder / "recapitulatif.md", "a", encoding="utf-8") as f:
        f.write(f"## {title} ({entry['date']})\n\n```json\n{json.dumps(simulation, ensure_ascii=False, indent=2)}\n```\n\n")
    return {"ok": True, "fichier": str(folder / "recapitulatif.md")}


def execute(name: str, args: dict, search_fn: Callable[[str], dict], confirm_fn: Callable[[str, dict], bool]) -> tuple[dict, dict]:
    """Exécute un outil. Renvoie (résultat pour le modèle, trace pour l'évaluation)."""
    trace = {"name": name, "args": args}
    try:
        if name == "search_docs":
            result = search_fn(str(args.get("query", "")))
        elif name == "simulate_withdrawal":
            a = dict(args)
            a.setdefault("withdrawal_date", config.load()["reference_date"])
            a = {k: v for k, v in a.items() if v not in (None, "")}
            result = engine.simulate_withdrawal(**a)
        elif name == "compare_envelopes":
            result = engine.compare_envelopes(**{k: v for k, v in args.items() if v not in (None, "")})
        elif name == "save_simulation":
            confirmed = bool(confirm_fn(name, args))
            trace["confirmed"] = confirmed
            if not confirmed:
                result = {"ok": False, "message": "L'utilisateur a refusé l'enregistrement. Rien n'a été écrit."}
            else:
                result = save_simulation(str(args.get("title", "Simulation")), args.get("simulation") or {})
        else:
            result = {"erreur": f"outil inconnu : {name}"}
    except (TypeError, ValueError) as e:
        result = {"erreur": f"arguments invalides pour {name} : {e}"}
    trace["error"] = "erreur" in result
    return result, trace
