#!/usr/bin/env python3
"""Testa audit_sec_cf.py sem exigir Git nem Bash; imprime `ok N`."""
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "audit_sec_cf.py"


class CasoAuditSecCf(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def escrever(self, rel: str, conteudo: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(conteudo, encoding="utf-8")

    def rodar(self, *args) -> dict:
        r = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args, str(self.root)],
            capture_output=True, text=True, encoding="utf-8", check=True,
        )
        return json.loads(r.stdout)

    def test_cloudflare_jsonc_quotas_e_bypass(self):
        self.escrever("wrangler.jsonc", """{
          // URL com https://api.example.com deve sobreviver ao parser JSONC
          "name": "app",
          "main": "src/index.ts",
          "routes": [{ "pattern": "app.example.com/*", "custom_domain": true }],
          "preview_urls": true,
          "assets": { "directory": "./public", "run_worker_first": true },
          "kv_namespaces": [{ "binding": "CACHE_KV", "id": "123" }],
          "d1_databases": [{ "binding": "DB", "database_id": "456" }],
          "r2_buckets": [{ "binding": "MEDIA", "bucket_name": "m" }],
        }""")
        self.escrever("src/index.ts", """
export class Sala extends DurableObject {
  async fetch(req: Request, env: any) {
    const pair = new WebSocketPair();
    pair[1].accept();
    const val = await env.CACHE_KV.get("k");
    await env.CACHE_KV.put("k", "1");
    await env.DB.prepare("SELECT * FROM users LIMIT 10 OFFSET 50").all();
    await env.MEDIA.list();
    return new Response(val, {
      headers: { "Set-Cookie": "sid=1", "Cache-Control": "public, s-maxage=300" }
    });
  }
}
setInterval(() => fetch("/api/ping"), 5000);
""")
        self.escrever(".dev.vars", "CF_TOKEN=123\n")
        dados = self.rodar("--mode", "cloudflare")
        self.assertTrue(dados["cloudflare"]["detectado"])
        self.assertIn("d1", dados["cloudflare"]["recursos"])
        self.assertIn("kv", dados["cloudflare"]["recursos"])
        self.assertIn("r2", dados["cloudflare"]["recursos"])
        regras = {a["regra"] for a in dados["cloudflare"]["achados"]}
        esperadas = {
            "cf-workers-dev-exposto",
            "cf-preview-urls-exposto",
            "cf-run-worker-first-global",
            "cf-assets-sem-not-found",
            "cf-kv-write-em-handler",
            "cf-kv-sem-cache-ttl",
            "cf-d1-scan-ou-offset",
            "cf-r2-list-em-handler",
            "cf-do-ws-sem-hibernation",
            "cf-cache-publico-com-auth",
            "cf-polling-agressivo",
            "cf-dev-vars-rastreado",
        }
        self.assertTrue(esperadas <= regras, f"faltaram: {esperadas - regras}")
        self.assertEqual(dados["seguranca"]["achados"], [])

    def test_cloudflare_limpo_sem_falso_positivo(self):
        self.escrever("wrangler.jsonc", """{
          "name": "app",
          "main": "src/index.ts",
          "workers_dev": false,
          "preview_urls": false,
          "routes": [{ "pattern": "app.example.com/*", "custom_domain": true }],
          "assets": { "directory": "./public", "run_worker_first": ["/api/*"], "not_found_handling": "404-page" },
          "kv_namespaces": [{ "binding": "CFG", "id": "1" }],
          "d1_databases": [{ "binding": "DB", "database_id": "2" }]
        }""")
        self.escrever("src/index.ts", """
export async function handle(env: any) {
  const cfg = await env.CFG.get("k", { cacheTtl: 300 });
  const rows = await env.DB.prepare("SELECT id, name FROM users WHERE id > ? LIMIT 20").bind(1).all();
  return new Response(JSON.stringify({ cfg, rows }), {
    headers: { "Cache-Control": "private, no-store", "Set-Cookie": "sid=1; HttpOnly; Secure" }
  });
}
""")
        dados = self.rodar("--mode", "cloudflare")
        self.assertTrue(dados["cloudflare"]["detectado"])
        self.assertEqual(dados["cloudflare"]["achados"], [])

    def test_pages_functions_e_routes(self):
        self.escrever("functions/api/hello.ts", "export const onRequest = () => new Response('ok');\n")
        self.escrever("_headers", "/*\n  X-Content-Type-Options: nosniff\n")
        dados = self.rodar("--mode", "cloudflare")
        regras = {a["regra"] for a in dados["cloudflare"]["achados"]}
        self.assertIn("cf-pages-sem-routes-json", regras)
        self.assertIn("cf-pages-headers-com-functions", regras)

        self.escrever("_routes.json", '{"version": 1, "include": ["/*"], "exclude": []}')
        regras2 = {a["regra"] for a in self.rodar("--mode", "cloudflare")["cloudflare"]["achados"]}
        self.assertNotIn("cf-pages-sem-routes-json", regras2)
        self.assertIn("cf-pages-routes-sem-exclude", regras2)

    def test_seguranca_vetores_e_filtros(self):
        self.escrever("src/api.ts", """
const k = process.env.JWT_SECRET || 'hardcoded-dev';
const pub = process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE;
const sql = db.query(`SELECT id FROM users WHERE email = '${email}'`);
const hdrs = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Credentials": "true" };
const html = <div dangerouslySetInnerHTML={{ __html: userInput }} />;
const safeHtml = <div dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(userInput) }} />;
fetch(url, { rejectUnauthorized: false });
res.cookie("sid", "1", { httpOnly: false });
""")
        self.escrever("vite.config.ts", "export default { build: { sourcemap: true } };\n")
        self.escrever(".github/workflows/ci.yml", """
on: pull_request_target
jobs:
  t:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          ref: ${{ github.event.pull_request.head.sha }}
      - run: |
          echo "titulo: ${{ github.event.pull_request.title }}"
      - env:
          SAFE_TITLE: ${{ github.event.pull_request.title }}
        run: echo "$SAFE_TITLE"
""")
        self.escrever("tests/api.test.ts", "const x = process.env.JWT_SECRET || 'teste';\n")
        self.escrever(".env.example", "JWT_SECRET=\n")
        dados = self.rodar("--mode", "security")
        self.assertFalse(dados["cloudflare"]["detectado"])
        regras = {a["regra"] for a in dados["seguranca"]["achados"]}
        esperadas = {
            "sec-fallback-segredo",
            "sec-secret-prefixo-publico",
            "sec-sql-interpolado",
            "sec-cors-wildcard-credenciais",
            "sec-xss-sink",
            "sec-tls-desabilitado",
            "sec-cookie-inseguro",
            "sec-sourcemap-publico",
            "sec-gha-sem-permissions",
            "sec-gha-injection",
            "sec-gha-pull-request-target",
        }
        self.assertTrue(esperadas <= regras, f"faltaram: {esperadas - regras}")
        # invariante: testes e .env.example não geram falso positivo; DOMPurify.sanitize é poupado
        arquivos = {a["arquivo"] for a in dados["seguranca"]["achados"]}
        self.assertNotIn("tests/api.test.ts", arquivos)
        self.assertNotIn(".env.example", arquivos)
        self.assertEqual(sum(a["regra"] == "sec-xss-sink" for a in dados["seguranca"]["achados"]), 1)
        self.assertEqual(sum(a["regra"] == "sec-gha-injection" for a in dados["seguranca"]["achados"]), 1)
        self.assertIn("content-security-policy", dados["seguranca"]["headers_ausentes_no_repo"])

    def test_nao_web_sem_cloudflare_nao_exige_headers(self):
        self.escrever("cli.py", "def soma(a, b):\n    return a + b\n")
        dados = self.rodar("--mode", "all")
        self.assertFalse(dados["cloudflare"]["detectado"])
        self.assertEqual(dados["resumo"]["total"], 0)
        self.assertEqual(dados["seguranca"]["headers_ausentes_no_repo"], [])


if __name__ == "__main__":
    res = unittest.TextTestRunner(stream=io.StringIO()).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(CasoAuditSecCf)
    )
    for _, tb in res.failures + res.errors:
        print(tb, file=sys.stderr)
    if not res.wasSuccessful():
        sys.exit(1)
    print(f"ok {res.testsRun}")
