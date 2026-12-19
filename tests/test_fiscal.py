import json

import pytest

from src import config
from src.fiscal import engine


def test_m01_pea_after_5_years():
    # Exemple de la fiche : PEA ouvert en mars 2021, retrait de 5 000 € dont 1 500 € de plus-value (déc. 2026).
    r = engine.simulate_withdrawal("pea", "2021-03-15", "2026-12-19", 5000, gain=1500)
    assert r["anciennete_annees_pleines"] == 5
    assert r["impot_revenu"] == 0
    assert r["prelevements_sociaux"] == pytest.approx(279.0)
    assert r["montant_net_recu"] == pytest.approx(4721.0)


def test_pea_before_5_years():
    r = engine.simulate_withdrawal("pea", "2023-06-01", "2026-12-19", 4000, gain=1000)
    assert r["impot_revenu"] == pytest.approx(128.0)
    assert r["prelevements_sociaux"] == pytest.approx(186.0)
    assert r["total_impots"] == pytest.approx(314.0)


def test_pea_ps_rate_2025():
    r = engine.simulate_withdrawal("pea", "2018-01-10", "2025-06-01", 2000, gain=1000)
    assert r["prelevements_sociaux"] == pytest.approx(172.0)


def test_av_partial_withdrawal_gain_share_under_8_years():
    # Contrat de 20 000 € dont 16 000 € de versements ; rachat de 5 000 € -> 1 000 € de gain.
    r = engine.simulate_withdrawal("assurance_vie", "2021-01-01", "2026-12-19", 5000, total_value=20000, total_premiums=16000)
    assert r["gain"] == pytest.approx(1000.0)
    assert r["impot_revenu"] == pytest.approx(128.0)
    assert r["prelevements_sociaux"] == pytest.approx(172.0)


def test_av_after_8_years_abattement():
    r = engine.simulate_withdrawal("assurance_vie", "2015-01-01", "2026-12-19", 20000, gain=6000, situation="seul")
    assert r["base_impot_revenu"] == pytest.approx(1400.0)
    assert r["impot_revenu"] == pytest.approx(105.0)       # 1 400 × 7,5 %
    assert r["prelevements_sociaux"] == pytest.approx(1032.0)  # 6 000 × 17,2 %
    r2 = engine.simulate_withdrawal("assurance_vie", "2015-01-01", "2026-12-19", 20000, gain=6000, situation="couple")
    assert r2["impot_revenu"] == 0


def test_cto():
    r = engine.simulate_withdrawal("cto", "2024-01-01", "2026-12-19", 3000, gain=1000)
    assert r["total_impots"] == pytest.approx(314.0)


def test_compare_envelopes():
    r = engine.compare_envelopes(10000, 10, 0.05)
    assert set(r["resultats"]) == {"pea", "assurance_vie", "cto"}
    assert r["meilleure_enveloppe_net"] == "pea"


def test_params_sources_exist_and_contain_value():
    chunks = {}
    with open(config.path("chunks"), encoding="utf-8") as f:
        for line in f:
            c = json.loads(line)
            chunks[c["chunk_id"]] = c["text"]
    for group in engine.params().values():
        for name, p in group.items():
            assert p["source"] in chunks, f"{name}: source {p['source']} absente du corpus"
            assert p["text"] in chunks[p["source"]], f"{name}: « {p['text']} » absent de {p['source']}"
