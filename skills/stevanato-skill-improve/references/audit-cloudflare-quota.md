# Economia de franquia e borda Cloudflare (leia em --all, --scope=cloudflare ou --scope=security com Cloudflare)
Aplique postura **static-first** e **cache-safe** para operar dentro da franquia sem abrir bypass de segurança. Nunca altere a zona Cloudflare ao vivo sem pedido e credencial explícitos.
Se `N1` estiver limpo, escale `N2`/`N3` (`references/deep-discovery.md`): modele pico 10x e flood de bots no grafo real de requests para deslocar trabalho a build/estático, elevar cache hit efetivo e cortar saltos cliente -> Worker -> D1/KV/R2.

## Tetos de referência do plano Free
| Recurso | Cota Free principal | Gargalo crítico |
|---|---|---|
| Workers e Pages Functions | `100.000` req/dia (conta, reset 00:00 UTC) | `10 ms` CPU/req, `50` subrequests, `6` conexões, `128 MB` RAM |
| Static Assets e Pages | Grátis e ilimitado fora de Worker/Function | `20.000` arquivos, `25 MiB`/arq; Pages: `500` builds/mês |
| Workers KV | `100.000` reads/dia, `1 GB` | Apenas `1.000` writes, deletes e lists/dia |
| D1 | `5.000.000` rows read/dia, `5 GB` | `100.000` rows written/dia; estouro devolve `D1_ERROR` |
| R2 | `10 GB`/mês, egress `$0` | `1.000.000` Class A (Put/List)/mês, `10.000.000` Class B (Get/Head)/mês |
| Durable Objects e Zona | DO Free: só SQLite (`5 GB`) | Zona Free: `5` WAF Custom Rules (sem regex), `1` Rate Limit (IP), `10` Cache Rules, `10` Transform Rules |

## Vetores de economia e endurecimento
| Vetor | Verificação e ação |
|---|---|
| Roteamento static-first | Em Workers Static Assets (`wrangler.*`), remova `run_worker_first: true`; restrinja ao array exato das rotas dinâmicas (`["/api", "/api/*"]`) com exclusões negativas (`"!/assets/*"`), adicione `404.html` estático (`not_found_handling`) e inclua `_routes.json` em `.assetsignore`. Em Pages com `functions/`, mantenha `_routes.json` excluindo assets, ícones, `robots.txt` e `sitemap.xml`. |
| Fechar bypass de borda | Com Custom Domain ou `routes` de produção, defina `workers_dev = false` e `preview_urls = false` (ou proteja previews com Access) para bloquear acesso direto que pula WAF, Rate Limit e Cache Rules. Em origem externa, restrinja via Tunnel, Authenticated Origin Pulls ou allowlist de IPs Cloudflare. |
| Cache em camadas (cache-safe) | Aplique `Cache-Control: public, max-age=31536000, immutable` em assets com hash e `public, max-age=60, s-maxage=300, stale-while-revalidate=600` + `ETag` em respostas públicas semi-estáticas. Use `caches.default` em leituras caras de D1/KV/R2 (normalizando `utm_*`/`fbclid`). Trava **cache-safe**: nunca cacheie publicamente rota com `Set-Cookie`, `Authorization` ou dado privado (`private, no-store`). |
| D1 (rows read/write) | Crie `CREATE INDEX IF NOT EXISTS` para toda coluna em `WHERE`, `JOIN` e `ORDER BY` de tabela crescente e valide ausência de `SCAN TABLE` com `EXPLAIN QUERY PLAN`. Troque `SELECT *` por colunas explícitas, imponha `LIMIT` rígido, troque `OFFSET` alto por cursor, agrupe escritas com `db.batch([...])` e cacheie `COUNT(*)`. |
| KV (teto de 1.000 writes/dia) | Elimine `KV.put`/`delete`/`list` em hot paths (contador, log, rate limit por IP, sessão por hit); migre escrita frequente para D1, DO SQLite, Workers Rate Limiting binding ou Analytics Engine. Passe `{ cacheTtl: 300 }` (mínimo 30s) em `KV.get` estáveis e consolide chaves lidas juntas em 1 JSON. |
| R2 (Class A e B) | Sirva objetos públicos via Custom Domain do R2 + CDN Cache com `Cache-Control` longo (hit no CDN consome 0 Class B e 0 Worker), evitando proxy por Worker. Elimine `bucket.list()` em fluxo de request (use índice no D1) e deduplicação por hash antes de `PUT`. |
| CPU, subrequests, polling e DO | Rejeite payload grande/inválido e método não suportado antes de ler JSON ou tocar D1/KV/R2. Elimine polling cliente `< 15s` sem `document.hidden`/backoff/`ETag` (100 abas a 5s = ~1,7M req/dia). Prefira Web Crypto nativa, `ctx.waitUntil` só para pós-resposta leve e **WebSocket Hibernation API** (`ctx.acceptWebSocket`) em Durable Objects. |
| Borda na Zona Free (WAF/RL) | WAF e Rate Limit executam antes de Workers e Cache, poupando 100% da cota em tráfego abusivo. Sem IaC no repo, entregue na fase 7 receita pronta para o painel: WAF bloqueando scanners (`/.env`, `/.git`, `/wp-login.php`, `/xmlrpc.php`, `.php` fora de PHP) sem regex, 1 Rate Limit por IP em `10s` na rota `POST`/auth mais cara, Turnstile grátis em formulários e Cache Rules com bypass por cookie de sessão. |

## Procedimento
1. Confirme presença de Cloudflare (`wrangler.*`, `_routes.json`, `_headers`, `functions/`, `@cloudflare/*`, Terraform `cloudflare` ou CI).
   - Sem Cloudflare no projeto, encerre este eixo como `N/A (sem Cloudflare no projeto)`.
   - Com Cloudflare, rode `python3 -B "$S/scripts/audit_sec_cf.py" --mode cloudflare "$ALVO"` (somente leitura, seguro em `--dry-run`).
   - Pronto quando cada recurso Cloudflare ativo e cada dreno de cota estiver listado com `arquivo:linha` e limite afetado.
2. Aplique no repositório por maior economia e menor risco:
   - Ordem: (a) fechar `workers_dev`/`preview_urls` em prod com Custom Domain, (b) corrigir `run_worker_first`/`_routes.json`/`not_found_handling`, (c) headers **cache-safe** e `cacheTtl` em KV, (d) índices D1, `LIMIT`/cursor e corte de `KV.put`/polling/proxy R2.
   - Fora de `--dry-run`, prove por teste focal ou validação local de config (`wrangler deploy --dry-run` se instalado, sem publicar).
   - Pronto quando cada mudança no repo preservar contratos e invariante **cache-safe**, com prova executada ou limitação registrada.
3. Para controles fora do Git (5 WAF Custom Rules, 1 Rate Limit, Cache Rules, Bot Fight Mode, R2 Custom Domain, Turnstile), entregue receita exata pronta para colar no painel ou via IaC existente.
   - Pronto quando o relato separar **aplicado no repo** de **pendente no painel Cloudflare**, sem atribuir economia em produção não medida.

## Armadilhas
- `public/_headers` no Pages **não** aplica a respostas de `functions/*` nem SSR; repita headers de segurança e `Cache-Control` no middleware da Function ou em Transform Rules.
- `caches.default` é no-op em `*.workers.dev` e em previews isolados; valide hits da Cache API apenas em Custom Domain de zona proxied.
- `run_worker_first: true` no Free derruba até arquivos estáticos com `429` ao atingir 100k req/dia; prefira array seletivo com exclusões negativas (`!/assets/*`).
- WAF Free rejeita regex (`matches`); monte as 5 Custom Rules apenas com `contains`, `starts_with`, `ends_with` e `in { ... }`.
- Bot Fight Mode no Free é global e não aceita exceção por Custom Rule; confira webhooks e integrações antes de recomendar ativação.
