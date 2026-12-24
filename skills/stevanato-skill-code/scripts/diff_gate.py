#!/usr/bin/env python3
"""Gate de fecho do lote de código: acusa o que o diff prova, sem reler o código.

Uso: diff_gate.py [ARQUIVO...]
  sem ARQUIVO: linhas adicionadas contra o HEAD e arquivos novos
  com ARQUIVO: o arquivo inteiro (uso fora de git)
Saída: 1 linha de resumo e até 40 achados (stderr se só REVISE).
Exit: 0 sem FALHA | 1 com FALHA | 2 em erro de uso, de git ou inesperado.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

# contorno: só lê as extensões abaixo, acrescente a linguagem quando o repo usar outra
TOKEN = {ext: tok for tok, exts in (
    ("#", ".py .sh .rb"),
    ("//", ".js .jsx .mjs .cjs .ts .tsx .go .rs .c .cpp .h .hpp .java .php"),
    ("--", ".sql"),
    (";", ".ahk"),
) for ext in exts.split()}
LINE = {"#": r"(?:^|\s)#", "//": r"(?<![:\\/])//", "--": r"(?<!-)--", ";": r"(?:^|\s);"}
BLOCK = r"|/\*|^\s*\*(?=[\s/*]|$|TODO|FIXME)"
MARK = {"#": LINE["#"], "//": LINE["//"] + BLOCK, "--": LINE["--"] + BLOCK, ";": LINE[";"] + BLOCK}
DOCS = {"CLAUDE.md", "AGENTS.md", "GEMINI.md", "SKILL.md"}
MANIFEST = re.compile(r"package\.json|pyproject\.toml|requirements.*\.txt|Cargo\.toml|go\.mod|Gemfile|composer\.json")
TEST = re.compile(r"(^|/)(tests?|__tests__|spec)/|[._](test|spec)\.|(^|/)test_[^/]+$")
QUOTED = re.compile(r'"(?:\\.|[^"\\])*"|(?<!\w)(?:[rRbBfFuU]{1,2})?\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`')
# motivo: no AutoHotkey o escape é a crase, e a barra invertida antes da aspa fecha a string
QUOTED_AHK = re.compile(r'"(?:`.|[^"`])*"|\'(?:`.|[^\'`])*\'')
PREFIX = re.compile(r"(motivo|invariante|custo|contorno|BRIEF):")
DIRECTIVE = re.compile(r"[!/]|@Ahk2Exe|noqa|nosec|type:|pylint|pyright|pragma|mypy|ruff|fmt:|isort|shellcheck|eslint|biome|prettier|rubocop|@ts-|istanbul|c8 |go:|\+build|nolint|SPDX|Copyright|-\*-|frozen_string_literal", re.I)
NOUN = r"(code|file|function|class|method|implementation|component|logic|import)s?|c[oó]digos?|arquivos?|funç[ãõ][oe]s?|classes?|m[eé]todos?|implementaç[ãõ][oe]s?|componentes?|l[oó]gica"
DET = r"existing|rest of( the)?|remaining|unchanged|omitted|same|previous|other|(resto|restante) d[oa]s?|demais"
AUX = r"is|are|was|were|be|remains?|stays?|kept|left|here|still|the|same|all|and|permanecem?|ficam?|seguem?|est[aá]|est[aã]o|[eé]|s[aã]o|aqui"
OPEN = r"(?:[(\[<]\s*)?"
ELISION = (
    rf"^\s*(?:\{{\s*)?(?:(#|//|--|/\*+)\s*{OPEN}(\.\.\.|…)(?!\.)\W*$"
    rf"|(#|//|--|/\*+|\*)\s*{OPEN}(?:(\.\.\.|…)\s*{OPEN}(the )?(({DET})\b|(({DET})\s+)?({NOUN})\b|more\b|etc\b|\d+ more\b)"
    rf"|(the |[oa]s? )?({DET})\s+({NOUN})\b(?:\s+(?:{AUX}))*\s+(unchanged|omitted|as before|inalterad[oa]s?|omitid[oa]s?)\b\W*$))"
)
RULES = (
    ("FALHA", "placeholder", "comentário", re.compile(r"\b(TODO|FIXME)\b")),
    ("FALHA", "elisão", "código", re.compile(ELISION, re.I)),
    ("REVISE", "stub", "bruto", re.compile(r"NotImplementedError|not implemented|unimplemented!\(|todo!\(", re.I)),
    ("REVISE", "teste pulado ou focado", "teste", re.compile(r"\.(skip|only)\(|@(pytest\.mark\.|unittest\.)?skip|@(Disabled|Ignore)\b|#\[ignore\]|(?<![.\w])(xit|xtest|xdescribe|fit|fdescribe)\(|\bt\.Skip(f|Now)?\(")),
)


def scan(path, lines):
    """Achados de 1 arquivo; lines = [(número, texto)] das linhas novas."""
    tok, out = TOKEN.get(Path(path).suffix), []
    for n, raw in lines if tok else ():
        raw = raw[:5000]  # custo: QUOTED é quadrático em linha longa com aspa sem fecho; o que passa de 5000 caracteres fica sem leitura
        code = (QUOTED_AHK if tok == ";" else QUOTED).sub("", raw)
        mark = re.search(MARK[tok], code)
        alvos = {"bruto": raw, "comentário": code[mark.start():] if mark else ""}
        if tok == ";":  # motivo: ";[...a]" é código válido em JavaScript, então só o .ahk lê ";" como comentário
            alvos["código"] = re.sub(r"(^|\s);", r"\1//", code)
        hits = [(nivel, rotulo) for nivel, rotulo, alvo, rx in RULES
                if (alvo != "teste" or TEST.search(path)) and rx.search(alvos.get(alvo, code))]
        comment = re.search(LINE[tok] + "(.*)", code)
        body = comment.group(1).strip() if comment else ""
        if not hits and body and not PREFIX.match(body) and not DIRECTIVE.match(body):
            hits = [("REVISE", "comentário sem prefixo")]
        out += [f"{nivel} {path}:{n} {rotulo}: {raw.strip()[:80]}" for nivel, rotulo in hits]
    return out


def parse(diff):
    """Diff unificado -U0 -> {arquivo: [(número, linha adicionada)]}."""
    # contorno: caminho com aspas, tab ou barra invertida vem entre aspas no diff e fica fora, trate com ast.literal_eval se um repo tiver
    added, path, hunk, n = {}, None, False, 0
    for line in diff.split("\n"):
        if line.startswith("diff "):
            path, hunk = None, False
        elif not hunk and line.startswith("+++ b/"):
            path = line[6:].rstrip("\t")
            added[path] = []
        elif path and line.startswith("@@"):
            m = re.match(r"@@ -\S+ \+(\d+)", line)
            hunk, n = bool(m), int(m.group(1)) if m else 0
        elif hunk and line.startswith("+"):
            added[path].append((n, line[1:]))
            n += 1
    return added


def read(path):
    return list(enumerate(Path(path).read_text(errors="replace").split("\n"), 1))


def nlines(text):
    # motivo: arquivo sem quebra final tem 1 linha a mais do que o wc -l conta, igual ao doc_gate
    return text.count("\n") + (not text.endswith("\n") and text != "")


def die(msg):
    print(f"diff_gate: {msg}", file=sys.stderr)
    sys.exit(2)


def git(*args, check=True):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, encoding="utf-8", errors="surrogateescape")
    if check and r.returncode:
        die(f"git {args[0]} falhou: {r.stderr.strip()}")
    return r


def main(argv):
    sys.stdout.reconfigure(errors="replace")
    new, head = [], False
    if argv:
        if missing := [p for p in argv if not Path(p).is_file()]:
            die("arquivo inexistente: " + ", ".join(missing))
        added = {p: read(p) for p in argv}
    else:
        top = git("rev-parse", "--show-toplevel", check=False)
        if top.returncode:
            die("sem repositório git aqui; passe ARQUIVO...")
        os.chdir(top.stdout.rstrip("\n"))
        head = git("rev-parse", "-q", "--verify", "HEAD", check=False).returncode == 0
        added = parse(git("diff", "--no-color", "--no-ext-diff", "--src-prefix=a/", "--dst-prefix=b/", "-U0", "HEAD").stdout) if head else {}
        staged = git("diff", "--name-only", "--diff-filter=A", "-z", "HEAD").stdout if head else ""
        new = [p for p in (staged + git("ls-files", "-z", "--others", "--exclude-standard", *([] if head else ["--cached"])).stdout).split("\0") if p]
        added.update({p: read(p) if Path(p).suffix in TOKEN and Path(p).is_file() else [] for p in new if p not in added})
    out = [f for p, lines in added.items() for f in scan(p, lines)]
    for p in added:
        if Path(p).name in DOCS and Path(p).is_file() and (n := nlines(Path(p).read_bytes().decode("utf-8", "replace"))) >= 100:
            had = head and nlines(git("show", f"HEAD:{p}", check=False).stdout) >= 100
            out.append(f"REVISE {p}:{n} arquivo de instrução já tinha >= 100 linhas" if had else f"FALHA {p}:{n} arquivo de instrução com >= 100 linhas")
    if manifests := [p for p in added if MANIFEST.fullmatch(Path(p).name)]:
        out.append("REVISE manifesto alterado: " + ", ".join(manifests))
    if new:
        out.append(f"REVISE arquivo novo ({len(new)}): " + ", ".join(new[:10]))
    fails = sum(f.startswith("FALHA") for f in out)
    unread = sorted({Path(p).suffix or Path(p).name for p in added if Path(p).suffix not in TOKEN})
    print(f"diff_gate: {len(added)} arquivos | FALHA {fails} | REVISE {len(out) - fails}" + (f" | sem leitura: {' '.join(unread)}" if unread else ""))
    canal = sys.stdout if fails else sys.stderr
    for f in sorted(out)[:40]:
        print(f, file=canal)
    if len(out) > 40:
        print(f"+{len(out) - 40} achados", file=canal)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Exception as e:  # invariante: exit 1 significa só FALHA; erro inesperado sai como 2
        die(f"{type(e).__name__}: {e}")
