#!/usr/bin/env bash
set -euo pipefail

erro() { printf 'gate: %s\n' "$*" >&2; exit 2; }
scripts=$(cd -- "$(dirname -- "$0")" && pwd)
py=python3
if [[ $OSTYPE == msys* ]] || ! command -v python3 >/dev/null; then py=python; fi
command -v "$py" >/dev/null || erro 'instale Python 3.9 ou superior'
export CI=true GIT_TERMINAL_PROMPT=0
base=
docs=.
bundle=
scan=0
while (( $# )); do
    case $1 in
        --base) base=${2:?falta referência}; shift 2 ;;
        --docs) docs=${2:?falta caminho}; shift 2 ;;
        --no-docs) docs=; shift ;;
        --bundle) bundle=${2:?falta caminho}; limite=${3:?falta limite em bytes}; shift 3 ;;
        --scan) scan=1; shift ;;
        -h|--help)
            printf '%s\n' 'verify_gate.sh --scan [--base REF]' \
                'verify_gate.sh --base REF [--docs ALVO | --no-docs] [--bundle CAMINHO BYTES]' \
                '  --lint CMD --typecheck CMD --test CMD --build CMD' \
                'Repita a etapa por comando. Use N/A "motivo" quando a etapa não existir.'
            exit 0 ;;
        *) break ;;
    esac
done

if (( scan )); then
    (( $# == 0 )) || erro '--scan só verifica segredos'
    base=${base:-HEAD}
else
    [[ -n $base ]] || erro 'informe --base com o SHA anterior à rodada'
fi
prefixo=$(git rev-parse --show-prefix)
[[ -z $prefixo ]] || erro 'rode na raiz do repositório'
[[ $(git branch --show-current) == main ]] || erro 'execute na main do projeto'
inicio=$(git rev-parse --verify --end-of-options "$base^{commit}")
git merge-base --is-ancestor "$inicio" HEAD || erro 'base fora do histórico de HEAD'
head=$(git rev-parse HEAD)
indice=$(git write-tree)
resumo=
if [[ $scan == 0 && -n $docs ]]; then
    relatorio=$("$py" -IB "$scripts/check_doc_budget.py" "$docs") || {
        status=$?
        printf '%s\n' "$relatorio" >&2
        exit "$status"
    }
    resumo=" | $relatorio"
fi

"$py" -IB -X utf8 - "$inicio" <<'PY'
import os
import re
import subprocess
import sys
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args])


pattern = re.compile(
    rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|(?:AKIA|ASIA)[A-Z0-9]{16}"
    rb"|\b(?:gh[pousr]_|github_pat_|glpat-|xox[baprs]-|sk-(?:live-|proj-)?|sk_live_|AIza)[\w-]{16,}"
    rb"|(?i:(?:password|passwd|api[_-]?key|access[_-]?token|secret|token|client_secret)"
    rb"""['"]?\s*[:=]\s*(?:['"][^'"\r\n]{6,}['"]|[\w+/.-]{6,}(?=\s|$))|://[^\s/:]+:[^\s/@]+@)"""
)


def scan(label, *revs):
    diff = ("diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--diff-filter=AMT", *revs)
    for raw in git(*diff, "--name-only", "-z", "--").split(b"\0"):
        name = Path(os.fsdecode(raw)).name.lower()
        if name in {".env.example", ".dev.vars.example"}:
            template = git("show", ("" if revs[0] == "--cached" else revs[-1]) + ":" + os.fsdecode(raw))
            if pattern.search(template) or re.search(rb"(?im)^[ \t#]*[\w.-]*(?:token|secret|password|passwd|key|credential)[\w.-]*[ \t]*=[ \t]*\S", template):
                sys.exit(f"gate: modelo com possível credencial em {label}")
        elif name in {".env", ".dev.vars"} or name.startswith((".env.", ".dev.vars.")) or name.endswith((".p12", ".pfx", ".key")):
            sys.exit(f"gate: arquivo sensível em {label}: {name!r}")
    patch = git(*diff, "--no-color", "--text", "--output-indicator-new=+", "-U0", "--")
    if any(pattern.search(line[1:]) for line in patch.split(b"\n") if line.startswith(b"+")):
        sys.exit(f"gate: possível credencial em {label} (valor oculto)")


for commit in git("rev-list", f"{sys.argv[1]}..HEAD").decode().splitlines():
    if pattern.search(git("log", "-1", "--format=%B", commit)):
        sys.exit(f"gate: possível credencial na mensagem de {commit[:12]} (valor oculto)")
    scan(commit[:12], commit + "^", commit)
scan("índice", "--cached", "HEAD")
PY
if (( scan )); then
    printf 'segredos: nenhum padrão detectado\n'
    exit 0
fi

conferir() {
    [[ $(git branch --show-current) == main && $(git rev-parse HEAD) == "$head" && $(git write-tree) == "$indice" ]] || erro 'main, HEAD ou índice mudou'
    git diff --cached --quiet -- || erro 'há alterações sem commit no índice'
    git diff --quiet -- || erro 'há alterações fora do índice'
    local novos
    novos=$(git ls-files --others --exclude-standard)
    [[ -z $novos ]] || erro 'há arquivos novos fora do índice'
}

conferir
log=$(mktemp)
trap 'rm -f -- "$log"' EXIT
for etapa in lint typecheck test build; do
    [[ ${1-} == "--$etapa" ]] || erro "informe --$etapa COMANDO ou --$etapa N/A MOTIVO"
    if [[ $etapa == build ]]; then inicio_build=$SECONDS; fi
    while [[ ${1-} == "--$etapa" ]]; do
        shift
        cmd=()
        while (( $# )); do
            case $1 in --lint|--typecheck|--test|--build) break ;; esac
            cmd+=("$1")
            shift
        done
        (( ${#cmd[@]} )) || erro "falta comando de $etapa"
        if [[ ${cmd[0]} == N/A ]]; then
            [[ ${#cmd[@]} == 2 && -n ${cmd[1]-} ]] || erro "informe um motivo entre aspas para $etapa"
            [[ $etapa != build || -z $bundle ]] || erro 'bundle exige build'
            resumo+=" | $etapa: N/A (${cmd[1]})"
        else
            "${cmd[@]}" >"$log" 2>&1 || {
                status=$?
                printf 'gate: %s falhou (exit %d)\n' "$etapa" "$status" >&2
                tail -n 12 "$log" | cut -c1-300 >&2
                exit "$status"
            }
            if [[ $etapa == build ]]; then tempo=$(( SECONDS - inicio_build )); fi
        fi
    done
done
(( $# == 0 )) || erro 'etapas fora de ordem'
if [[ -n ${tempo-} ]]; then resumo+=" | build_segundos=$tempo"; fi
if [[ -n $bundle ]]; then
    medida=$("$py" -IB -X utf8 - "$scripts" "$bundle" "$limite" <<'PY'
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from baseline_metrics import bundle_bytes

try:
    size = bundle_bytes(Path(sys.argv[2]))
    if not 0 < size <= int(sys.argv[3]):
        sys.exit(f"gate: bundle vazio ou acima do limite ({size} de {sys.argv[3]} bytes)")
    print(f"bundle_bytes={size} limite={sys.argv[3]}")
except (ValueError, OSError) as exc:
    sys.exit(f"gate: {exc}")
PY
    )
    resumo+=" | $medida"
fi
conferir
printf 'gate: OK HEAD=%s árvore=%s%s\n' "$head" "$indice" "$resumo"
