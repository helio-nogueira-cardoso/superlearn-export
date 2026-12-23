#!/usr/bin/env python3
"""Confere JSON, pares .md/.json, links internos e fontes citadas."""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main():
    erros, lousas = [], 0
    for trilha in sorted((RAIZ / "trilhas").iterdir()):
        fontes = {f["id"] for f in json.loads((trilha / "fontes.json").read_text(encoding="utf-8"))["fontes"]}
        json.loads((trilha / "topicos.json").read_text(encoding="utf-8"))
        for arq in sorted((trilha / "lousas").glob("*/*.json")):
            lousa = json.loads(arq.read_text(encoding="utf-8"))
            lousas += 1
            if lousa["codigo"] != arq.stem or not arq.with_suffix(".md").is_file():
                erros.append(f"{arq}: código ou par .md")
            for ref in lousa["fontes_por_trecho"]:
                if ref["id_arquivo"].split(":")[0] not in fontes:
                    erros.append(f"{arq}: fonte {ref['id_arquivo']} fora do catálogo")
    for md in RAIZ.rglob("*.md"):
        for alvo in re.findall(r"(?<!\\)\]\((?!https?:|<|#|mailto:)([^)#\s]+)", md.read_text(encoding="utf-8")):
            if not (md.parent / alvo).exists():
                erros.append(f"{md}: link quebrado {alvo}")
    print(f"{lousas} lousas conferidas, {len(erros)} problema(s)")
    for e in erros[:50]:
        print(" -", e)
    return bool(erros)


if __name__ == "__main__":
    sys.exit(main())
