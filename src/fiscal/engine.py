"""Moteur fiscal déterministe : impôt sur un retrait (PEA, assurance-vie, compte-titres) et comparateur.

Le LLM ne calcule jamais lui-même : il appelle ces fonctions via les outils du niveau 2.
Toutes les valeurs viennent de params_2026.yaml (avec le passage source). Les simplifications sont
renvoyées dans « hypotheses » pour que l'assistant puisse les dire à l'utilisateur.
"""
from datetime import date
from pathlib import Path
import functools

import yaml

ENVELOPES = ("pea", "assurance_vie", "cto")


@functools.lru_cache(maxsize=1)
def params() -> dict:
    with open(Path(__file__).with_name("params_2026.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)


def P(group: str, key: str) -> float:
    return params()[group][key]["value"]


def src(group: str, key: str) -> str:
    return params()[group][key]["source"]


def _parse(d) -> date:
    return d if isinstance(d, date) else date.fromisoformat(str(d)[:10])


def full_years(start: date, end: date) -> int:
    """Nombre d'années pleines entre deux dates (anniversaire atteint)."""
    years = end.year - start.year
    if (end.month, end.day) < (start.month, start.day):
        years -= 1
    return years


def _ps_rate(envelope: str, year: int) -> tuple[float, str]:
    if envelope == "assurance_vie":
        return P("prelevements_sociaux", "assurance_vie"), src("prelevements_sociaux", "assurance_vie")
    if year <= 2025:
        return P("prelevements_sociaux", "revenus_2025"), src("prelevements_sociaux", "revenus_2025")
    return P("prelevements_sociaux", "cas_general_2026"), src("prelevements_sociaux", "cas_general_2026")


def _r(x: float) -> float:
    return round(x + 1e-9, 2)


def compute_gain(amount: float, gain: float | None, total_value: float | None, total_premiums: float | None) -> tuple[float, str]:
    if gain is not None:
        return float(gain), "part de gain fournie par l'utilisateur"
    if total_value and total_premiums is not None:
        g = amount * (total_value - total_premiums) / total_value
        return g, (f"part de gain du retrait = retrait × (valeur − versements) / valeur = "
                   f"{amount:.2f} × ({total_value:.2f} − {total_premiums:.2f}) / {total_value:.2f}")
    raise ValueError("Il faut soit la part de gain (gain), soit la valeur totale et le total des versements.")


def tax_on_gain(envelope: str, gain: float, holding_years: int, withdrawal_year: int,
                situation: str = "seul", total_premiums: float | None = None) -> dict:
    """Impôt sur le revenu et prélèvements sociaux dus sur la part de gain d'un retrait."""
    if envelope not in ENVELOPES:
        raise ValueError(f"enveloppe inconnue : {envelope} (attendu : {', '.join(ENVELOPES)})")
    if situation not in ("seul", "couple"):
        raise ValueError("situation doit valoir 'seul' ou 'couple'")
    rules, sources, hyp = [], [], []
    gain = max(gain, 0.0)
    ps_rate, ps_src = _ps_rate(envelope, withdrawal_year)
    sources.append(ps_src)
    pfu = P("impot_revenu", "pfu_ir")
    base_ir, ir = gain, 0.0

    if envelope == "pea":
        seuil = int(P("pea", "duree_exoneration_ans"))
        sources.append(src("pea", "duree_exoneration_ans"))
        if holding_years >= seuil:
            base_ir = 0.0
            rules.append(f"PEA de {seuil} ans ou plus : gain exonéré d'impôt sur le revenu, seuls les prélèvements sociaux sont dus.")
            rules.append("Un retrait partiel après 5 ans ne clôture pas le plan.")
        else:
            ir = gain * pfu
            sources.append(src("impot_revenu", "pfu_ir"))
            rules.append(f"PEA de moins de {seuil} ans : gain imposé à {pfu:.1%} (prélèvement forfaitaire) + prélèvements sociaux.")
            rules.append("Un retrait avant 5 ans entraîne en principe la clôture du plan (sauf licenciement, invalidité, mise à la retraite...).")
            hyp.append("Option pour le barème progressif non simulée ; cas d'exonération (création d'entreprise...) non pris en compte.")

    elif envelope == "assurance_vie":
        seuil = int(P("assurance_vie", "duree_avantage_ans"))
        sources.append(src("assurance_vie", "duree_avantage_ans"))
        hyp.append("Contrat souscrit depuis le 26/09/1997 et primes versées depuis le 27/09/2017.")
        hyp.append("Prélèvements sociaux calculés en totalité au moment du retrait (pas de prélèvement annuel déjà payé sur le fonds en euros).")
        if holding_years >= seuil:
            key = "abattement_couple" if situation == "couple" else "abattement_seul"
            abat = P("assurance_vie", key)
            sources.append(src("assurance_vie", key))
            base_ir = max(gain - abat, 0.0)
            reduit, plein = P("assurance_vie", "taux_reduit_8ans"), P("assurance_vie", "taux_moins_8ans")
            seuil_primes = P("assurance_vie", "seuil_primes")
            frac_reduit = 1.0
            if total_premiums and total_premiums > seuil_primes:
                frac_reduit = seuil_primes / total_premiums
                sources.append(src("assurance_vie", "seuil_primes"))
                rules.append(f"Primes > {seuil_primes:,.0f} € : {frac_reduit:.1%} du gain taxable à {reduit:.1%}, le reste à {plein:.1%}.".replace(",", " "))
            ir = base_ir * (frac_reduit * reduit + (1 - frac_reduit) * plein)
            rules.append(f"Contrat de {seuil} ans ou plus : abattement annuel de {abat:,.0f} € ({situation}), puis {reduit:.1%} sur le reste du gain.".replace(",", " "))
            hyp.append("Abattement supposé non utilisé par d'autres rachats dans l'année.")
        else:
            ir = gain * P("assurance_vie", "taux_moins_8ans")
            sources.append(src("assurance_vie", "taux_moins_8ans"))
            rules.append(f"Contrat de moins de {seuil} ans : gain imposé à {P('assurance_vie', 'taux_moins_8ans'):.1%} + prélèvements sociaux.")
            hyp.append("Option pour le barème progressif non simulée.")

    else:  # compte-titres
        ir = gain * pfu
        sources.append(src("impot_revenu", "pfu_ir"))
        rules.append(f"Compte-titres : plus-value imposée au prélèvement forfaitaire unique ({pfu:.1%} d'impôt + prélèvements sociaux).")
        hyp.append("Option pour le barème progressif non simulée.")

    ps = gain * ps_rate
    rules.append(f"Prélèvements sociaux : {ps_rate:.1%} sur la totalité du gain.")
    return {
        "gain": _r(gain), "base_impot_revenu": _r(base_ir), "impot_revenu": _r(ir),
        "taux_prelevements_sociaux": ps_rate, "prelevements_sociaux": _r(ps), "total_impots": _r(ir + ps),
        "regles": rules, "hypotheses": hyp, "sources": sorted(set(sources)),
    }


def simulate_withdrawal(envelope: str, opening_date: str, withdrawal_date: str, amount: float,
                        gain: float | None = None, total_value: float | None = None,
                        total_premiums: float | None = None, situation: str = "seul") -> dict:
    o, w = _parse(opening_date), _parse(withdrawal_date)
    if w < o:
        raise ValueError("la date de retrait est antérieure à la date d'ouverture")
    g, how = compute_gain(float(amount), gain, total_value, total_premiums)
    years = full_years(o, w)
    res = tax_on_gain(envelope, g, years, w.year, situation, total_premiums)
    res = {"enveloppe": envelope, "date_ouverture": o.isoformat(), "date_retrait": w.isoformat(),
           "anciennete_annees_pleines": years, "montant_retire": _r(float(amount)), "calcul_gain": how, **res}
    res["montant_net_recu"] = _r(float(amount) - res["total_impots"])
    return res


def compare_envelopes(amount: float, years: int, annual_return: float, fees: dict | None = None,
                      situation: str = "seul", envelopes: list[str] | None = None) -> dict:
    """Capital net après impôt si on place `amount` pendant `years` ans à `annual_return` (ex. 0.05)."""
    if amount <= 0 or years <= 0:
        raise ValueError("montant et durée doivent être positifs")
    if annual_return > 1:  # l'utilisateur a donné 5 pour 5 %
        annual_return = annual_return / 100
    fees = fees or {}
    ref_year = date.today().year
    out = {}
    for env in envelopes or list(ENVELOPES):
        r = annual_return - float(fees.get(env, 0.0))
        final = amount * (1 + r) ** years
        t = tax_on_gain(env, final - amount, years, max(ref_year, 2026), situation, amount)
        out[env] = {"valeur_brute_finale": _r(final), "gain": t["gain"], "impots": t["total_impots"],
                    "valeur_nette_finale": _r(final - t["total_impots"]), "regles": t["regles"]}
    best = max(out, key=lambda e: out[e]["valeur_nette_finale"])
    warnings = []
    if amount > P("pea", "plafond") and "pea" in out:
        warnings.append(f"Le montant dépasse le plafond de versement du PEA ({P('pea', 'plafond'):,.0f} €).".replace(",", " "))
    return {
        "parametres": {"montant": amount, "duree_ans": years, "rendement_annuel": annual_return, "frais": fees, "situation": situation},
        "resultats": out, "meilleure_enveloppe_net": best, "avertissements": warnings,
        "hypotheses": [
            "Rendement constant, capitalisé chaque année, frais annuels retranchés du rendement.",
            "Retrait total à l'échéance, fiscalité 2026 supposée inchangée.",
            "Compte-titres : titres capitalisants, aucune imposition avant la vente.",
            "Assurance-vie : primes versées depuis le 27/09/2017, abattement non utilisé ailleurs.",
            "Comparaison purement fiscale, ce n'est pas un conseil en investissement.",
        ],
    }
