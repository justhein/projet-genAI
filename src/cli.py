"""Démo interactive : python -m src.cli --level 2 [--variant rerank] [--question "..."]"""
import argparse
import json

from src.levels.core import answer


def ask_confirmation(name: str, args: dict) -> bool:
    print(f"\n⚠️  L'assistant veut exécuter « {name} » : {json.dumps(args, ensure_ascii=False)[:300]}")
    return input("Confirmer l'enregistrement ? [o/N] ").strip().lower() in ("o", "oui", "y", "yes")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", type=int, default=2, choices=[0, 1, 2, 3])
    ap.add_argument("--variant", default="base", choices=["base", "rerank", "crag"])
    ap.add_argument("--question")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    questions = [args.question] if args.question else iter(lambda: input("\nQuestion (vide pour quitter) : "), "")
    for q in questions:
        r = answer(q, args.level, args.variant, args.seed, confirm_fn=ask_confirmation, verbose=True)
        print("\n" + r["answer"])
        if r["cited_ids"] or r["retrieved_ids"]:
            print("\nSources citées :", ", ".join(r["cited_ids"]) or "(aucune)")
        print(f"[{r['llm_calls']} appel(s) LLM, {r['prompt_tokens']}+{r['completion_tokens']} tokens, {r['latency_s']} s]")


if __name__ == "__main__":
    main()
