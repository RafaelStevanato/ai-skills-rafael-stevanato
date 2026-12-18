#!/usr/bin/env python3
"""Consulta por tema e trecho de título. Sem trechos, lista só os títulos."""
import sys
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit("uso: rcd.py TEMA [TRECHO ...]")

sys.stdout.reconfigure(encoding="utf-8")
tema, *termos = sys.argv[1:]
base = "rcd-" + tema
faltam = set(termos)
linhas = []
for arq in sorted((Path(__file__).resolve().parents[1] / "references").glob("rcd-*.md")):
    if arq.stem in {"rcd-auditoria", "rcd-diagnostico-lp"}:
        continue
    if arq.stem != base and not arq.stem.startswith(base + "-"):
        continue
    cabecalho, *itens = arq.read_text(encoding="utf-8").split("\n## ")
    achados = []
    for item in itens:
        titulo = item.split("\n", 1)[0]
        if not termos:
            achados.append(titulo)
        elif trechos := {t for t in termos if t.strip() and t.casefold() in titulo.casefold()}:
            faltam -= trechos
            achados.append("## " + item.rstrip())
    if achados:
        linhas.extend([arq.name, cabecalho if termos else cabecalho.splitlines()[1], *achados])
if not linhas or faltam:
    sys.exit("sem resultado: " + (", ".join(sorted(faltam)) or tema) + " -> confira o tema e liste os títulos")
print("\n".join(linhas))
