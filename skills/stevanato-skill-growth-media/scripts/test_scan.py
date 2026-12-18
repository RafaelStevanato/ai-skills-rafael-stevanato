#!/usr/bin/env python3
"""Self-check de scan.py, jsonld_check.py e dos dados de assets/. Uso: python3 test_scan.py (sem rede; imprime "ok N")."""
import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True  # motivo: o import abaixo gravaria __pycache__ dentro da skill

import scan

AQUI = Path(__file__).resolve().parent
ASSETS = AQUI.parent / "assets"
ENDPOINT = "https://isitagentready.com/api/scan"
HEADERS = {
    "content-type": "application/json",
    "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
    "referer": "https://isitagentready.com/",
    "origin": "https://isitagentready.com",
}
ORDEM = ("robotsTxt sitemap linkHeaders dnsAid markdownNegotiation robotsTxtAiRules contentSignals webBotAuth apiCatalog "
         "oauthDiscovery oauthProtectedResource authMd mcpServerCard a2aAgentCard agentSkills webMcp ard personalAgentProtocol "
         "x402 mpp ucp acp ap2").split()
GUIAS = {f"references/guia-{g}.md" for g in "descoberta bots api-auth mcp-agentes ard-poppy comercio".split()}
SCRIPT = '<script type="application/ld+json">%s</script>'
done = 0


def check(cond, *info):
    global done
    done += 1
    if not cond:
        sys.exit("FALHOU: " + repr(info))


def roda(script, *args):
    return subprocess.run([sys.executable, str(AQUI / script), *map(str, args)], capture_output=True, encoding="utf-8",
                          stdin=subprocess.DEVNULL, cwd=tmp)


class Resp:
    """Resposta falsa de urlopen: gerenciador de contexto com read()."""

    def __init__(self, corpo):
        self.corpo = corpo

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self):
        return self.corpo


def chama(args, respostas, pasta=None):
    """Roda scan.main com urlopen e sleep trocados -> (exit, stdout, stderr, requisições, pausas)."""
    reqs, pausas, fila = [], [], list(respostas)

    def urlopen(req, timeout=None):
        reqs.append((req, timeout, sorted(p.name for p in Path(pasta).glob("*")) if pasta else []))
        r = fila.pop(0)
        if isinstance(r, Exception):
            raise r
        return Resp(r)

    originais = urllib.request.urlopen, time.sleep
    urllib.request.urlopen, time.sleep = urlopen, pausas.append
    out, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = scan.main([*args, *(["--dir", str(pasta)] if pasta else [])])
    except SystemExit as e:
        rc = e.code
    finally:
        urllib.request.urlopen, time.sleep = originais
    return rc, out.getvalue(), err.getvalue(), reqs, pausas


dados = json.loads((ASSETS / "checks.json").read_text(encoding="utf-8"))
checks = dados["checks"]
chaves = [c["key"] for c in checks]
check(len(checks) == 25 and chaves[:23] == ORDEM and chaves[23:] == ["llmsTxt", "llmsFullTxt"], "25 checks na ordem de enabledChecks", chaves)
check([c["key"] for c in checks if c["category"]] == ORDEM, "23 checks com categoria")
check([sum(c["category"] == k["key"] for c in checks) for k in dados["categories"]] == [4, 1, 3, 10, 5], "totais por categoria")
check([c["key"] for c in checks if c["skill"] is None] == ["ap2"], "skill nulo só em ap2")
check({c["guide"] for c in checks} == GUIAS, "todo guide na lista de guias")
for arq in sorted(ASSETS.glob("*.json")):
    check(isinstance(json.loads(arq.read_text(encoding="utf-8")), (dict, list)), "JSON de assets parseia", arq.name)

exemplo = json.loads((ASSETS / "scan-exemplo.json").read_text(encoding="utf-8"))
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    r = roda("scan.py", "--json", ASSETS / "scan-exemplo.json")
    check(r.returncode == 0 and r.stderr == "" and re.findall(r"^\| .+ \| \d+/(\d+) \|$", r.stdout, re.M) == ["4", "1", "3", "10", "5"],
          "exemplo real: 5 linhas de Summary, totais 4, 1, 3, 10, 5, sem AVISO contrato", r)

    exemplo["checks"]["discoverability"]["robotsTxt"]["status"] = "pass"
    exemplo["checks"]["discoverability"]["sitemap"]["status"] = "unableToCheck"
    (tmp / "variante.json").write_text(json.dumps(exemplo), encoding="utf-8")
    r = roda("scan.py", "--json", tmp / "variante.json")
    md = r.stdout
    status = {c["key"]: exemplo["checks"][c["category"]][c["key"]]["status"] for c in checks if c["category"]}
    blocos = [(scan.ICONE[status[c["key"]]], c["name"]) for c in checks if status.get(c["key"]) in ("fail", "neutral")]
    check(r.returncode == 0 and "| Discoverability | 1/4 |" in md and "### Commerce (Optional) (0/5)" in md, "placar conta só pass", r)
    check(len(blocos) == 21 and re.findall(r"^#### (\S+) (.+)$", md, re.M) == blocos, "1 bloco por fail ou neutral, nenhum para pass nem unableToCheck")
    check(f"- {scan.ICONE['pass']} **robots.txt** - " in md and "- `unableToCheck` **sitemap.xml** - " in md, "Details: ícone por status")
    ap2 = md.split(f"#### {scan.ICONE['neutral']} AP2\n")[1].split("\n## ")[0]
    check("Docs: https://ap2-protocol.org/" in ap2 and "Skill:" not in ap2 and "Reference" not in ap2, "ap2 sem Skill e sem Reference", ap2)
    check(md.count("\nSkill: https://isitagentready.com/.well-known/agent-skills/") == md.count("Reference: [") == 20, "Skill e Reference nos outros 20 blocos")
    check("## Next Level\n\n**Level 1 - Basic Web Presence**\n\nTo reach the next level, implement:\n- Publish /robots.txt with clear crawl rules\n" in md,
          "bloco Next Level", md[-400:])

    exemplo["checks"]["discovery"]["novoCheck"] = {"status": "skipped", "message": "m\n```\nn"}
    (tmp / "deriva.json").write_text(json.dumps(exemplo), encoding="utf-8")
    r = roda("scan.py", "--json", tmp / "deriva.json")
    check(r.returncode == 0 and r.stderr == "AVISO contrato: example.com: check novo: discovery.novoCheck; status novo: discovery.novoCheck = skipped\n"
          and "\n- `skipped` **novoCheck** - m ``` n\n" in r.stdout, "deriva de contrato: AVISO no stderr, exit 0, mensagem em 1 linha", r)
    del exemplo["checks"]["discovery"]["novoCheck"]

    falta = json.loads(json.dumps(exemplo))
    del falta["checks"]["discoverability"]["sitemap"], falta["level"]
    falta["checks"]["novaCat"] = {"x": {"status": "pass", "message": ""}}
    (tmp / "falta.json").write_text(json.dumps(falta), encoding="utf-8")
    r = roda("scan.py", "--json", tmp / "falta.json")
    check(r.returncode == 0 and r.stderr == "AVISO contrato: example.com: categoria nova: novaCat; chave habilitada sem resposta: sitemap; campo ausente: level\n",
          "--json confere as 23 chaves: categoria nova, chave sem resposta e campo ausente no AVISO", r)
    r = roda("scan.py", "--json", ASSETS / "scan-exemplo.json", tmp / "variante.json", "--dir", tmp / "dupjson")
    check(r.returncode == 1 and "variante.json: --dir: example.com já gravado por outro arquivo" in r.stderr, "--json --dir: 2 arquivos do mesmo host não se sobrescrevem", r)

    (tmp / "velho").mkdir()
    for n in ("example.com.json", "example.com.md"):
        (tmp / "velho" / n).write_text("antigo", encoding="utf-8")
    rc, out, err, _, _ = chama(["example.com"], [TimeoutError("timed out")], tmp / "velho")
    check(rc == 1 and sorted(x.name for x in (tmp / "velho").iterdir()) == [], "re-scan que falha apaga o par antigo", err)

    corpo = json.dumps(exemplo).encode()
    rc, out, err, reqs, pausas = chama(["example.com"], [corpo])
    req, timeout, _ = reqs[0]
    check(rc == 0 and out == md and err == "" and pausas == [], "1 URL: relatório no stdout, sem pausa", err)
    check(req.full_url == ENDPOINT and req.get_method() == "POST" and timeout == 90, "POST no endpoint com timeout=90", req.full_url, timeout)
    check({k.lower(): v for k, v in req.header_items()} == HEADERS, "4 headers literais", req.header_items())
    check(json.loads(req.data) == {"url": "https://example.com", "enabledChecks": ORDEM}, "corpo: URL com https:// e as 23 chaves", req.data)

    rc, out, err, reqs, pausas = chama(["https://a.example/", "http://B.example/x"], [corpo, corpo], tmp / "lote")
    check(rc == 0 and pausas == [2] and reqs[0][2] == [] and "a.example.json" in reqs[1][2],
          "2 URLs: 1 pausa de 2 s e JSON da 1ª gravado antes da 2ª requisição", pausas, reqs[1][2])
    check((tmp / "lote/a.example.json").read_bytes() == corpo and (tmp / "lote/b.example.md").read_text(encoding="utf-8").startswith("# Agent Ready Scan - b.example\n")
          and out.split("\n")[:2] == [f"{h}.example: Level 0 - Not Ready | {tmp / 'lote' / h}.example.md" for h in "ab"], "--dir: resposta crua, relatório e 1 linha por URL", out)

    rc, out, err, reqs, _ = chama(["--agent", "--checks", "ap2,robotsTxt", "example.com"], [b"# Markdown da API\n"])
    check(rc == 0 and out == "# Markdown da API\n" and json.loads(reqs[0][0].data) == {"url": "https://example.com", "enabledChecks": ["robotsTxt", "ap2"], "format": "agent"},
          "--agent envia format=agent e devolve o Markdown sem tocar; --checks restringe na ordem do dado", reqs[0][0].data)

    bloqueio = urllib.error.HTTPError(ENDPOINT, 403, "Forbidden", None, io.BytesIO(b"<html>bloqueio"))
    rc, out, err, reqs, pausas = chama(["a.example", "b.example", "c.example"], [bloqueio, b"<html>", corpo])
    check(rc == 1 and len(reqs) == 3 and pausas == [2, 2] and "scan.py: a.example: HTTPError: HTTP Error 403: Forbidden '<html>bloqueio'\n" in err
          and "scan.py: b.example: " in err and out.startswith("# Agent Ready Scan - c.example\n"), "HTTP 403 e JSON inválido: exit 1 e os demais alvos seguem", err)
    check([chama(a, [], p)[0] for a, p in ((["ftp://example.com"], None), (["--checks", "llmsTxt", "example.com"], None),
                                           (["https://a.example/1", "https://a.example/2"], tmp / "dup"))] == [2, 2, 2], "uso inválido no modo URL: exit 2 antes da rede")

    check([chama([u], [])[0] for u in ("https://exa mple.com", "a..b", "-x-.example", "https://x_y.example")] == [2, 2, 2, 2],
          "host que não é nome DNS válido: exit 2 antes da rede")
    r = roda("scan.py", "a..b", "https://visitante@example.com", "https://example.com:99999")
    check(r.returncode == 2 and "1, 2, 3" in r.stderr and "visitante" not in r.stderr,
          "recusa o lote e identifica as URLs inválidas só pela posição")
    rc, out, err, _, _ = chama(["example.com"], [b"<html>Just a moment...</html>"], tmp / "html")
    check(rc == 1 and not any((tmp / "html").glob("*")), "resposta que não é JSON do scanner: exit 1 e nenhum arquivo gravado", err)
    (tmp / "arquivo").write_text("x", encoding="utf-8")
    check([chama(["example.com"], [], tmp / "arquivo")[0], roda("scan.py", "--json", ASSETS / "scan-exemplo.json", "--dir", tmp / "arquivo").returncode] == [2, 2],
          "--dir que aponta para arquivo: exit 2 antes da rede")

    r = roda("scan.py", "--check", "linkHeaders")
    check(r.returncode == 0 and "resources. For example: Link: </.well-known/api-catalog>" in r.stdout, "recompõe o Fix em uma linha", r)
    r = roda("scan.py", "--check", "robotsTxt,sitemap")
    check(r.returncode == 0 and re.findall(r"^Status no scan: (.*)$", r.stdout, re.M) ==
          ["checks.discoverability.robotsTxt.status", "checks.discoverability.sitemap.status"], "--check em lote mantém a ordem", r)
    check(roda("scan.py", "--check", "robotsTxt,sitemap", "--issue", "erro").returncode == 2, "não reutiliza a mesma mensagem em outro check")
    exemplo["checks"]["discovery"]["novoCheck"] = {"status": "fail", "message": "x"}
    (tmp / "novo.json").write_text(json.dumps(exemplo), encoding="utf-8")
    r = roda("scan.py", "--json", tmp / "novo.json", "--dir", tmp / "novo")
    check(r.returncode == 0 and "confira os prompts de fail e neutral" in r.stderr, "relatório gravado sem molde para fail novo gera AVISO contrato", r)
    r = roda("scan.py", "--check", "webMcp")
    check(r.returncode == 0 and "navigator.modelContext.provideContext()" in r.stdout and "\nGuia: references/guia-mcp-agentes.md\n" in r.stdout
          and "\nStatus no scan: checks.discovery.webMcp.status\n" in r.stdout, "--check webMcp: ficha e molde", r)
    r = roda("scan.py", "--check", "ap2", "--issue", "No A2A Agent Card")
    check(r.returncode == 0 and "\nIssue: No A2A Agent Card\n" in r.stdout and "Skill:" not in r.stdout, "--check ap2 --issue: Issue trocado, sem Skill", r)
    check("\nStatus no scan: sem status no scanner: prove com GET\n" in roda("scan.py", "--check", "llmsTxt").stdout, "--check llmsTxt: sem status no scanner")
    r = roda("scan.py", "--check", "naoExiste")
    check(r.returncode == 2 and r.stdout == "" and len(re.findall(r"^  \w+: ", r.stderr, re.M)) == 25, "chave desconhecida: lista as 25 chaves e sai com 2", r)
    check([roda("scan.py", *a).returncode for a in ((), ("--check",), ("--json", tmp / "nao-existe.json"))] == [2, 2, 2], "scan.py: erro de uso sai com 2")

    faq, produto = ASSETS / "jsonld-faqpage.json", ASSETS / "jsonld-product.json"
    r = roda("jsonld_check.py", faq, produto)
    check(r.returncode == 1 and r.stdout.startswith("jsonld_check: 2 documento(s), 2 FALHA\n") and r.stdout.count(": sobra marcador {{") == 2, "molde reprova por marcador", r)
    cheio = {p: re.sub(r"\{\{.*?\}\}", "valor", p.read_text(encoding="utf-8")) for p in (faq, produto)}
    (tmp / "faq.json").write_text(cheio[faq], encoding="utf-8")
    (tmp / "produto.jsonld").write_text(cheio[produto], encoding="utf-8")
    r = roda("jsonld_check.py", tmp / "faq.json", tmp / "produto.jsonld")
    check(r.returncode == 0 and r.stdout == "jsonld_check: 2 documento(s), 0 FALHA\n", "cópia preenchida passa", r)
    sem_nome, sem_resposta = json.loads(cheio[produto]), json.loads(cheio[faq])
    del sem_nome["name"]
    sem_resposta["mainEntity"][0]["acceptedAnswer"]["text"] = " "
    (tmp / "sem-nome.json").write_text(json.dumps(sem_nome), encoding="utf-8")
    r = roda("jsonld_check.py", tmp / "sem-nome.json")
    check(r.returncode == 1 and r.stdout.endswith(f"FALHA {tmp / 'sem-nome.json'}:1: `Product` sem `name`\n"), "Product sem name reprova", r)
    (tmp / "duas.html").write_text("<head>" + SCRIPT % cheio[faq] + SCRIPT.replace('"', "'") % cheio[produto] + "</head>", encoding="utf-8")
    (tmp / "ruim.html").write_text("<head>" + SCRIPT % cheio[faq] + "\n" + SCRIPT % json.dumps(sem_resposta) + "</head>", encoding="utf-8")
    (tmp / "vazia.html").write_text("<head><script>var a = 1;</script></head>", encoding="utf-8")
    (tmp / "quebrado.json").write_text('{"@context": "https://schema.org", ', encoding="utf-8")
    (tmp / "contexto.json").write_text('{"@context": "https://example.org", "@type": "Thing"}', encoding="utf-8")
    check(roda("jsonld_check.py", tmp / "duas.html").stdout == "jsonld_check: 2 documento(s), 0 FALHA\n", "HTML com 2 blocos válidos passa")
    linha = cheio[faq].count("\n") + 2
    r = roda("jsonld_check.py", tmp / "ruim.html")
    check(r.returncode == 1 and r.stdout == "jsonld_check: 2 documento(s), 1 FALHA\n" + f"FALHA {tmp / 'ruim.html'}:{linha}: bloco 2: `FAQPage`: item 1 de `mainEntity` "
          "não é `Question` com `name` e `acceptedAnswer.text`\n", "HTML com 2 blocos: acusa o bloco 2", r)
    r = roda("jsonld_check.py", tmp / "vazia.html")
    check(r.returncode == 1 and r.stdout.startswith("jsonld_check: 0 documento(s), 1 FALHA\n"), "HTML sem bloco reprova", r)
    r = roda("jsonld_check.py", tmp / "quebrado.json", tmp / "contexto.json")
    check(r.returncode == 1 and ": JSON não parseia (" in r.stdout and r.stdout.endswith(": `@context` sem `schema.org`\n"), "JSON quebrado e contexto fora do schema.org reprovam", r)
    check([roda("jsonld_check.py", *a).returncode for a in ((), (tmp / "nao-existe.json",))] == [2, 2], "jsonld_check.py: sem argumento e arquivo ausente saem com 2")
    casos = {"iri.json": '{"@context": "https://schema.org", "@type": "https://schema.org/FAQPage", "mainEntity": []}',
             "vocab.json": '{"@context": {"@vocab": "https://example.org/schema.org/"}, "@type": "Product", "name": "X"}',
             "lista.json": '{"@context": ["https://schema.org"], "@type": "schema:FAQPage", "mainEntity": [{"@type": "Question", "name": "Q",'
                           ' "acceptedAnswer": [{"@type": "Answer", "text": "A"}]}]}',
             "texto.json": '{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ["x"]}'}
    for n, txt in casos.items():
        (tmp / n).write_text(txt, encoding="utf-8")
    saidas = [roda("jsonld_check.py", tmp / n).stdout.splitlines()[1:] for n in casos]
    check(saidas == [[f"FALHA {tmp / 'iri.json'}:1: `FAQPage` sem `mainEntity`"], [f"FALHA {tmp / 'vocab.json'}:1: `@context` sem `schema.org`"], [],
                    [f"FALHA {tmp / 'texto.json'}:1: `FAQPage`: item 1 de `mainEntity` não é `Question` com `name` e `acceptedAnswer.text`"]],
          "@type em IRI, host do @context, acceptedAnswer em lista e item de mainEntity que não é objeto", saidas)
    (tmp / "muitos.html").write_text((SCRIPT % json.dumps(sem_resposta) + "\n") * 41, encoding="utf-8")
    r = roda("jsonld_check.py", tmp / "muitos.html")
    check(r.returncode == 1 and "41 FALHA" in r.stdout and len(r.stdout.splitlines()) == 42 and "+1 ->" in r.stdout, "avisa o corte sem ocultar falha", r)
print("ok", done)
