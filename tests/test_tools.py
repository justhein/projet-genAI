"""Le seul outil qui écrit (save_simulation) ne doit rien écrire sans confirmation explicite."""
from src import config
from src.tools import registry


def _no_search(_q):
    return {}


def test_save_refused_writes_nothing(tmp_path, monkeypatch):
    monkeypatch.setitem(config.load()["paths"], "recap_dir", str(tmp_path / "recap"))
    asked = []
    result, trace = registry.execute("save_simulation", {"title": "t", "simulation": {"x": 1}}, _no_search,
                                     lambda name, args: asked.append(name) or False)
    assert asked == ["save_simulation"]          # la confirmation a bien été demandée
    assert trace["confirmed"] is False and result["ok"] is False
    assert not (tmp_path / "recap").exists()     # rien n'a été écrit


def test_save_confirmed_writes(tmp_path, monkeypatch):
    monkeypatch.setitem(config.load()["paths"], "recap_dir", str(tmp_path / "recap"))
    result, trace = registry.execute("save_simulation", {"title": "t", "simulation": {"x": 1}}, _no_search,
                                     lambda name, args: True)
    assert trace["confirmed"] is True and result["ok"] is True
    assert (tmp_path / "recap" / "recapitulatif.md").exists()


def test_other_tools_never_ask_confirmation():
    asked = []
    registry.execute("simulate_withdrawal", {"envelope": "pea", "opening_date": "2021-03-15", "amount": 5000, "gain": 1500},
                     _no_search, lambda n, a: asked.append(n) or True)
    assert asked == []
