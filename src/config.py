"""Chargement de config.yaml et chemins absolus du projet."""
from pathlib import Path
import functools
import yaml

ROOT = Path(__file__).resolve().parent.parent


@functools.lru_cache(maxsize=1)
def load() -> dict:
    with open(ROOT / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def path(key: str) -> Path:
    return ROOT / load()["paths"][key]
