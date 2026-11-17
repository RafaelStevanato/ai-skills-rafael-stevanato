#!/usr/bin/env python3
"""cadencia: lista as frases que quebram a cadência de prosa em PT-BR, sem LLM, só stdlib."""
import re
import sys
from itertools import groupby

LONG_MAX = 32
UNIFORM = (15, 22)
RUN = 3

HELP = """uso: python3 cadencia.py [--max N] ARQUIVO...

Lê cada ARQUIVO (UTF-8) e lista, com o número da linha:
  - frase acima de N palavras (padrão 32; Português simplificado: --max 25);
  - série de 3 ou mais frases seguidas entre 15 e 22 palavras (comprimento uniforme);
  - 3 ou mais frases seguidas com o mesmo número de palavras.
Ignora front matter YAML no topo, bloco de código, linha de tabela e título;
código entre crases e URL contam 1 palavra. Imprime o ASL (palavras por frase) de cada arquivo.

Saída: 0 = nada listado | 1 = há frase listada | 2 = uso inválido ou arquivo ilegível.
Não grava nada."""

FENCE_RE = re.compile(r"^\s*(```|~~~)")
LIST_RE = re.compile(r"^\s*(?:[-*+>]|\d+[.)])\s+")
CODE_SPAN_RE = re.compile(r"`[^`]*`")
URL_RE = re.compile(r"https?://\S+")
# motivo: o ponto só fecha frase seguido de espaço; "4.8" e "v1.2" ficam inteiros
SPLIT_RE = re.compile(r"(?<=[.!?\u2026])[\"')\]]*\s+")
WORD_RE = re.compile(r"[^\W_]+(?:[-'.,/][^\W_]+)*")


def blocks(text):
    """Devolve (linha, texto) de cada bloco de prosa e None onde a sequência quebra."""
    lines = text.split("\n")
    i = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() in ("---", "..."):
                i = j + 1
                break
    fence = None
    cur, start = [], 0
    out = []

    def flush(brk=False):
        nonlocal cur
        if cur:
            out.append((start, " ".join(cur)))
            cur = []
        if brk:
            out.append(None)

    for n in range(i, len(lines)):
        line = lines[n]
        m = FENCE_RE.match(line)
        if fence:
            if m and m.group(1) == fence:
                fence = None
            continue
        if m:
            fence = m.group(1)
            flush(True)
            continue
        s = line.strip()
        if not s:
            flush()
        elif s.startswith("|") or s.startswith("#"):
            flush(True)
        elif LIST_RE.match(line):
            flush(True)
            out.append((n + 1, LIST_RE.sub("", line, count=1)))
            out.append(None)
        else:
            if not cur:
                start = n + 1
            cur.append(s)
    flush()
    return out


def count_words(sentence):
    s = URL_RE.sub(" X ", CODE_SPAN_RE.sub(" X ", sentence))
    return len(WORD_RE.findall(s))


def sentences(text):
    """Devolve listas de (linha, palavras); cada lista é uma sequência sem quebra."""
    seqs, seq = [], []
    for b in blocks(text):
        if b is None:
            if seq:
                seqs.append(seq)
            seq = []
            continue
        line, body = b
        for part in SPLIT_RE.split(body):
            n = count_words(part)
            if n:
                seq.append((line, n))
    if seq:
        seqs.append(seq)
    return seqs


def runs(seq, key):
    """Séries de RUN ou mais itens seguidos com a mesma chave verdadeira."""
    return [g for k, g in ((k, list(g)) for k, g in groupby(seq, key)) if k and len(g) >= RUN]


def check(text, long_max=LONG_MAX):
    """Devolve (achados, asl); cada achado é (linha, mensagem)."""
    lo, hi = UNIFORM
    found, total, count = [], 0, 0
    for seq in sentences(text):
        for line, n in seq:
            total += n
            count += 1
            if n > long_max:
                found.append((line, f"{n} palavras (acima de {long_max})"))
        for r in runs(seq, lambda it: lo <= it[1] <= hi):
            found.append((r[0][0], f"{len(r)} frases seguidas entre {lo} e {hi} palavras: "
                                   + ", ".join(str(y[1]) for y in r)))
        for r in runs(seq, lambda it: it[1]):
            found.append((r[0][0], f"{len(r)} frases seguidas com {r[0][1]} palavras cada"))
    found.sort()
    return found, (total / count if count else 0.0)


def main(argv):
    long_max, files = LONG_MAX, []
    it = iter(argv)
    for a in it:
        if a in ("-h", "--help"):
            print(HELP)
            return 0
        if a == "--max":
            v = next(it, "")
            if not v.isdigit() or int(v) < 1:
                print("cadencia.py: --max pede um inteiro positivo", file=sys.stderr)
                return 2
            long_max = int(v)
        elif a.startswith("-"):
            print(f"cadencia.py: opção desconhecida: {a}. Rode com --help.", file=sys.stderr)
            return 2
        else:
            files.append(a)
    if not files:
        print("cadencia.py: informe ao menos 1 ARQUIVO. Rode com --help.", file=sys.stderr)
        return 2
    rc = 0
    for name in files:
        try:
            with open(name, encoding="utf-8") as f:
                text = f.read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"cadencia.py: erro: {name}: {e}", file=sys.stderr)
            return 2
        found, asl = check(text, long_max)
        for line, msg in found:
            print(f"{name}:{line}: {msg}")
        print(f"{name}: ASL {asl:.1f} palavras por frase")
        if found:
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
