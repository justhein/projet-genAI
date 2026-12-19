"""Client minimal pour l'API /api/chat et /api/embed d'Ollama (sans SDK).

Chaque appel renvoie le texte, les éventuels appels d'outils, les tokens et la latence, pour que
l'évaluation puisse additionner le coût de tous les appels d'une même demande.
"""
import time
from dataclasses import dataclass, field

import requests

from src import config


@dataclass
class Usage:
    prompt_tokens: int = 0
    completion_tokens: int = 0
    latency_s: float = 0.0
    calls: int = 0

    def add(self, other: "Usage"):
        self.prompt_tokens += other.prompt_tokens
        self.completion_tokens += other.completion_tokens
        self.latency_s += other.latency_s
        self.calls += other.calls


@dataclass
class ChatResult:
    text: str
    tool_calls: list = field(default_factory=list)
    message: dict = field(default_factory=dict)  # message brut de l'assistant, à remettre dans l'historique
    usage: Usage = field(default_factory=Usage)


def _host() -> str:
    return config.load()["llm"]["host"]


def chat(messages: list[dict], tools: list[dict] | None = None, seed: int = 1,
         temperature: float | None = None, model: str | None = None) -> ChatResult:
    cfg = config.load()["llm"]
    body = {
        "model": model or cfg["model"],
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": cfg["temperature"] if temperature is None else temperature,
            "seed": seed,
            "num_ctx": cfg["num_ctx"],
            "num_predict": cfg["max_tokens"],
        },
    }
    if tools:
        body["tools"] = tools
    t0 = time.perf_counter()
    r = requests.post(f"{_host()}/api/chat", json=body, timeout=600)
    r.raise_for_status()
    data = r.json()
    latency = time.perf_counter() - t0
    msg = data.get("message", {})
    usage = Usage(
        prompt_tokens=data.get("prompt_eval_count", 0) or 0,
        completion_tokens=data.get("eval_count", 0) or 0,
        latency_s=latency,
        calls=1,
    )
    return ChatResult(text=msg.get("content", "") or "", tool_calls=msg.get("tool_calls") or [],
                      message=msg, usage=usage)


def embed(texts: list[str], model: str | None = None, batch: int = 32) -> list[list[float]]:
    model = model or config.load()["embedding"]["model"]
    out = []
    for i in range(0, len(texts), batch):
        r = requests.post(f"{_host()}/api/embed", json={"model": model, "input": texts[i:i + batch]}, timeout=600)
        r.raise_for_status()
        out.extend(r.json()["embeddings"])
    return out
