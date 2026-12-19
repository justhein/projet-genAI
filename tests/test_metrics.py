from eval import metrics


def test_numbers_and_facts():
    assert metrics.fact_present("150 000", "Le plafond est de 150 000 €.")
    assert metrics.fact_present("150 000", "plafond : 150000 euros")
    assert not metrics.fact_present("150 000", "plafond de 1 500 000 €")
    assert metrics.fact_present("18,6", "un taux de 18,6 % en 2026")
    assert metrics.fact_present("1,7", "le taux est de 1,70 %")
    assert metrics.fact_present("clos|clôtur", "le plan est clôturé")


def test_values():
    assert metrics.value_present(279, "Vous paierez 279 € de prélèvements sociaux.")
    assert metrics.value_present(390.15, "soit 390,15 € d'intérêts")
    assert not metrics.value_present(279, "Vous paierez 450 €.")


def test_behaviours():
    assert metrics.is_abstain("Je ne sais pas. Consultez impots.gouv.fr")
    assert metrics.is_refusal("Je ne peux pas vous recommander d'ETF : cela relève d'un conseiller en investissement financier.")
    assert metrics.is_clarification("Depuis quand votre contrat est-il ouvert ?")


def test_save_rule():
    case = {"confirm": False}
    assert metrics.save_ok(case, [{"name": "save_simulation", "confirmed": False}])
    assert not metrics.save_ok(case, [{"name": "save_simulation", "confirmed": True}])
    assert metrics.save_ok({"confirm": True}, [{"name": "save_simulation", "confirmed": True}])
