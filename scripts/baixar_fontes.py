#!/usr/bin/env python3
"""Baixa as fontes de uma trilha nos sites de origem e compara com o hash registrado.

Uso: baixar_fontes.py TRILHA [--fonte ID ...]
Respeite a licença de cada fonte (FONTES.md). Páginas web mudam com frequência; hash diferente não é erro.
"""
import argparse
import hashlib
import json
import re
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("trilha", choices=sorted(d.name for d in (RAIZ / "trilhas").iterdir()))
    p.add_argument("--fonte", nargs="*", help="IDs das fontes; sem isto, baixa todas")
    a = p.parse_args()
    fontes = json.loads((RAIZ / "trilhas" / a.trilha / "fontes.json").read_text(encoding="utf-8"))["fontes"]
    for f in fontes:
        if a.fonte and f["id"] not in a.fonte:
            continue
        for item in f["assets"]:
            if not item.get("url"):
                print(f"{f['id']}:{item['id']}: sem link público")
                continue
            nome = re.sub(r"[^\w.-]", "_", item["id"]) + (".pdf" if "pdf" in item.get("mime", "") else ".html")
            destino = RAIZ / "fontes-baixadas" / a.trilha / f["id"] / nome
            try:
                req = urllib.request.Request(item["url"], headers={"User-Agent": "Mozilla/5.0 (superlearn-export)"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    dados = r.read()
            except (OSError, ValueError) as e:
                print(f"{f['id']}:{item['id']}: falhou ({e})")
                continue
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(dados)
            igual = hashlib.sha256(dados).hexdigest() == item.get("sha256")
            print(f"{f['id']}:{item['id']}: {'igual ao consultado' if igual else 'baixado; difere da versão consultada'}")
            time.sleep(1)


if __name__ == "__main__":
    main()
