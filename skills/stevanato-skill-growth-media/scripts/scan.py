#!/usr/bin/env python3
"""Scan de prontidão para agentes no scanner isitagentready.com: relatório Markdown com 1 molde de correção por check `fail` ou `neutral`.

Uso:
  scan.py URL [URL ...] [--dir PASTA] [--checks c1,c2] [--agent]
  scan.py --json ARQUIVO [ARQUIVO ...] [--dir PASTA]
  scan.py --check CHAVE [--issue "TEXTO"]
  scan.py --check CHAVE1,CHAVE2

  URL       1 POST por URL (URL sem esquema ganha https://) e 2 s entre requisições; o relatório vai ao stdout.
  --dir     grava PASTA/<host>.json (resposta crua) e PASTA/<host>.md, relê o relatório e imprime 1 linha por alvo.
  --checks  restringe o scan às chaves listadas (padrão: as 23 chaves com categoria de assets/checks.json).
  --agent   envia "format": "agent" e devolve o Markdown da API sem tocar (com --dir: PASTA/<host>.agent.md).
  --json    monta o mesmo relatório de uma resposta salva (API ou MCP scan_site), sem rede.
  --check   imprime a ficha do check e o molde de correção; CHAVE ausente ou desconhecida lista as 25 chaves.

Deriva de contrato (a resposta foge de assets/checks.json): 1 linha "AVISO contrato: ..." no stderr; o exit não muda.
Exit: 0 | 1 = rede, HTTP ou JSON inválido em pelo menos 1 alvo (os demais seguem) | 2 = uso. Nunca lê stdin.
"""
import argparse
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

ASSETS = Path(__file__).resolve().parent.parent / "assets"
ENDPOINT = "https://isitagentready.com/api/scan"
# invariante: a proteção da Cloudflare na frente do scanner exige User-Agent, Referer e Origin em toda requisição
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
    "Referer": "https://isitagentready.com/",
    "Origin": "https://isitagentready.com",
}
SKILL_URL = "https://isitagentready.com/.well-known/agent-skills/{}/SKILL.md"
ICONE = {"pass": "✅", "fail": "❌", "neutral": "⬜"}
STATUS = {*ICONE, "unableToCheck"}  # invariante: unableToCheck não tem ícone; o relatório mostra o nome do status


def molde(c, issue):
    """Molde de correção de 1 check: Goal, Issue, Fix, Skill (ausente sem sub-skill) e Docs."""
    fix = " ".join(c["fix"]) if isinstance(c["fix"], list) else c["fix"]
    partes = [f"Goal: {c['goal']}", f"Issue: {issue}", f"Fix: {fix}"]
    if c["skill"]:
        partes.append("Skill: " + SKILL_URL.format(c["skill"]))
    return "\n\n".join(partes + [f"Docs: {c['docs']}"])


def relatorio(r, host, dados):
    """Relatório Markdown de 1 resposta do scanner."""
    moldes = {c["key"]: c for c in dados["checks"]}
    conhecidas = {c["key"] for c in dados["categories"]}
    resumo, detalhes, prompts = [], [], []
    for cat in dados["categories"] + [{"key": k, "name": k} for k in r["checks"] if k not in conhecidas]:
        veio = r["checks"].get(cat["key"], {})
        chaves = [k for k in moldes if k in veio] + [k for k in veio if k not in moldes]
        placar = f"{sum(veio[k].get('status') == 'pass' for k in chaves)}/{len(chaves)}"
        resumo.append(f"| {cat['name']} | {placar} |")
        detalhes += [f"### {cat['name']} ({placar})", ""]
        for k in chaves:
            c, st = moldes.get(k), veio[k].get("status")
            msg = " ".join(str(veio[k].get("message", "")).split())  # motivo: texto de terceiro em 1 linha não fecha a cerca do molde
            icone = ICONE.get(st) or f"`{st}`"
            detalhes.append(f"- {icone} **{c['name'] if c else k}** - {msg}")
            if c and st in ("fail", "neutral"):
                prompts += [f"#### {icone} {c['name']}", "", f"**Issue:** {msg}", "", "```", molde(c, msg), "```", ""]
                if c["skill"]:
                    prompts += [f"> 📖 Reference: [{c['skill']}/SKILL.md]({SKILL_URL.format(c['skill'])})", ""]
        if chaves:
            detalhes.append("")
    proximo = ["No next level in the scan response."]
    nl = r.get("nextLevel")
    if isinstance(nl, dict):
        proximo = [f"**Level {nl.get('target')} - {nl.get('name')}**", "", "To reach the next level, implement:"]
        proximo += [f"- {q.get('description')}" for q in nl.get("requirements") or [] if isinstance(q, dict)]
    return "\n".join([
        f"# Agent Ready Scan - {host}", "",
        f"> **Score:** Level {r.get('level')} - {r.get('levelName')}",
        f"> **Scanned:** {r.get('scannedAt')}",
        f"> **Link:** [View online](https://isitagentready.com/{host})", "",
        "## Summary", "", "| Category | Score |", "|----------|-------|", *resumo, "",
        "## Details", "", *detalhes,
        "## 🔧 How to Implement - Agent Prompts", "", *(prompts or ["No check with status `fail` or `neutral`.", ""]),
        "## Next Level", "", *proximo,
    ]) + "\n"


def deriva(r, dados, habilitadas=()):
    """Itens em que a resposta foge de assets/checks.json (vazio = contrato de pé)."""
    categorias = {c["key"] for c in dados["categories"]}
    esperado = {(c["category"], c["key"]) for c in dados["checks"]}
    veio = {(cat, k): v.get("status") for cat, checks in r["checks"].items() for k, v in checks.items()}
    grupos = {
        "categoria nova": [cat for cat in r["checks"] if cat not in categorias],
        "check novo": [f"{cat}.{k}" for cat, k in veio if cat in categorias and (cat, k) not in esperado],
        "status novo": [f"{cat}.{k} = {st}" for (cat, k), st in veio.items() if st not in STATUS],
        "chave habilitada sem resposta": [k for k in habilitadas if k not in {k for _, k in veio}],
        "campo ausente": [k for k in ("level", "levelName", "scannedAt") if k not in r],
    }
    return [f"{nome}: {', '.join(itens)}" for nome, itens in grupos.items() if itens]


def resposta(texto):
    """Objeto da resposta do scanner; ValueError se o texto não é JSON com `checks` no formato do scanner."""
    r = json.loads(texto)
    checks = r.get("checks") if isinstance(r, dict) else None
    if not (isinstance(checks, dict) and all(isinstance(v, dict) and all(isinstance(x, dict) for x in v.values()) for v in checks.values())):
        raise ValueError(f"JSON sem `checks` no formato do scanner: {texto[:200]!r}")
    return r


def host_de(url):
    """Hostname em minúsculas de uma URL http ou https; None se a URL não serve ou o host não é nome DNS válido."""
    try:
        p = urlsplit(url)
        if p.username is not None or p.port == 0:
            return None
        h = p.hostname or ""
        rotulos = h.encode("idna").decode("ascii").split(".")
    except (ValueError, UnicodeError):
        return None
    # motivo: host com erro de digitação ("exa mple.com") ia por POST ao scanner, um terceiro, e voltava HTTP 400 com exit 1
    if p.scheme not in ("http", "https") or not all(re.fullmatch(r"[a-z0-9]([a-z0-9-]*[a-z0-9])?", x) for x in rotulos):
        return None
    return h


def sai(pasta, nome, texto, linha):
    """Com --dir grava PASTA/nome e imprime 1 linha; sem --dir manda o texto ao stdout."""
    if not pasta:
        sys.stdout.write(texto)
        return
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / nome).write_bytes(texto.encode("utf-8", "backslashreplace"))
    print(f"{linha} | {pasta / nome}")


def ficha(dados, chave, issue):
    """Imprime a ficha e o molde de correção de 1 check; chave fora de assets/checks.json lista as chaves e devolve 2."""
    moldes = {c["key"]: c for c in dados["checks"]}
    chaves = dict.fromkeys(chave.split(","))
    if chaves.keys() - moldes.keys():
        print(f"scan.py: --check pede 1 destas {len(dados['checks'])} chaves:", file=sys.stderr)
        for x in dados["checks"]:
            print(f"  {x['key']}: {x['name']}", file=sys.stderr)
        return 2
    categorias = {k["key"]: k["name"] for k in dados["categories"]}
    for k in chaves:
        c = moldes[k]
        cat = categorias.get(c["category"])
        print(f"Check: {c['name']} ({c['key']})")
        print(f"Categoria: {cat} ({c['category']})" if cat else "Categoria: nenhuma")
        print(f"Critério: {c['pass']}")
        print(f"Guia: {c['guide']}")
        print("Status no scan: " + (f"checks.{c['category']}.{c['key']}.status" if cat else "sem status no scanner: prove com GET"))
        print(f"\n```\n{molde(c, issue)}\n```")
    return 0


def main(argv):
    p = argparse.ArgumentParser(prog="scan.py", usage=argparse.SUPPRESS, description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("alvos", nargs="*", help=argparse.SUPPRESS)
    p.add_argument("--json", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--agent", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--dir", help=argparse.SUPPRESS)
    p.add_argument("--checks", help=argparse.SUPPRESS)
    p.add_argument("--check", nargs="?", const="", help=argparse.SUPPRESS)
    p.add_argument("--issue", help=argparse.SUPPRESS)
    a = p.parse_args(argv)
    dados = json.loads((ASSETS / "checks.json").read_text(encoding="utf-8"))
    if a.check is not None:
        if a.alvos or a.json or a.agent or a.dir or a.checks:
            p.error("--check só combina com --issue")
        if a.issue is not None and "," in a.check:
            p.error("--issue pede uma só chave")
        return ficha(dados, a.check, a.issue or "{issue}")
    if a.issue is not None or not a.alvos or (a.json and (a.agent or a.checks)):
        p.error("uso: URL... [--dir PASTA] [--checks c1,c2] [--agent] | --json ARQUIVO... [--dir PASTA] | --check CHAVE [--issue TEXTO]")
    pasta, erros = Path(a.dir) if a.dir else None, 0
    if pasta and pasta.exists() and not pasta.is_dir():
        p.error(f"--dir não é pasta: {pasta}")

    def publica(r, host, habilitadas=()):
        itens = deriva(r, dados, habilitadas)
        sai(pasta, f"{host}.md", relatorio(r, host, dados), f"{host}: Level {r.get('level')} - {r.get('levelName')}")
        if pasta:
            md = (pasta / f"{host}.md").read_text(encoding="utf-8")
            if len(re.findall(r"^\| .+ \| \d+/\d+ \|$", md, re.M)) != 5 or "\n## Next Level\n" not in md:
                itens.append("confira Summary e Next Level")
            if len(re.findall(r"^- (❌|⬜) ", md, re.M)) != md.count("\n#### "):
                itens.append("confira os prompts de fail e neutral")
        if itens:
            print(f"AVISO contrato: {host}: " + "; ".join(itens), file=sys.stderr)

    habilitadas = [c["key"] for c in dados["checks"] if c["category"]]
    if a.json:
        if faltam := [f for f in a.alvos if not Path(f).is_file()]:
            p.error("arquivo inexistente: " + ", ".join(faltam))
        vistos = set()
        for arq in a.alvos:
            try:
                r = resposta(Path(arq).read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                erros += 1
                print(f"scan.py: {arq}: {e}", file=sys.stderr)
                continue
            host = host_de(str(r.get("url"))) or Path(arq).stem
            if pasta and host in vistos:
                erros += 1
                print(f"scan.py: {arq}: --dir: {host} já gravado por outro arquivo", file=sys.stderr)
                continue
            vistos.add(host)
            publica(r, host, habilitadas)  # invariante: resposta salva também é conferida contra as 23 chaves
        return 1 if erros else 0

    if a.checks:
        pedidas = [k.strip() for k in a.checks.split(",") if k.strip()]
        if ruins := [k for k in pedidas if k not in habilitadas]:
            p.error("--checks: chave sem status no scanner: " + ", ".join(ruins))
        habilitadas = [k for k in habilitadas if k in pedidas]
    urls = [u if "://" in u else "https://" + u for u in a.alvos]
    hosts = [host_de(u) for u in urls]
    if ruins := [str(i) for i, h in enumerate(hosts, 1) if not h]:
        p.error("Use HTTP ou HTTPS com domínio e porta válidos, sem credenciais. Revise os alvos " + ", ".join(ruins))
    if pasta and len(set(hosts)) < len(hosts):
        p.error("--dir: 2 URLs do mesmo host gravariam o mesmo arquivo")
    for i, (url, host) in enumerate(zip(urls, hosts)):
        if i:
            time.sleep(2)
        corpo = {"url": url, "enabledChecks": habilitadas, **({"format": "agent"} if a.agent else {})}
        if pasta:  # motivo: re-scan que falha não pode deixar o par .json/.md antigo passar por novo
            for velho in [f"{host}.agent.md"] if a.agent else [f"{host}.json", f"{host}.md"]:
                (pasta / velho).unlink(missing_ok=True)
        try:
            req = urllib.request.Request(ENDPOINT, data=json.dumps(corpo).encode(), headers=HEADERS)
            with urllib.request.urlopen(req, timeout=90) as resp:
                cru = resp.read()
            if a.agent:
                sai(pasta, f"{host}.agent.md", cru.decode("utf-8"), f"{host}: Markdown da API")
                continue
            r = resposta(cru.decode("utf-8"))  # invariante: valida antes de gravar; exit 1 deixa o alvo sem par
            if pasta:
                pasta.mkdir(parents=True, exist_ok=True)
                (pasta / f"{host}.json").write_bytes(cru)
        except (OSError, ValueError, http.client.HTTPException) as e:
            erros += 1
            corpo_erro = " " + repr(e.read(200).decode("utf-8", "replace")) if isinstance(e, urllib.error.HTTPError) else ""
            print(f"scan.py: {host}: {type(e).__name__}: {e}{corpo_erro}", file=sys.stderr)
            continue
        publica(r, host, habilitadas)
    return 1 if erros else 0


if __name__ == "__main__":
    for stream in sys.stdout, sys.stderr:
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")  # motivo: o relatório leva ícones; locale sem UTF-8 quebraria a escrita
    sys.exit(main(sys.argv[1:]))
