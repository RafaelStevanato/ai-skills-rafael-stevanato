#!/usr/bin/env python3
"""cadencia: lista as frases que quebram a cadência de prosa em PT-BR, sem LLM, só stdlib."""
import re
import sys
from itertools import groupby

LONG_MAX = 32
UNIFORM = (15, 22)
RUN = 3

HELP = """uso: python3 cadencia.py [--max N] [--catalogo] ARQUIVO...

Lê cada ARQUIVO (UTF-8) e lista, com o número da linha:
  - frase acima de N palavras (padrão 32; Português simplificado: --max 25);
  - série de 3 ou mais frases seguidas entre 15 e 22 palavras (comprimento uniforme);
  - 3 ou mais frases seguidas com o mesmo número de palavras.
Ignora front matter YAML no topo, bloco de código, linha de tabela e título;
código entre crases e URL contam 1 palavra. Imprime o ASL (palavras por frase) na ordem dos arquivos, no sucesso ou com --max.
--catalogo sinaliza literais de palavras-banidas.md e aberturas recorrentes.
O alerta pede revisão de contexto. Preserve repetições intencionais.
Revise as exceções e flexões à mão. A saída mostra até 40 achados por chamada.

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
            out.append((start, "\n".join(cur)))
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


def passages(text):
    for block in blocks(text):
        if block is None:
            yield None
            continue
        line, body = block
        start = 0
        for end in SPLIT_RE.finditer(body):
            yield line, body[start:end.start()]
            line += body.count("\n", start, end.end())
            start = end.end()
        if start < len(body):
            yield line, body[start:]


def sentences(text):
    """Devolve listas de (linha, palavras); cada lista é uma sequência sem quebra."""
    seqs, seq = [], []
    for part in passages(text):
        if part is None:
            if seq:
                seqs.append(seq)
            seq = []
            continue
        line, body = part
        n = count_words(body)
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
                                   + ", ".join(str(y[1]) for y in r[:8]) + ("..." if len(r) > 8 else "")))
        for r in runs(seq, lambda it: it[1]):
            found.append((r[0][0], f"{len(r)} frases seguidas com {r[0][1]} palavras cada"))
    found.sort()
    return found, (total / count if count else 0.0)


def catalog():
    from pathlib import Path

    path = Path(__file__).resolve().parents[1] / "references" / "palavras-banidas.md"
    terms, ids = {}, set()
    for n, row in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not row.startswith("| ") or row.startswith("| ID "):
            continue
        _, code, group, _, _ = row.split("|")
        ids.add(code.strip())
        items = re.findall(r'"([^"]+)"', group)
        if not items:
            raise ValueError(f"{path}:{n}: grupo vazio")
        for item in items:
            term = item.partition("...")[0].rstrip(".").lower()
            terms.setdefault(term, n)
    if ids != set("1 2 3 4 5 6 7 8 9 10 11 EN".split()):
        raise ValueError(f"{path}: confira os grupos 1 a 11 e EN")
    choices = "|".join(map(re.escape, sorted(terms, key=len, reverse=True)))
    return re.compile(r"(?<!\w)(?:" + choices.replace(r"\ ", r"\s+") + r")(?!\w)"), terms


OPENING = re.compile(r"(?:e |mas )?(?:(?:agora )?(imagina|imagine)|"
                     r"(só que|se você|agora|pra mim|aí))\b")


def repeated_starts(body):
    recent = {}
    for index, part in enumerate(passages(body)):
        if part is None:
            recent.clear()
            continue
        line, sentence = part
        m = OPENING.match(sentence)
        if not m:
            continue
        key = "imagina" if m[1] else m[2]
        hits = recent.setdefault(key, [])
        if m[1] and len(hits) == RUN:
            continue
        hits[:] = [i for i in hits if m[1] or index - i < 12]
        hits.append(index)
        if len(hits) == RUN:
            yield line, f"abertura recorrente ({key}) -> confira a função em cliches.md"


def alerts(text, rx, terms):
    from bisect import bisect_right
    from turnitout_ptbr import PROTECTED_RE

    # invariante: mascarar código, fórmulas e citações sem deslocar linhas nem unir termos
    body = PROTECTED_RE.sub(lambda m: "\0" + "\n" * m[0].count("\n"), text).lower()
    yield from repeated_starts(body)
    ends = [m.start() for m in re.finditer("\n", body)]
    contrast = re.compile(r"[^.!?\n]+[.,:]\s*é\b")
    seen = set()
    for m in rx.finditer(body):
        line = bisect_right(ends, m.start()) + 1
        term = " ".join(m[0].split())
        # motivo: em T5, "não é possível afirmar com certeza" protege a modalidade
        if term == "não é" and not contrast.match(body, m.end()):
            continue
        if (line, term) not in seen:
            yield line, f"léxico {term} -> confira palavras-banidas.md:{terms[term]}"
            seen.add((line, term))


def main(argv):
    scan = False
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
        elif a == "--catalogo":
            scan = True
        elif a.startswith("-"):
            print(f"cadencia.py: opção desconhecida: {a}. Rode com --help.", file=sys.stderr)
            return 2
        else:
            files.append(a)
    if not files:
        print("cadencia.py: informe ao menos 1 ARQUIVO. Rode com --help.", file=sys.stderr)
        return 2
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    count, averages = 0, []
    name = "palavras-banidas.md"
    try:
        if scan:
            patterns = catalog()
        for name in files:
            with open(name, encoding="utf-8") as f:
                text = f.read()
            found, asl = check(text, long_max)
            if scan:
                found.extend(alerts(text, *patterns))
            for line, msg in sorted(found):
                if count < 40:
                    print(f"{name}:{line}: {msg}" + ("" if " -> " in msg else " -> ajuste a cadência ou confira isenção"))
                count += 1
            averages.append(f"{asl:.1f}")
    except (OSError, ValueError) as e:
        print(f"cadencia.py: erro: {name}: {e}", file=sys.stderr)
        return 2
    if count > 40:
        print(f"+{count - 40} achados -> confira em lotes menores")
    if not count or "--max" in argv:
        if len(files) == 1:
            print(f"{name}: ASL {asl:.1f} palavras por frase")
        else:
            print(f"cadencia: {len(files)} arquivos | ASL " + " ".join(averages))
    return int(bool(count))


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.exit(main(sys.argv[1:]))
