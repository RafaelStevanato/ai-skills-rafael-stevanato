#!/usr/bin/env python3
"""Auditoria estática somente leitura de cibersegurança e franquia Cloudflare."""
import argparse, json, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baseline_metrics import ler_fonte
from check_doc_budget import files

try:
    import tomllib
except ImportError:
    tomllib = None

ORDEM_SEV = {"CRITICO": 0, "ALTO": 1, "MEDIO": 2, "BAIXO": 3}
CODE_EXT = set(".astro .bash .cjs .cs .cts .go .html .java .js .jsx .kt .mjs .mts .php .py .rb .rs .sh .svelte .ts .tsx .vue".split())
TEST_DIRS = {"__tests__", "test", "tests", "fixtures", "mocks", "e2e"}
HEADERS_SEG = ("strict-transport-security", "content-security-policy", "x-content-type-options", "referrer-policy", "permissions-policy", "x-frame-options")
JSONC_TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|//[^\r\n]*|/\*[\s\S]*?\*/')
CF_DEPS = ("wrangler", "@cloudflare/", "miniflare", "cloudflare")
WRANGLER_NAMES = {"wrangler.toml", "wrangler.json", "wrangler.jsonc"}
REGRAS_SEG = (
    (re.compile(r"\b(?:NEXT_PUBLIC|VITE|PUBLIC|REACT_APP|ASTRO_PUBLIC)_[A-Z0-9_]*(?:SERVICE_ROLE|SECRET|PRIVATE_KEY|PASSWORD|PASSWD|ACCESS_TOKEN|ADMIN_KEY|API_SECRET)[A-Z0-9_]*\b"),
     "sec-secret-prefixo-publico", "CRITICO", "Variável sensível com prefixo de bundle cliente"),
    (re.compile(r"(?:process\.env\.[A-Z0-9_]*(?:SECRET|JWT|TOKEN|PASSWORD|PASSWD|API_KEY)[A-Z0-9_]*\s*(?:\|\||\?\?)\s*['\"][^'\"]{3,}['\"]|os\.(?:environ\.get|getenv)\(\s*['\"][A-Z0-9_]*(?:SECRET|JWT|TOKEN|PASSWORD|API_KEY)[A-Z0-9_]*['\"]\s*,\s*['\"][^'\"]{3,}['\"])"),
     "sec-fallback-segredo", "CRITICO", "Fallback hardcoded para segredo de ambiente (falhe fechado sem default)"),
    (re.compile(r"\.(?:execute|query|prepare|raw)\s*\(\s*(?:`[^`]*(?:SELECT|INSERT|UPDATE|DELETE)\b[^`]*\$\{|f['\"][^'\"]*(?:SELECT|INSERT|UPDATE|DELETE)\b[^'\"]*\{)", re.I),
     "sec-sql-interpolado", "CRITICO", "Consulta SQL interpolada dinamicamente (use parâmetros ligados)"),
    (re.compile(r"NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0\b|rejectUnauthorized\s*:\s*false\b|(?:requests|httpx)\.[a-z]+\([^)]*verify\s*=\s*False\b"),
     "sec-tls-desabilitado", "CRITICO", "Verificação TLS desabilitada (risco de MITM)"),
    (re.compile(r"subprocess\.(?:run|Popen|call|check_output|check_call)\([^)]*shell\s*=\s*True"),
     "sec-cmd-shell", "ALTO", "subprocess com shell=True (passe lista de argumentos com shell=False)"),
    (re.compile(r"verify_signature['\"]?\s*:\s*False\b|['\"]alg['\"]?\s*:\s*['\"]none['\"]|jwt\.decode\([^)]*verify\s*=\s*False\b", re.I),
     "sec-jwt-inseguro", "ALTO", "Verificação JWT desabilitada ou algoritmo none permitido"),
)
XSS_SINK_RX = re.compile(r"dangerouslySetInnerHTML|\.innerHTML\s*=|document\.write\s*\(|\bv-html\s*=|\{@html\b|\beval\s*\(|\bnew\s+Function\s*\(")
EXEC_INTERP_RX = re.compile(r"\bexec(?:Sync)?\s*\(\s*`[^`]*\$\{")
COOKIE_BAD_RX = re.compile(r"(?:httpOnly|httponly|secure)\s*[:=]\s*(?:false|False)\b")
GHA_UNTRUSTED_RX = re.compile(r"\$\{\{\s*github\.event\.(?:issue\.(?:title|body)|pull_request\.(?:title|body|head\.(?:ref|label))|comment\.body|review\.body|head_commit\.message|commits\[|discussion\.(?:title|body))")
D1_SQL_RX = re.compile(r"(?:SELECT\s+\*\s+FROM\b|\bOFFSET\b)", re.I)
POLLING_RX = re.compile(r"setInterval\s*\([^;\n]+,\s*(\d{1,5})\s*\)")


def eh_teste(rel: str) -> bool:
    partes = rel.lower().split("/")
    return bool(set(partes[:-1]) & TEST_DIRS) or partes[-1].startswith("test_") or ".test." in partes[-1] or ".spec." in partes[-1]

def linha_de(texto: str, pos: int) -> int:
    return texto.count("\n", 0, pos) + 1

def add(lista: list, regra: str, sev: str, arquivo: str, linha: int, detalhe: str) -> None:
    lista.append({"regra": regra, "severidade": sev, "arquivo": arquivo, "linha": linha, "detalhe": detalhe})


def parse_wrangler(nome: str, texto: str) -> dict:
    try:
        if nome == "wrangler.toml":
            if tomllib is not None:
                return tomllib.loads(texto)
            # contorno: fallback regex para Python 3.9/3.10 sem tomllib
            dados = {}
            for k in ("workers_dev", "preview_urls", "run_worker_first"):
                if m := re.search(rf"^\s*{k}\s*=\s*(true|false)\b", texto, re.M):
                    dados[k] = m.group(1) == "true"
            for sec in ("routes", "assets", "d1_databases", "kv_namespaces", "r2_buckets", "durable_objects", "queues"):
                if re.search(rf"^\s*\[+\s*{sec}\b|^\s*{sec}\s*=", texto, re.M):
                    dados[sec] = True
            return dados
        sem_coment = JSONC_TOKEN.sub(lambda m: m.group(0) if m.group(0).startswith('"') else "", texto)
        return json.loads(re.sub(r",(\s*[}\]])", r"\1", sem_coment))
    except Exception:
        return {}


def bindings_de(cfg: dict, chave: str) -> list[str]:
    itens = cfg.get(chave)
    return [i["binding"] for i in itens if isinstance(i, dict) and isinstance(i.get("binding"), str)] if isinstance(itens, list) else []


def auditar_wrangler(rel: str, nome: str, texto: str, achados: list, recursos: set, bindings: dict) -> None:
    cfg = parse_wrangler(nome, texto)
    if not isinstance(cfg, dict):
        return
    recursos.add("workers")
    for sec, rot in (("assets", "static_assets"), ("d1_databases", "d1"), ("kv_namespaces", "kv"),
                     ("r2_buckets", "r2"), ("durable_objects", "durable_objects"), ("queues", "queues"), ("ai", "workers_ai")):
        if cfg.get(sec):
            recursos.add(rot)
    if isinstance(cfg.get("triggers"), dict) and cfg["triggers"].get("crons"):
        recursos.add("cron")
    for k, sec in (("kv", "kv_namespaces"), ("d1", "d1_databases"), ("r2", "r2_buckets")):
        bindings[k].update(bindings_de(cfg, sec))

    pos = lambda rx: linha_de(texto, m.start()) if (m := re.search(rx, texto)) else 1
    tem_rota = bool(cfg.get("routes") or cfg.get("route")) or bool(re.search(r"custom_domain\s*[:=]\s*true", texto))
    if tem_rota and cfg.get("workers_dev") is not False:
        add(achados, "cf-workers-dev-exposto", "ALTO", rel, pos(r"workers_dev|routes?"), "Custom domain/routes ativo sem workers_dev=false (risco de bypass de WAF e Cache)")
    if tem_rota and cfg.get("preview_urls") is True:
        add(achados, "cf-preview-urls-exposto", "MEDIO", rel, pos(r"preview_urls"), "preview_urls=true em produção expõe endpoint fora da zona protegida")
    assets = cfg.get("assets")
    rwf = assets.get("run_worker_first") if isinstance(assets, dict) else cfg.get("run_worker_first")
    if rwf is True:
        add(achados, "cf-run-worker-first-global", "ALTO", rel, pos(r"run_worker_first"), "run_worker_first=true consome cota de Worker em todo asset estático (use array seletivo)")
    if isinstance(assets, dict) and cfg.get("main") and not assets.get("not_found_handling"):
        add(achados, "cf-assets-sem-not-found", "BAIXO", rel, pos(r"assets"), "assets sem not_found_handling explícito; scanners 404 podem acionar o Worker")


def auditar_gha(rel: str, texto: str, achados: list) -> None:
    if not re.search(r"^\s*permissions\s*:", texto, re.M):
        add(achados, "sec-gha-sem-permissions", "MEDIO", rel, 1, "Workflow sem bloco permissions explícito (aplique least-privilege)")
    run_indent = None
    for num, linha in enumerate(texto.splitlines(), 1):
        limpa = linha.strip()
        if m := re.match(r"^(\s*)(?:-\s+)?run\s*:(.*)$", linha):
            run_indent = len(m.group(1))
            if GHA_UNTRUSTED_RX.search(m.group(2)):
                add(achados, "sec-gha-injection", "ALTO", rel, num, "Interpolação de github.event não confiável em run: (passe via env:)")
            if limpa.endswith(("|", ">", "|-", ">-", "|+", ">+")):
                continue
            run_indent = None
        elif run_indent is not None:
            if not limpa:
                continue
            if len(linha) - len(linha.lstrip(" ")) <= run_indent:
                run_indent = None
            elif GHA_UNTRUSTED_RX.search(linha):
                add(achados, "sec-gha-injection", "ALTO", rel, num, "Interpolação de github.event não confiável em run: (passe via env:)")
    if "pull_request_target" in texto and "pull_request.head" in texto:
        m = re.search(r"pull_request_target", texto)
        add(achados, "sec-gha-pull-request-target", "CRITICO", rel, linha_de(texto, m.start()), "pull_request_target com checkout de pull_request.head (risco de RCE no CI)")


def auditar_codigo_seg(rel: str, nome: str, texto: str, achados: list) -> None:
    for rx, regra, sev, msg in REGRAS_SEG:
        for m in rx.finditer(texto):
            detalhe = f"{msg}: {m.group(0)}" if regra == "sec-secret-prefixo-publico" else msg
            add(achados, regra, sev, rel, linha_de(texto, m.start()), detalhe)
    cors_cred = re.search(r"Access-Control-Allow-Credentials['\"]?\s*[:,]\s*['\"]?true|credentials\s*:\s*true|allow_credentials\s*=\s*True", texto, re.I)
    cors_open = re.search(r"Access-Control-Allow-Origin['\"]?\s*[:,]\s*['\"]\*['\"]|origin\s*:\s*true\b", texto, re.I)
    if cors_cred and cors_open:
        add(achados, "sec-cors-wildcard-credenciais", "CRITICO", rel, linha_de(texto, cors_open.start()),
            "CORS permissivo combinado com credenciais habilitadas (use allowlist exata)")
    linhas = texto.splitlines()
    for m in XSS_SINK_RX.finditer(texto):
        ln = linha_de(texto, m.start())
        if "sanitize" not in linhas[ln - 1].lower():
            add(achados, "sec-xss-sink", "ALTO", rel, ln, f"Sink de XSS/execução dinâmica ({m.group(0).strip()})")
    if "child_process" in texto:
        for m in EXEC_INTERP_RX.finditer(texto):
            add(achados, "sec-cmd-shell", "ALTO", rel, linha_de(texto, m.start()), "exec com interpolação (use execFile com array)")
    for m in COOKIE_BAD_RX.finditer(texto):
        if re.search(r"cookie", texto[max(0, m.start() - 120):m.end() + 40], re.I):
            add(achados, "sec-cookie-inseguro", "MEDIO", rel, linha_de(texto, m.start()), "Atributo de segurança de cookie desabilitado (httpOnly/secure)")
    for pref, rx, msg in (
        ("vite.config.", r"\bsourcemap\s*:\s*true\b", "sourcemap: true expõe código-fonte em produção"),
        ("next.config.", r"\bproductionBrowserSourceMaps\s*:\s*true\b", "productionBrowserSourceMaps: true expõe código-fonte em produção"),
    ):
        if nome.startswith(pref) and (m := re.search(rx, texto)):
            add(achados, "sec-sourcemap-publico", "MEDIO", rel, linha_de(texto, m.start()), msg)


def auditar_codigo_cf(rel: str, texto: str, achados: list, recursos: set, bindings: dict) -> None:
    linhas = texto.splitlines()
    for i, linha in enumerate(linhas, 1):
        if re.search(r"Cache-Control", linha, re.I) and re.search(r"\b(?:public|s-maxage)\b", linha, re.I):
            if re.search(r"Set-Cookie", "\n".join(linhas[max(0, i - 15):min(len(linhas), i + 15)]), re.I):
                add(achados, "cf-cache-publico-com-auth", "CRITICO", rel, i, "Cache-Control público/s-maxage junto com Set-Cookie (risco de Web Cache Deception)")
    kv_nomes = "|".join(re.escape(b) for b in sorted(bindings["kv"])) or r"\w*KV\w*"
    if "kv" in recursos or re.search(r"\benv\.\w*KV\w*\.", texto):
        for m in re.finditer(rf"\b(?:env\.)?(?:{kv_nomes})\.(put|delete|list)\s*\(", texto):
            add(achados, "cf-kv-write-em-handler", "ALTO", rel, linha_de(texto, m.start()), f"Operação KV .{m.group(1)}() sujeita ao teto Free de 1.000/dia")
        for m in re.finditer(rf"\b(?:env\.)?(?:{kv_nomes})\.get\s*\(([^)\n]+)\)", texto):
            if "cacheTtl" not in m.group(1):
                add(achados, "cf-kv-sem-cache-ttl", "MEDIO", rel, linha_de(texto, m.start()), "KV.get() sem cacheTtl explícito aumenta leituras na origem KV")
    if "d1" in recursos or ".prepare(" in texto:
        for m in re.finditer(r"\.prepare\s*\(\s*(['\"`])([\s\S]{1,300}?)\1", texto):
            if hit := D1_SQL_RX.search(m.group(2)):
                add(achados, "cf-d1-scan-ou-offset", "MEDIO", rel, linha_de(texto, m.start()), f"Consulta D1 com '{hit.group(0).strip()}' eleva rows_read (teto Free 5M/dia)")
    r2_nomes = "|".join(re.escape(b) for b in sorted(bindings["r2"])) or r"\w*(?:R2|BUCKET)\w*"
    if "r2" in recursos:
        for m in re.finditer(rf"\b(?:env\.)?(?:{r2_nomes})\.list\s*\(", texto):
            add(achados, "cf-r2-list-em-handler", "MEDIO", rel, linha_de(texto, m.start()), "R2.list() em handler consome Class A ops (10x mais escassa que Class B)")
    if ("DurableObject" in texto or "WebSocketPair" in texto) and ".accept()" in texto and "acceptWebSocket" not in texto:
        add(achados, "cf-do-ws-sem-hibernation", "ALTO", rel, linha_de(texto, texto.index(".accept()")), "WebSocket em Durable Object sem Hibernation API (ctx.acceptWebSocket) cobra duração ociosa")
    if "fetch(" in texto:
        for m in POLLING_RX.finditer(texto):
            if int(m.group(1)) < 15000:
                add(achados, "cf-polling-agressivo", "MEDIO", rel, linha_de(texto, m.start()), f"setInterval de {m.group(1)} ms com fetch() drena a cota diária de 100k req/dia")


def auditar(alvo: Path, modo: str) -> dict:
    base = alvo if alvo.is_dir() else alvo.parent
    caminhos = sorted(files(alvo))
    sec_achados, cf_achados, evidencias, codigos = [], [], [], []
    recursos, headers_ok = set(), set()
    bindings = {"kv": set(), "d1": set(), "r2": set()}
    tem_functions = tem_routes_json = tem_headers_cf = eh_web = False

    for path in caminhos:
        rel, nome, ext = path.relative_to(base).as_posix(), path.name.lower(), path.suffix.lower()
        texto = ler_fonte(path)
        if nome == ".dev.vars" or (nome.startswith(".dev.vars.") and nome != ".dev.vars.example"):
            evidencias.append(rel)
            if modo in ("all", "cloudflare"):
                add(cf_achados, "cf-dev-vars-rastreado", "CRITICO", rel, 1, "Arquivo local de segredos Cloudflare (.dev.vars) na árvore")
            if modo in ("all", "security"):
                add(sec_achados, "sec-arquivo-sensivel", "CRITICO", rel, 1, "Arquivo .dev.vars na árvore (remova do Git e rotacione segredos)")
            continue
        if (nome == ".env" or (nome.startswith(".env.") and nome not in {".env.example", ".env.sample", ".env.template", ".env.dist"})
                or ext in {".key", ".p12", ".pfx"} or (ext == ".pem" and texto and "PRIVATE KEY" in texto)):
            if modo in ("all", "security"):
                add(sec_achados, "sec-arquivo-sensivel", "CRITICO", rel, 1, f"Arquivo sensível presente na árvore: {nome}")
            continue
        if texto is None:
            continue

        if nome in WRANGLER_NAMES:
            evidencias.append(rel); eh_web = True
            auditar_wrangler(rel, nome, texto, cf_achados if modo in ("all", "cloudflare") else [], recursos, bindings)
        elif nome == "_routes.json":
            evidencias.append(rel); tem_routes_json = eh_web = True; recursos.add("pages_functions")
            if modo in ("all", "cloudflare"):
                try:
                    rotas = json.loads(texto)
                    if "/*" in rotas.get("include", []) and not rotas.get("exclude"):
                        add(cf_achados, "cf-pages-routes-sem-exclude", "MEDIO", rel, 1, "_routes.json inclui /* sem exclude para assets estáticos")
                except ValueError:
                    pass
        elif nome == "_headers":
            evidencias.append(rel); tem_headers_cf = eh_web = True; recursos.add("static_assets")
        elif nome == "_redirects" or nome.startswith("open-next.config."):
            evidencias.append(rel); eh_web = True
        elif nome == "package.json":
            try:
                pkg = json.loads(texto)
                deps = {k for g in ("dependencies", "devDependencies") for k in pkg.get(g, {})}
                if any(d == p or d.startswith(p) for d in deps for p in CF_DEPS):
                    evidencias.append(rel)
                eh_web |= bool(deps & {"next", "vite", "astro", "nuxt", "svelte", "hono", "express", "fastify", "wrangler"})
            except ValueError:
                pass
        elif ext == ".tf" and ('provider "cloudflare"' in texto or "cloudflare_" in texto):
            evidencias.append(rel); recursos.add("zone_iac")
        elif rel.startswith(".github/workflows/") and ext in {".yml", ".yaml"}:
            if re.search(r"wrangler|cloudflare/(?:pages|wrangler)-action", texto):
                evidencias.append(rel)
            if modo in ("all", "security"):
                auditar_gha(rel, texto, sec_achados)
        if any(p == "functions" for p in rel.lower().split("/")[:-1]) and ext in {".js", ".ts", ".mjs"} and "onRequest" in texto:
            tem_functions = eh_web = True; evidencias.append(rel); recursos.add("pages_functions")
        headers_ok.update(h for h in HEADERS_SEG if h in texto.lower())
        eh_web |= nome.startswith(("next.config.", "vite.config.", "astro.config.", "nuxt.config."))
        if ext in CODE_EXT and not eh_teste(rel):
            codigos.append((rel, nome, texto))

    cf_detectado = bool(evidencias)
    if modo in ("all", "cloudflare") and cf_detectado:
        if tem_functions and not tem_routes_json:
            add(cf_achados, "cf-pages-sem-routes-json", "ALTO", "functions/", 1, "Pages Functions sem _routes.json (estáticos podem acionar Functions)")
        if tem_functions and tem_headers_cf:
            add(cf_achados, "cf-pages-headers-com-functions", "MEDIO", "_headers", 1, "_headers não aplica a Pages Functions (replique no middleware)")
    for rel, nome, texto in codigos:
        if modo in ("all", "security"):
            auditar_codigo_seg(rel, nome, texto, sec_achados)
        if modo in ("all", "cloudflare") and cf_detectado:
            auditar_codigo_cf(rel, texto, cf_achados, recursos, bindings)

    chave_ord = lambda a: (ORDEM_SEV[a["severidade"]], a["arquivo"], a["linha"], a["regra"])
    sec_achados.sort(key=chave_ord)
    cf_achados.sort(key=chave_ord)
    todos = sec_achados + cf_achados
    resumo = {k.lower(): sum(a["severidade"] == k for a in todos) for k in ORDEM_SEV}
    resumo["total"] = len(todos)
    return {
        "alvo": str(alvo), "modo": modo, "arquivos_analisados": len(caminhos),
        "cloudflare": {"detectado": cf_detectado, "evidencias": sorted(set(evidencias)), "recursos": sorted(recursos), "achados": cf_achados},
        "seguranca": {"achados": sec_achados, "headers_detectados": sorted(headers_ok),
                      "headers_ausentes_no_repo": sorted(set(HEADERS_SEG) - headers_ok) if (eh_web or cf_detectado) else []},
        "resumo": resumo,
    }


def main() -> int:
    if os.name == "nt":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Auditoria estática somente leitura de cibersegurança e Cloudflare.")
    parser.add_argument("caminho", nargs="?", default=Path("."), type=Path)
    parser.add_argument("--mode", choices=("all", "security", "cloudflare"), default="all")
    args = parser.parse_args()
    try:
        relatorio = auditar(Path(os.path.abspath(args.caminho)), args.mode)
    except (OSError, UnicodeError, RecursionError) as exc:
        parser.error(f"Falha ao auditar o alvo: {exc}")
    print(json.dumps(relatorio, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
