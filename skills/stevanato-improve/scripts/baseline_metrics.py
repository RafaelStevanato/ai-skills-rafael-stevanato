#!/usr/bin/env python3
import argparse
import ast
import json
import math
import os
import re
import stat
from pathlib import Path

from check_doc_budget import doc_lines, files, modo

try:
    import tomllib
except ImportError:
    tomllib = None


JS_EXTENSOES = set(".cjs .cts .js .jsx .mjs .mts .ts .tsx".split())
PY_EXTENSOES = {".py", ".pyi", ".pyw"}
CODIGO_EXTENSOES = JS_EXTENSOES | PY_EXTENSOES | set(
    ".astro .bat .c .cc .cmd .cpp .cs .css .go .h .hpp .html .java .kt .kts "
    ".lua .m .mm .php .pl .ps1 .r .rb .rs .sass .scala .scss .sh .sql .svelte .swift .vue .zsh".split()
)
JS_IMPORT = re.compile(
    r"""\b(?:from\s+|import\s*(?:\(\s*)?|require(?:\.resolve)?\s*\(\s*)["']([^"'\r\n]+)["']"""
)
SCRIPT_TOKEN = re.compile(r"(?<![\w./@-])(?:@[\w.-]+/)?[\w.-]+(?![\w./-])")
PY_DEPENDENCIA = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*")
RAMO_OU_ESCOPO = (
    ast.If, ast.IfExp, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler,
    ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda,
)


def bundle_bytes(path: Path) -> int:
    path = Path(os.path.abspath(path))

    for parent in reversed(path.parents):
        if not stat.S_ISDIR(modo(parent)):
            raise OSError("Diretório do bundle inválido.")

    total = 0
    pendentes = [path]
    while pendentes:
        entrada = pendentes.pop()
        tipo = modo(entrada)
        if stat.S_ISREG(tipo):
            total += entrada.lstat().st_size
        elif stat.S_ISDIR(tipo):
            pendentes.extend(entrada.iterdir())
        elif entrada == path:
            raise OSError("Alvo do bundle deve ser arquivo ou diretório regular.")
    return total


def ler_fonte(path):
    with path.open("rb") as arquivo:
        inicio = arquivo.read(8192)
        if b"\0" in inicio:
            return None
        return (inicio + arquivo.read()).decode("utf-8-sig", errors="replace")


def python_estatico(fonte):
    modulos = set()
    complexidade = 1
    for no in ast.walk(ast.parse(fonte)):
        if isinstance(no, RAMO_OU_ESCOPO):
            complexidade += 1
        elif isinstance(no, ast.BoolOp):
            complexidade += len(no.values) - 1
        elif isinstance(no, ast.comprehension):
            complexidade += 1 + len(no.ifs)
        elif isinstance(no, getattr(ast, "Match", ())):
            complexidade += sum(not isinstance(caso.pattern, ast.MatchAs)
                                or caso.pattern.pattern is not None
                                or caso.guard is not None for caso in no.cases)
        elif isinstance(no, ast.Import):
            modulos.update(alias.name.split(".")[0] for alias in no.names)
        elif isinstance(no, ast.ImportFrom) and no.level == 0 and no.module:
            modulos.add(no.module.split(".")[0])
    return complexidade, modulos


def pacote_js(rota):
    return "/".join(rota.split("/")[:2 if rota.startswith("@") else 1])


def dependencias_declaradas(nome, fonte, usos):
    if nome == "package.json":
        manifesto = json.loads(fonte)
        for comando in manifesto.get("scripts", {}).values():
            usos.update(SCRIPT_TOKEN.findall(comando))
        return {pacote for grupo in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
                for pacote in manifesto.get(grupo, {}).keys() if SCRIPT_TOKEN.fullmatch(pacote)}

    manifesto = tomllib.loads(fonte)
    projeto = manifesto.get("project", {})
    build = manifesto.get("build-system", {})
    requisitos = [*projeto.get("dependencies", []), *build.get("requires", [])]
    for grupo in (projeto.get("optional-dependencies", {}), manifesto.get("dependency-groups", {})):
        for itens in grupo.values():
            requisitos.extend(item for item in itens if isinstance(item, str))
    usos.add(build.get("build-backend", "").split(":")[0].split(".")[0])
    for grupo in ("scripts", "gui-scripts"):
        usos.update(comando.split(":")[0].split(".")[0] for comando in projeto.get(grupo, {}).values())
    poetry = manifesto.get("tool", {}).get("poetry", {})
    diretas = set(poetry.get("dependencies", {})) - {"python"}
    diretas.update(poetry.get("dev-dependencies", {}))
    for grupo in poetry.get("group", {}).values():
        diretas.update(grupo.get("dependencies", {}))
    return diretas | {achado[0] for item in requisitos if (achado := PY_DEPENDENCIA.match(item))}


def normalizar_python(nome):
    return re.sub(r"[-_.]+", "-", nome).lower()


def medir(alvo):
    base = alvo if alvo.is_dir() else alvo.parent
    caminhos = sorted(files(alvo))
    loc = complexidade = python_analisados = 0
    longos, docs, manifestos, indisponiveis = {}, {}, {}, {}
    python_ignorados = []
    usos = {"package.json": set(), "pyproject.toml": set()}

    for path in caminhos:
        relativo = path.relative_to(base).as_posix()
        linhas_doc = doc_lines(path, readme_explicito=path == alvo)
        if linhas_doc is not None:
            docs[relativo] = linhas_doc
        fonte = ler_fonte(path)
        extensao = path.suffix.lower()
        if fonte is None:
            if path.name in usos:
                indisponiveis[relativo] = "Manifesto binário ou fora do formato UTF-8."
            if extensao in PY_EXTENSOES:
                python_ignorados.append(relativo)
            continue
        linhas = fonte.splitlines()
        if len(linhas) > 300:
            longos[relativo] = len(linhas)

        if extensao in CODIGO_EXTENSOES or path.name in {"Dockerfile", "Makefile"}:
            loc += sum(bool(linha.strip()) for linha in linhas)
        if extensao in PY_EXTENSOES:
            try:
                pontos, modulos = python_estatico(fonte)
            except (ValueError, SyntaxError, RecursionError):
                python_ignorados.append(relativo)
            else:
                complexidade += pontos
                python_analisados += 1
                usos["pyproject.toml"].update(modulos)
        elif extensao in JS_EXTENSOES:
            usos["package.json"].update(pacote_js(rota) for rota in JS_IMPORT.findall(fonte))

        if path.name == "pyproject.toml" and tomllib is None:
            indisponiveis[relativo] = "Leitura TOML requer Python 3.11 ou posterior."
        elif path.name in usos:
            try:
                mencionados = set()
                diretas = dependencias_declaradas(path.name, fonte, mencionados)
            except (AttributeError, TypeError, ValueError):
                indisponiveis[relativo] = "Manifesto inválido."
            else:
                manifestos[relativo] = path.name, diretas
                usos[path.name].update(mencionados)

    usos["pyproject.toml"] = {normalizar_python(nome) for nome in usos["pyproject.toml"]}
    candidatas = {}
    for path, (manifesto, diretas) in manifestos.items():
        nomes = {nome: normalizar_python(nome) if manifesto == "pyproject.toml" else nome
                 for nome in diretas}
        candidatas[path] = sorted(nome for nome, chave in nomes.items() if chave not in usos[manifesto])
    return {
        "loc_total": loc,
        "arquivos_contados": len(caminhos),
        "arquivos_acima_de_300_linhas": longos,
        "complexidade_ciclomatica_estimada": {
            "total_python": complexidade if python_analisados else None,
            "arquivos_python_analisados": python_analisados,
            "arquivos_python_sem_analise": python_ignorados,
        },
        "docs_de_instrucao": docs,
        "dependencias_diretas": {path: sorted(diretas) for path, (_, diretas) in manifestos.items()},
        "candidatas_sem_uso": candidatas,
        "manifestos_indisponiveis": indisponiveis,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Meça arquivos estaticamente, sem executar o projeto.",
        epilog="LOC conta linhas físicas não vazias de código, inclusive comentários. "
        "A complexidade soma a base de cada módulo e função Python às decisões detectadas na AST. "
        "Candidatas sem uso dependem de imports e referências estáticas em scripts. "
        "Usos dinâmicos e aliases podem escapar da estimativa.",
    )
    parser.add_argument("caminho", nargs="?", default=Path("."), type=Path)
    parser.add_argument("--bundle", type=Path, help="Arquivo ou pasta para somar bytes, sem seguir links.")
    parser.add_argument("--build-seconds", metavar="NUMERO", help="Duração observada do build em segundos.")
    args = parser.parse_args()

    try:
        segundos = float(args.build_seconds) if args.build_seconds is not None else None
        if segundos is not None and (not math.isfinite(segundos) or segundos < 0):
            raise ValueError
    except ValueError:
        parser.error("--build-seconds requer um número finito e não negativo.")

    try:
        relatorio = medir(Path(os.path.abspath(args.caminho)))
    except (OSError, UnicodeError, RecursionError):
        parser.error("Falha ao listar ou ler arquivos do alvo.")

    try:
        relatorio["bundle_bytes"] = bundle_bytes(args.bundle) if args.bundle is not None else None
    except OSError:
        parser.error("Falha ao medir o arquivo ou diretório do bundle.")

    relatorio["build_segundos"] = segundos
    print(json.dumps(relatorio, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
