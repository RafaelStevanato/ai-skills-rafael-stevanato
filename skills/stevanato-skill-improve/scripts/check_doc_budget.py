#!/usr/bin/env python3
import argparse
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import Iterator, Optional

DOCS = {"agents.md", "claude.md", "gemini.md", "copilot.md", "skill.md"}
PASTAS_IGNORADAS = {
    ".git", ".cache", ".mypy_cache", ".next", ".nuxt", ".pytest_cache",
    ".ruff_cache", ".tox", ".turbo", ".venv", "__pycache__", "build",
    "coverage", "dist", "node_modules", "out", "target", "vendor", "venv",
}
README_OPERACIONAL = re.compile(
    r"^[ \t]*(?:#{1,6}[ \t]+.*?\b(?:install\w*|setup|quick\s*start|getting started|"
    r"development|usage|tests?|testing|build|deploy\w*|configuration|"
    r"instala\w*|configura\w*|desenvolvimento|primeiros passos|uso|"
    r"testes?|execu\w*|comandos|como (?:rodar|usar|executar|compilar))\b"
    r"|(?:[-*][ \t]+)?(?:[`$>][ \t]*)?(?:(?:"
    r"npm|pnpm|yarn|bun|pip3?|uv|npx|python3?|docker(?:-compose)?|"
    r"make|cargo|go|dotnet|mvn|gradle|poetry|git|pytest|bash|node|"
    r"powershell|pwsh)[ \t]+\S|(?:make|pytest)[ \t]*(?:`|$)|\.\.?[/\\]\S+))",
    re.IGNORECASE | re.MULTILINE,
)


def modo(path: Path) -> int:
    info = path.lstat()
    if getattr(info, "st_reparse_tag", 0) == getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", -1):
        return stat.S_IFLNK
    return info.st_mode


def arquivos_locais(root: Path) -> Iterator[Path]:
    for path in root.iterdir():
        tipo = modo(path)
        if stat.S_ISREG(tipo):
            yield path
        elif stat.S_ISDIR(tipo) and path.name.casefold() not in PASTAS_IGNORADAS:
            yield from arquivos_locais(path)


def arquivos_git(pasta: Path) -> Optional[list[str]]:
    ambiente = dict(os.environ, LC_ALL="C")
    try:
        git = subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"], cwd=pasta,
            env=ambiente, capture_output=True, check=False,
        )
    except FileNotFoundError:
        if any((parent / ".git").exists() for parent in (pasta, *pasta.parents)):
            raise
        return None
    if git.returncode:
        if b"not a git repository" in git.stderr:
            return None
        raise OSError(git.stderr.decode(errors="replace").strip())
    if git.stdout.strip() != b"true":
        raise OSError(f"Diretório fora da árvore de trabalho do Git: {pasta}")
    resultado = subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=pasta, env=ambiente, capture_output=True, check=False,
    )
    if resultado.returncode:
        raise OSError(resultado.stderr.decode(errors="replace").strip())
    return os.fsdecode(resultado.stdout).split("\0")[:-1]


def files(root: Path) -> Iterator[Path]:
    root = Path(os.path.abspath(root))
    for parent in reversed(root.parents):
        if not stat.S_ISDIR(modo(parent)):
            raise OSError(f"Diretório inválido: {parent}")
    tipo = modo(root)
    if stat.S_ISREG(tipo):
        yield root
        return
    if not stat.S_ISDIR(tipo):
        raise OSError(f"Alvo inválido: {root}")
    nomes = arquivos_git(root)
    if nomes is None:
        yield from arquivos_locais(root)
        return
    for nome in dict.fromkeys(nomes):
        relativo = Path(nome)
        path = root / relativo
        try:
            if all(stat.S_ISDIR(modo(root / parent)) for parent in reversed(relativo.parents)
                   if parent.parts) and stat.S_ISREG(modo(path)):
                yield path
        except (FileNotFoundError, NotADirectoryError):
            continue


def doc_lines(path: Path, *, explicito: bool = False) -> Optional[int]:
    nome = path.name.casefold()
    partes = [parte.casefold() for parte in path.parts]
    regra_cursor = any(a == ".cursor" and b == "rules"
                       for a, b in zip(partes, partes[1:-1]))
    doc = (nome in DOCS or nome.endswith(".instructions.md") or regra_cursor or (explicito and nome.endswith(".md"))
           or (nome == "copilot-instructions.md" and path.parent.name.casefold() == ".github"))
    if not doc and nome != "readme.md":
        return None
    dados = path.read_bytes()
    if not doc and not README_OPERACIONAL.search(dados.decode("utf-8-sig")):
        return None
    return dados.count(b"\n") + bool(dados and not dados.endswith(b"\n"))


def main() -> int:
    if os.name == "nt":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Verifique se os documentos de instrução têm conteúdo e até 99 linhas.")
    parser.add_argument("caminho", nargs="?", type=Path, default=Path("."))
    alvo = Path(os.path.abspath(parser.parse_args().caminho))
    docs = linhas = 0
    falhou = False
    path = alvo
    try:
        for path in sorted(files(alvo)):
            contagem = doc_lines(path, explicito=path == alvo)
            if contagem is None:
                continue
            try:
                exibicao = os.path.relpath(path)
            except ValueError:
                exibicao = path
            valido = 0 < contagem <= 99
            if not valido:
                motivo = "preencha o documento vazio" if not contagem else "reduza para até 99 linhas"
                print(f"{exibicao}:{max(1, contagem)} teto -> {motivo}")
            docs += 1
            linhas += contagem
            falhou |= not valido
    except (OSError, UnicodeError) as erro:
        print(f"Erro ao verificar {path}: {erro}", file=sys.stderr)
        return 2
    documentos = "documento" if docs == 1 else "documentos"
    unidade = "linha" if linhas == 1 else "linhas"
    if not falhou:
        print(f"Total: {docs} {documentos}, {linhas} {unidade}")
    return int(falhou)


if __name__ == "__main__":
    sys.exit(main())
