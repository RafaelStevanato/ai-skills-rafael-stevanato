#!/usr/bin/env python3
"""Gate de doc de instrução: acusa teto de linhas, caractere proibido e invariante ausente. Nunca altera arquivo.

Uso:
  doc_gate.py [--kernel] [--largura] [--invariantes ARQ] ALVO...   gate; ALVO = arquivo ou pasta (recursivo; pula .git, node_modules, __pycache__)
  doc_gate.py --literais ALVO...                       inventário: 1 literal por linha no stdout, sem repetir
  doc_gate.py --hook                                   hook PostToolUse: JSON no stdin
Teto: .md com 100 linhas ou mais = FALHA (conta como o wc -l, mais a última linha sem quebra final).
  Com --kernel (vale para todo ALVO da chamada), ou em CLAUDE.md ou AGENTS.md de pasta-ponto filha direta do $HOME:
  mais de 60 = FALHA.
--largura: falha acima de 300 caracteres fora de linha de tabela (começa com |), salvo licenças de terceiros.
Bytes: U+2014 U+2013 U+00A0 U+00AD U+200B U+200C U+200D U+2060 U+FEFF em todo arquivo UTF-8, menos LICENSE,
  LICENSE.txt e LICENSE-<ID SPDX>, nunca .md (cópia literal de terceiro); 1 FALHA por linha, com code point e contagem.
Codificação: .md que não decodifica em UTF-8 = FALHA (o teto não pode escapar por troca de codificação).
Invariantes: cada linha não vazia de ARQ tem de aparecer em pelo menos 1 ALVO (o próprio ARQ não conta); ausente = FALHA.
  Ponta do literal que é letra, dígito ou _ casa só em fronteira de palavra ("ref" não casa em "references").
Literais: conteúdo de cada crase simples, de cada par de aspas duplas e de cada alvo de link ](alvo), e cada linha
  não vazia de bloco cercado; arquivo que não decodifica em UTF-8 fica fora e a contagem sai no stderr.
Saída: 1ª linha `doc_gate: N arquivos | FALHA n`; depois `FALHA <arquivo>:<linha> <motivo>` por achado. Arquivo que não decodifica em UTF-8
  entra no resumo como `sem leitura: N` (só o .md gera FALHA).
Exit: 0 sem FALHA | 1 com FALHA | 2 em uso inválido, alvo inexistente ou erro inesperado.
--hook: confere tool_input.file_path só se for SKILL.md, CLAUDE.md, AGENTS.md, GEMINI.md ou arquivo de pasta de skill
  (alguma pasta-mãe tem SKILL.md): teto e codificação (só .md) e bytes. Com FALHA: resumo e até 40 achados (+N achados se houver corte) no stderr e exit 2.
  Sem FALHA, fora de escopo, JSON inválido, stdin vazio ou erro próprio: exit 0.
"""
import json
import os
import re
import sys
import threading
from pathlib import Path

# invariante: este arquivo passa no próprio gate; os 9 code points entram como inteiro, nunca como caractere nem escape
BAD = "".join(map(chr, (0x2014, 0x2013, 0x00A0, 0x00AD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF)))
KERNEL = {"CLAUDE.md", "AGENTS.md"}
ESCOPO = KERNEL | {"GEMINI.md", "SKILL.md"}
SKIP = {".git", "node_modules", "__pycache__"}
LICENCA = re.compile(r"LICENSE(\.txt)?|LICENSE-[A-Za-z0-9.+-]*[A-Za-z0-9+]")
LITERAL = re.compile(r'`([^`]+)`|"([^"]+)"|\]\(([^)\s]+)\)')


def die(msg):
    print(f"doc_gate: {msg}", file=sys.stderr)
    sys.exit(2)


def ler(p):
    """Texto do arquivo, ou None se ele não decodifica em UTF-8."""
    try:
        return Path(p).read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        return None


def confere(p, text, kernel=False, largura=False):
    """Achados de 1 arquivo: teto (só .md) e caractere proibido por linha."""
    a = Path(os.path.abspath(p))
    kernel = kernel or (a.name in KERNEL and a.parent.name.startswith(".") and a.parent.parent == Path.home())
    # motivo: arquivo sem quebra final tem 1 linha a mais do que o wc -l conta
    n, teto = text.count("\n") + (not text.endswith("\n") and text != ""), 60 if kernel else 99
    out = [f"FALHA {p}:{n} teto: {n} linhas (máximo {teto})"] if a.suffix.lower() == ".md" and n > teto else []
    for i, line in enumerate(() if LICENCA.fullmatch(a.name) and a.suffix.lower() != ".md" else text.split("\n"), 1):
        if largura and not line.startswith("|") and (n := len(line.rstrip("\r"))) > 300:
            out.append(f"FALHA {p}:{i} largura: {n} caracteres (máximo 300)")
        if hits := [f"U+{ord(c):04X} x{line.count(c)}" for c in BAD if c in line]:
            out.append(f"FALHA {p}:{i} caractere proibido: {' '.join(hits)}")
    return out


def arquivos(alvos):
    out = []
    for a in alvos:
        if os.path.isdir(a):
            for root, dirs, names in os.walk(a):
                dirs[:] = sorted(d for d in dirs if d not in SKIP)
                out += [p for n in sorted(names) if (p := Path(root, n)).is_file()]
        elif os.path.isfile(a):
            out.append(Path(a))
        else:
            die(f"alvo inexistente: {a}")
    return list(dict.fromkeys(out))


def relato(n, out, mudos=0, corte=None):
    resumo = f"doc_gate: {n} arquivos | FALHA {len(out)}" + (f" | sem leitura: {mudos}" if mudos else "")
    return "\n".join([resumo, *out[:corte], *([f"+{len(out) - corte} achados"] if corte and len(out) > corte else [])])


def codificacao(p):
    return [f"FALHA {p}:1 codificação: não é UTF-8"] if Path(p).suffix.lower() == ".md" else []


def literais(paths):
    vistos, mudos = {}, 0
    for p in arquivos(paths):
        cerca, texto = False, ler(p)
        if texto is None:
            mudos += 1
            continue
        for line in texto.split("\n"):
            # contorno: só cerca de 3 crases alterna o bloco, trate ~~~ e cerca aninhada quando um doc de instrução usar
            if line.lstrip().startswith("```"):
                cerca = not cerca
            elif cerca:
                vistos[line.strip()] = None
            else:
                vistos.update((m.group(1) or m.group(2) or m.group(3), None) for m in LITERAL.finditer(line))
    sys.stdout.write("".join(k + "\n" for k in vistos if k.strip()))
    if mudos:
        print(f"doc_gate: sem leitura: {mudos}", file=sys.stderr)


def stdin_json():
    if sys.stdin.isatty():
        return None
    fd, dados = sys.stdin.fileno(), None

    def receber():
        nonlocal dados
        buf = bytearray()
        try:
            while bloco := os.read(fd, 65536):
                buf.extend(bloco)
                try:
                    dados = json.loads(buf)
                    return
                except ValueError:
                    continue
        except (OSError, RecursionError):
            return

    # motivo: select não aceita pipes no Windows e o host pode manter o stdin aberto sem EOF
    leitor = threading.Thread(target=receber, daemon=True)
    leitor.start()
    leitor.join(5)
    return dados


def hook():
    try:
        p = Path(os.path.abspath(stdin_json()["tool_input"]["file_path"]))
        if p.is_file() and (p.name in ESCOPO or any((d / "SKILL.md").is_file() for d in p.parents)):
            texto = ler(p)
            if out := (codificacao(p) if texto is None else confere(p, texto)):
                sys.stderr.reconfigure(encoding="utf-8", errors="replace")
                # custo: o stderr do hook volta ao contexto do modelo a cada escrita; a lista inteira sai pelo modo gate
                print(relato(1, out, corte=40), file=sys.stderr)
                return 2
    except Exception:  # invariante: defeito do próprio hook nunca trava a escrita; só FALHA vira exit 2
        pass
    return 0


def presente(lit, textos):
    # motivo: substring daria "th" ou "ref" como presentes em qualquer texto
    pre, pos = ("(?<!\\w)" if re.match(r"\w", lit) else ""), ("(?!\\w)" if re.search(r"\w$", lit) else "")
    rx = re.compile(pre + re.escape(lit) + pos)
    return any(lit in t and rx.search(t) for t in textos)


def main(argv):
    for s in sys.stdout, sys.stderr:
        s.reconfigure(encoding="utf-8", errors="replace")
    if argv[:1] == ["--literais"] and argv[1:]:
        return literais(argv[1:])
    kernel, largura = "--kernel" in argv, "--largura" in argv
    args, inv = [a for a in argv if a not in {"--kernel", "--largura"}], None
    if "--invariantes" in args:
        i = args.index("--invariantes")
        inv = args[i + 1:i + 2]
        del args[i:i + 2]
    if not args or inv == [] or any(a.startswith("-") for a in args):
        die("uso inválido\n\n" + __doc__.strip())
    textos = {p: ler(p) for p in arquivos(args)}
    lidos = {p: t for p, t in textos.items() if t is not None}
    out = [f for p, t in textos.items() for f in (codificacao(p) if t is None else confere(p, t, kernel, largura))]
    if inv:
        # motivo: inventário guardado dentro de um ALVO daria todo literal como presente
        alvos = [t for p, t in lidos.items() if not os.path.samefile(p, inv[0])]
        out += [f"FALHA invariante ausente: {lit}" for lit in Path(inv[0]).read_text(encoding="utf-8-sig").splitlines()
                if lit.strip() and not presente(lit, alvos)]
    print(relato(len(lidos), out, len(textos) - len(lidos)))
    sys.exit(1 if out else 0)


if __name__ == "__main__":
    if sys.argv[1:] == ["--hook"]:
        sys.exit(hook())
    try:
        main(sys.argv[1:])
    except Exception as e:  # invariante: exit 1 significa só FALHA; erro inesperado sai como 2
        die(f"{type(e).__name__}: {e}")
