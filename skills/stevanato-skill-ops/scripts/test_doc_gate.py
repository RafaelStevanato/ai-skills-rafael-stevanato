#!/usr/bin/env python3
"""Self-check do doc_gate e do score. Uso: python3 test_doc_gate.py"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

# invariante: os 2 scripts rodam por subprocess, sem import, e nenhuma __pycache__ nasce na pasta da skill
AQUI = Path(__file__).parent
BAD = (0x2014, 0x2013, 0x00A0, 0x00AD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF)
AMOSTRA = ["1:85:2", "2:75:2", "3:86:1", "15:NA:1"]
done = 0


def check(cond, *info):
    global done
    done += 1
    if not cond:
        sys.exit("FALHOU: " + repr(info))


def run(script, *args, stdin=None, env=None):
    io = {"stdin": subprocess.DEVNULL} if stdin is None else {"input": stdin}
    return subprocess.run([sys.executable, str(AQUI / script), *map(str, args)], capture_output=True, encoding="utf-8",
                          env={**os.environ, **(env or {})}, **io)


def gate(*args, **kw):
    return run("doc_gate.py", *args, **kw)


def arq(*partes, texto):
    p = Path(*partes)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texto, encoding="utf-8")
    return p


def hook(p):
    return gate("--hook", stdin=json.dumps({"tool_input": {"file_path": str(p)}}))


with tempfile.TemporaryDirectory() as tmp:
    r = gate(arq(tmp, "a.md", texto="x\n" * 99))
    check(r.returncode == 0 and r.stdout == "doc_gate: 1 arquivos | FALHA 0\n", "99 linhas passam", r)
    r = gate(arq(tmp, "b.md", texto="x\n" * 100))
    check(r.returncode == 1 and r.stdout.startswith("doc_gate: 1 arquivos | FALHA 1\nFALHA ") and "b.md:100 teto" in r.stdout, "100 linhas", r)
    k60, k61 = arq(tmp, "k60.md", texto="x\n" * 60), arq(tmp, "k61.md", texto="x\n" * 61)
    check(gate("--kernel", k60).returncode == 0, "--kernel com 60")
    r = gate("--kernel", k61)
    check(r.returncode == 1 and "k61.md:61 teto" in r.stdout, "--kernel com 61", r)
    casa = arq(tmp, "casa", ".claude", "CLAUDE.md", texto="x\n" * 61)
    check(gate(casa).returncode == 0, "CLAUDE.md de 61 linhas fora do $HOME")
    ambiente = dict.fromkeys(("HOME", "USERPROFILE"), str(Path(tmp, "casa")))
    check(gate(casa, env=ambiente).returncode == 1, "CLAUDE.md de 61 linhas em pasta-ponto do $HOME")
    gem = arq(tmp, "casa", ".gemini", "GEMINI.md", texto="x\n" * 61)
    check(gate(gem, env=ambiente).returncode == 1, "GEMINI.md de 61 linhas em pasta-ponto do $HOME")
    r = gate(arq(tmp, "semfim.md", texto="x\n" * 99 + "x"))
    check(r.returncode == 1 and "semfim.md:100 teto" in r.stdout, "100 linhas sem quebra final", r)
    largo = arq(tmp, "largo.md", texto="á" * 300 + "\n|" + "x" * 400 + "\n" + "x" * 301)
    r = gate("--largura", largo)
    check(r.returncode == 1 and "FALHA 1\n" in r.stdout and "largo.md:3 largura: 301" in r.stdout, "largura sem tabela", r)
    check(gate(largo).returncode == 0, "largura opcional")
    for cp in BAD:
        r = gate(arq(tmp, "c.txt", texto="a\nb" + chr(cp) * 2 + "\n"))
        check(r.returncode == 1 and r.stdout.endswith(f"c.txt:2 caractere proibido: U+{cp:04X} x2\n"), "code point", hex(cp), r)
    check(gate(arq(tmp, "LICENSE-X", texto=chr(0x2014) + "\n")).returncode == 0, "LICENSE-X isento")
    check(gate(arq(tmp, "LICENSE-notas.md", texto=chr(0x2014) + "\n")).returncode == 1, "LICENSE-notas.md não é isento")
    arq(tmp, "lat", "SKILL.md", texto="").write_bytes("ç\n".encode("latin-1") * 150)
    r = gate(Path(tmp, "lat"))
    check(r.returncode == 1 and r.stdout.endswith("SKILL.md:1 codificação: não é UTF-8\n"), "md latin-1 = FALHA", r)
    check(hook(Path(tmp, "lat", "SKILL.md")).returncode == 2, "hook: md latin-1 = exit 2")
    check(gate(arq(tmp, "e.md", texto=chr(92) + "u2014\n")).returncode == 0, "escape ASCII de 6 caracteres passa")
    doc = arq(tmp, "inv", "d.md", texto='Use `agy -p` e "sim".\n```\n  wc -l X\n```\n')
    r = gate("--literais", arq(tmp, "lk", "l.md", texto="Leia [guia](references/x.md) agora.\n"))
    check(r.returncode == 0 and r.stdout == "references/x.md\n", "literais: alvo de link", r)
    r = gate("--literais", Path(tmp, "lk"))
    check(r.returncode == 0 and r.stdout == "references/x.md\n", "literais: pasta", r)
    Path(tmp, "lk", "img.jpg").write_bytes(bytes([0xFF, 0xD8, 0xFF]))
    r = gate("--literais", Path(tmp, "lk"))
    check(r.returncode == 0 and r.stdout == "references/x.md\n" and r.stderr == "doc_gate: sem leitura: 1\n", "literais: pula binário", r)
    r = gate("--literais", doc, doc)
    check(r.returncode == 0 and r.stdout == "agy -p\nsim\nwc -l X\n", "literais: crase, aspas e bloco, sem repetir", r)
    lista = arq(tmp, "inv", "lista.txt", texto=r.stdout)
    check(gate("--invariantes", lista, doc).returncode == 0, "invariante presente")
    um, dois = arq(tmp, "dois", "um.md", texto="tem `agy -p`\n"), arq(tmp, "dois", "dois.md", texto="nada\n")
    check(gate("--invariantes", arq(tmp, "l2.txt", texto="agy -p\n"), um, dois).returncode == 0, "invariante em 1 de 2 alvos")
    r = gate("--invariantes", arq(tmp, "l3.txt", texto="ref\n"), arq(tmp, "l3.md", texto="veja references\n"))
    check(r.returncode == 1 and r.stdout.endswith("FALHA invariante ausente: ref\n"), "invariante: fronteira de palavra", r)
    arq(tmp, "inv", "lista.txt", texto=lista.read_text(encoding="utf-8") + "\nfalta isto\n")
    r = gate("--invariantes", lista, Path(tmp, "inv"))
    check(r.returncode == 1 and r.stdout == "doc_gate: 2 arquivos | FALHA 1\nFALHA invariante ausente: falta isto\n", "invariante ausente; o ARQ não conta", r)
    arq(tmp, "pasta", "sub", "ok.md", texto="x\n")
    arq(tmp, "pasta", ".git", "ruim.md", texto="x\n" * 100)
    Path(tmp, "pasta", "bin.dat").write_bytes(bytes([0xFF, 0xFE]))
    r = gate(Path(tmp, "pasta"))
    check(r.returncode == 0 and r.stdout == "doc_gate: 1 arquivos | FALHA 0 | sem leitura: 1\n", "pasta: recursiva, pula .git, conta sem leitura", r)
    check(gate(Path(tmp, "nao-existe.md")).returncode == 2, "alvo inexistente")
    check(gate().returncode == 2, "sem alvo")
    r = hook(arq(tmp, "skill", "SKILL.md", texto="x\n" * 100))
    check(r.returncode == 2 and r.stderr.startswith("doc_gate: 1 arquivos | FALHA 1\n") and "SKILL.md:100 teto" in r.stderr and not r.stdout, "hook: SKILL.md de 100 linhas", r)
    r = hook(arq(tmp, "skill", "scripts", "x.py", texto="a = 1  # " + chr(0x2014) + "\n"))
    check(r.returncode == 2 and r.stderr.endswith("x.py:1 caractere proibido: U+2014 x1\n"), "hook: arquivo de pasta de skill", r)
    r = hook(arq(tmp, "skill", "muitos.md", texto=("x" + chr(0x2013) + "\n") * 45))
    check(r.returncode == 2 and r.stderr.count("\n") == 42 and r.stderr.endswith("+5 achados\n"), "hook: corta em 40 achados", r)
    check(hook(arq(tmp, "fora", "b.md", texto="x\n" * 100)).returncode == 0, "hook: .md fora de pasta de skill")
    check(gate("--hook", stdin="nao e json").returncode == 0, "hook: JSON inválido")
    check(gate("--hook", stdin="").returncode == 0, "hook: stdin vazio")
    aberto = subprocess.Popen([sys.executable, str(AQUI / "doc_gate.py"), "--hook"], stdin=subprocess.PIPE)
    try:
        check(aberto.wait(timeout=15) == 0, "hook: stdin aberto e sem dado sai sozinho")
    finally:
        aberto.kill()
        aberto.stdin.close()
    cheio = subprocess.Popen([sys.executable, str(AQUI / "doc_gate.py"), "--hook"], stdin=subprocess.PIPE,
                             stderr=subprocess.DEVNULL)
    try:
        cheio.stdin.write(json.dumps({"tool_input": {"file_path": str(Path(tmp, "skill", "SKILL.md"))}}).encode())
        cheio.stdin.flush()
        check(cheio.wait(timeout=4) == 2, "hook: dado no stdin sem EOF sai antes do prazo, com a FALHA")
    finally:
        cheio.kill()
        cheio.stdin.close()
r = run("score.py", "--fail-below", "80", *AMOSTRA)
check(r.returncode == 0 and "N/A: 15\n" in r.stdout and r.stdout.endswith("overall = 81.20  ->  grade A\n"), "score: pesos e NA", r)
r = run("score.py", "--fail-below", "90", *AMOSTRA)
check(r.returncode == 1 and r.stderr == "FAIL: overall 81.20 below threshold 90\n", "score: --fail-below 90 reprova", r)
print("ok", done)
