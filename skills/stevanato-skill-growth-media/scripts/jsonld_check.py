#!/usr/bin/env python3
"""Prova de JSON-LD: acusa o documento que não parseia, com `@context` fora de schema.org, com FAQPage ou Product incompleto ou com marcador de molde.
Não confere se cada propriedade existe no schema.org nem se o valor tem lastro.

Uso: jsonld_check.py ARQUIVO [ARQUIVO ...]
  .json e .jsonld: o arquivo é 1 documento | outra extensão: cada bloco <script type="application/ld+json"> é 1 documento.
FALHA: JSON não parseia | `@context` sem URL de host schema.org | FAQPage sem `mainEntity` ou com item que não é Question com
  `name` e `acceptedAnswer.text` (lista de Answer: `text` em cada) | Product sem `name` | sobra de marcador {{...}} | arquivo sem bloco JSON-LD.
  `@type` vale como termo (`FAQPage`) ou IRI (`https://schema.org/FAQPage`, `schema:FAQPage`).
Saída: 1 linha de resumo "jsonld_check: N documento(s), M FALHA" e até 40 achados "FALHA <arquivo>:<linha inicial>: <motivo>".
Exit: 0 sem FALHA | 1 com FALHA | 2 uso ou arquivo ilegível. Nunca lê stdin.
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

BLOCO = re.compile(r"<script\b[^>]*\btype\s*=\s*[\"']?application/ld\+json[\"']?[^>]*>(.*?)</script\s*>", re.I | re.S)
MARCADOR = re.compile(r"\{\{[^{}]*\}\}")


def cheio(v):
    return isinstance(v, str) and bool(v.strip())


def tipos(no):
    t = no.get("@type")
    return [str(x).rsplit("/", 1)[-1].rsplit(":", 1)[-1] for x in (t if isinstance(t, list) else [t])]


def schema_org(ctx):
    """True se algum texto do `@context` é URL de host schema.org."""
    textos = [ctx] if isinstance(ctx, str) else [x for n in nos(ctx) for x in n.values()] + (ctx if isinstance(ctx, list) else [])
    return any(isinstance(x, str) and (urlsplit(x).hostname or "") in ("schema.org", "www.schema.org") for x in textos)


def nos(v):
    """Todo objeto do documento, em qualquer profundidade."""
    if isinstance(v, dict):
        yield v
        v = list(v.values())
    if isinstance(v, list):
        for x in v:
            yield from nos(x)


def motivos(texto):
    """Motivos de FALHA de 1 documento JSON-LD; lista vazia = passa."""
    marcadores = sorted(set(MARCADOR.findall(texto)))
    out = ["sobra marcador " + ", ".join(marcadores)] if marcadores else []
    try:
        doc = json.loads(texto)
    except ValueError as e:
        return [f"JSON não parseia ({e})"] + out
    for topo in doc if isinstance(doc, list) and doc else [doc]:
        if not isinstance(topo, dict) or not schema_org(topo.get("@context")):
            out.append("`@context` sem `schema.org`")
            break
    for no in nos(doc):
        if "FAQPage" in tipos(no):
            itens = no.get("mainEntity") or []
            itens = itens if isinstance(itens, list) else [itens]
            if not itens:
                out.append("`FAQPage` sem `mainEntity`")
            for i, q in enumerate(itens, 1):
                resp = q.get("acceptedAnswer") if isinstance(q, dict) else None
                resps = resp if isinstance(resp, list) and resp else [resp]
                if not (isinstance(q, dict) and "Question" in tipos(q) and cheio(q.get("name")) and all(isinstance(x, dict) and cheio(x.get("text")) for x in resps)):
                    out.append(f"`FAQPage`: item {i} de `mainEntity` não é `Question` com `name` e `acceptedAnswer.text`")
        if "Product" in tipos(no) and not cheio(no.get("name")):
            out.append("`Product` sem `name`")
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__, file=sys.stdout if argv else sys.stderr)
        return 0 if argv else 2
    docs, falhas = 0, []
    for arq in argv:
        try:
            texto = Path(arq).read_text(encoding="utf-8")
        except (OSError, ValueError) as e:
            print(f"jsonld_check: arquivo ilegível: {arq}: {e}", file=sys.stderr)
            return 2
        if Path(arq).suffix.lower() in (".json", ".jsonld"):
            blocos = [(1, "", texto)]
        else:
            blocos = [(texto.count("\n", 0, b.start()) + 1, f"bloco {i}: ", b.group(1)) for i, b in enumerate(BLOCO.finditer(texto), 1)]
            if not blocos:
                falhas.append(f'FALHA {arq}:1: nenhum bloco <script type="application/ld+json">')
        docs += len(blocos)
        falhas += [f"FALHA {arq}:{linha}: {onde}{m}" for linha, onde, b in blocos for m in motivos(b)]
    print(f"jsonld_check: {docs} documento(s), {len(falhas)} FALHA")
    for f in falhas[:40]:
        f = " ".join(f.splitlines())
        print(f if len(f) <= 300 else f[:297] + "...")
    if len(falhas) > 40:
        print(f"+{len(falhas) - 40} -> corrija os listados e repita.")
    return 1 if falhas else 0


if __name__ == "__main__":
    for stream in sys.stdout, sys.stderr:
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")  # motivo: caminho e marcador com acento quebrariam a escrita em locale sem UTF-8
    sys.exit(main(sys.argv[1:]))
