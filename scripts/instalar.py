#!/usr/bin/env python3
"""Instala as skills Stevanato e as diretrizes globais da plataforma escolhida."""
import argparse
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from datetime import datetime
from os.path import lexists
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
IGNORAR = {"__pycache__", "node_modules", ".DS_Store"}
CHAVES = {"name", "description", "license", "allowed-tools", "metadata", "disable-model-invocation"}
# invariante: antigas: pastas de skills de instalação anterior; mover: arquivos duplicados do kernel; avisar: arquivos que só avisamos
PLAT = {
    "claude": dict(skills=".claude/skills", agents=False, kernel=".claude/CLAUDE.md",
                   antigas=[], mover=[], avisar=[]),
    "codex": dict(skills=".agents/skills", agents=True, kernel=".codex/AGENTS.md",
                  antigas=[".codex/skills"], mover=[], avisar=[".codex/AGENTS.override.md"]),
    "gemini": dict(skills=".gemini/config/skills", agents=False, kernel=".gemini/GEMINI.md",
                   antigas=[], mover=[".gemini/config/GEMINI.md"],
                   avisar=[".gemini/AGENTS.md", ".gemini/config/AGENTS.md"]),
}

# motivo: skill renomeada ou absorvida continuaria instalada e disputaria o gatilho com a atual
LEGADAS = {"stevanato-skill-improve": ("stevanato-improve",),
           "stevanato-skill-code": ("stevanato-skill-autohotkey", "stevanato-skill-rust-windows")}


def frontmatter(linhas):
    """Lê as chaves de primeiro nível sem aceitar cabeçalho ambíguo."""
    fim = next((i for i, l in enumerate(linhas[1:], 1) if l.rstrip() == "---"), None)
    if fim is None or linhas[0].rstrip() != "---":
        raise ValueError("frontmatter ausente: SKILL.md deve abrir com --- na linha 1 e fechar com ---")
    dados, juntas, atual = {}, {}, None
    for l in linhas[1:fim]:
        m = re.match(r"([\w-]+):\s*(.*)$", l)
        if m:
            atual, v = m.group(1), m.group(2).strip()
            if atual in dados:
                raise ValueError(f"frontmatter: chave duplicada: {atual}")
            juntas[atual] = "\n" if v.startswith("|") else " "
            if atual == "disable-model-invocation":
                dados[atual] = [v]
                continue
            if re.fullmatch(r"[>|][+-]?", v):
                v = ""
            elif len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            dados[atual] = [v] if v else []
        elif atual and l.strip():
            dados[atual].append(l.strip())
    return {k: juntas[k].join(v) for k, v in dados.items()}


def validar(pasta):
    try:
        linhas = (pasta / "SKILL.md").read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as e:
        return [f"SKILL.md ilegível ({e})"]
    erros = [f"SKILL.md com {len(linhas)} linhas (limite: menos de 100)"] if len(linhas) >= 100 else []
    try:
        fm = frontmatter(linhas)
    except ValueError as e:
        return erros + [str(e)]
    if set(fm) - CHAVES:
        erros.append(f"chaves fora da lista permitida: {', '.join(sorted(set(fm) - CHAVES))}")
    nome, desc = fm.get("name", ""), fm.get("description", "")
    if nome != pasta.name:
        erros.append(f"name '{nome}' diferente da pasta '{pasta.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome) or len(nome) > 64:
        erros.append("name fora do padrão ^[a-z0-9]+(-[a-z0-9]+)*$ ou com mais de 64 caracteres")
    if fm.get("disable-model-invocation", "false") not in {"true", "false"}:
        erros.append("disable-model-invocation exige true ou false")
    if not desc:
        erros.append("description ausente")
    if len(desc) > 1024:
        erros.append(f"description com {len(desc)} caracteres (limite 1024)")
    if "<" in desc or ">" in desc:
        erros.append("description com < ou >")
    return erros


def arvore(base, agents):
    """Mapa caminho relativo -> bytes dos arquivos, sem as exclusões (e sem agents/ se agents=False)."""
    achados = {}
    for p in sorted(base.rglob("*")):
        rel = p.relative_to(base)
        if p.is_file() and not set(rel.parts) & IGNORAR and (agents or rel.parts[0] != "agents"):
            achados[rel.as_posix()] = p.read_bytes()
    return achados


def copiar(src, dest, agents):
    def ign(pasta, nomes):
        return [n for n in nomes if n in IGNORAR or (not agents and n == "agents" and Path(pasta) == src)]
    shutil.copytree(src, dest, ignore=ign)  # motivo: copytree usa copy2 e preserva bits de modo


def testar(pasta, skill):
    """Roda cada scripts/test_*.py da skill instalada; devolve True se algum falhou."""
    falhou = False
    for t in sorted((pasta / "scripts").glob("test_*.py")):
        try:
            r = subprocess.run([sys.executable, "-B", str(t)], cwd=t.parent, stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                               encoding="utf-8", errors="replace", timeout=180)
            cod, saida = r.returncode, r.stdout
        except subprocess.TimeoutExpired:
            cod, saida = "timeout", "passou de 180 s"
        ultima = next((l.strip() for l in reversed(saida.splitlines()) if l.strip()), "")
        if cod == 0:
            print(f"teste ok: {skill}/{t.name} ({ultima})")
        else:
            falhou = True
            print(f"teste FALHOU: {skill}/{t.name} (exit {cod}: {ultima})")
    return falhou


def skill_instalada(pasta, nome):
    try:
        info = pasta.lstat()
        if not stat.S_ISDIR(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            return False
        arquivo = pasta / "SKILL.md"
        if arquivo.is_symlink() or not arquivo.is_file():
            return False
        dados = frontmatter(arquivo.read_text(encoding="utf-8").splitlines())
        return dados.get("name") == nome
    except (OSError, ValueError):
        return False


def main():
    ap = argparse.ArgumentParser(prog="instalar.py", add_help=False,
                                 description="Instala as skills Stevanato e as regras globais da plataforma, "
                                             "com backup do que for substituído em ~/.stevanato-backup/.")
    g = ap.add_argument_group("opções")
    g.add_argument("-h", "--help", action="help", help="mostra esta ajuda e sai")
    g.add_argument("--plataforma", required=True, choices=sorted(PLAT), help="agente de destino: claude, codex ou gemini")
    kernel = g.add_mutually_exclusive_group()
    kernel.add_argument("--kernel", action="store_true", default=True, help="atualiza as regras globais (padrão)")
    kernel.add_argument("--sem-kernel", dest="kernel", action="store_false", help="preserva as regras globais atuais")
    g.add_argument("--simular", action="store_true", help="valida e mostra as ações, sem criar, mover nem copiar nada")
    g.add_argument("--sem-testes", action="store_true", help="não roda os scripts/test_*.py das skills instaladas")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # motivo: console do Windows pode vir em cp1252

    home, cfg = Path.home(), PLAT[a.plataforma]
    backup = None
    pref, feitas = ("simular: " if a.simular else ""), []

    def fim(codigo):
        print(f"instalar: {len(feitas)} skills | plataforma {a.plataforma} | kernel {'sim' if a.kernel else 'não'}"
              f" | backup {backup or 'nenhum'} | exit {codigo}")
        return codigo

    def guardar(p):
        nonlocal backup
        if backup is None:
            raiz = home / ".stevanato-backup"
            data = datetime.now().strftime("%Y%m%d-%H%M%S")
            if a.simular:
                backup = raiz / data
            else:
                raiz.mkdir(exist_ok=True)
                backup = Path(tempfile.mkdtemp(prefix=f"{data}-", dir=raiz))
        destino = backup / p.relative_to(home)
        print(f"{pref}backup: {p} -> {destino}")
        if not a.simular:
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(p), str(destino))

    skills = sorted(p.parent for p in (REPO / "skills").glob("*/SKILL.md"))
    if not skills:
        print(f"erro: nenhuma skill com SKILL.md em {REPO / 'skills'}")
        return fim(2)
    global_destino = home / cfg["kernel"]
    fonte = REPO / "kernel" / global_destino.name
    erros = [f"erro: {s.name}: {e}" for s in skills for e in validar(s)]
    referencia = not a.kernel or any((home / aviso).exists() for aviso in cfg["avisar"])
    if a.kernel or any(s.name == "stevanato-skill-code" for s in skills):
        try:
            if not fonte.read_text(encoding="utf-8").strip():
                erros.append(f"erro: kernel vazio: {fonte}")
        except (OSError, UnicodeDecodeError) as e:
            erros.append(f"erro: kernel ilegível: {fonte} ({e})")
    if erros:
        print("\n".join(erros))
        return fim(1)

    for s in skills:
        dest = home / cfg["skills"] / s.name
        legadas = LEGADAS.get(s.name, ())
        for legado in legadas:
            for raiz in (cfg["skills"], *cfg["antigas"]):
                anterior = home / raiz / legado
                if skill_instalada(anterior, legado):
                    guardar(anterior)
        if s.name == "stevanato-skill-improve" and a.plataforma == "claude":
            alias = dest.with_name("improve")
            if lexists(alias) and not any(skill_instalada(alias, n) for n in (s.name, *legadas)):
                print(f"{pref}aviso: {alias} ocupado, use /{s.name}")
            else:
                if skill_instalada(dest, s.name):
                    guardar(dest)
                dest = alias
        for antiga in cfg["antigas"]:
            if (home / antiga / s.name).exists():
                guardar(home / antiga / s.name)  # motivo: o Codex lê as 2 pastas e mostraria a skill 2 vezes
        feitas.append(dest)
        # motivo: sem kernel global, a skill ainda precisa da fonte de Ponytail e Caveman.
        local = referencia and s.name == "stevanato-skill-code"
        esperado = arvore(s, cfg["agents"])
        if local:
            esperado["references/kernel.md"] = fonte.read_bytes()
        if dest.exists() and arvore(dest, True) == esperado:
            print(f"igual: {dest}")
            continue
        if lexists(dest):
            guardar(dest)
        print(f"{pref}instalada: {dest}")
        if not a.simular:
            copiar(s, dest, cfg["agents"])
            if local:
                (dest / "references").mkdir(exist_ok=True)
                shutil.copy2(fonte, dest / "references/kernel.md")

    if a.kernel:
        dest = global_destino
        for m in cfg["mover"]:
            if (home / m).exists():
                guardar(home / m)  # motivo: o Antigravity soma os 2 arquivos e as regras entrariam 2 vezes
        for av in cfg["avisar"]:
            if (home / av).exists():
                print(f"aviso: {home / av} existe e conflita com o kernel instalado; revise à mão")
        if dest.is_file() and dest.read_bytes() == fonte.read_bytes():
            print(f"igual: {dest}")
        else:
            if lexists(dest):
                guardar(dest)
            print(f"{pref}kernel: {dest}")
            if not a.simular:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(fonte, dest)

    falhou = False
    if not (a.simular or a.sem_testes):
        for dest in feitas:
            falhou |= testar(dest, dest.name)
    return fim(1 if falhou else 0)  # custo: teste falho não desfaz a instalação, só muda o exit


if __name__ == "__main__":
    sys.exit(main())
