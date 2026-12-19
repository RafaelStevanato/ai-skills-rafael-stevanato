# Cibersegurança (leia em --all, --scope=security ou quando código tocar auth, entrada, segredos ou rede)
Aplique postura **fail-closed** e **least-privilege** na fronteira compartilhada. Exija `arquivo:linha`, vetor de exploração e prova por achado; nunca enfraqueça auth ou validação para passar teste.
Se `N1` estiver limpo, escale `N2`/`N3` (`references/deep-discovery.md`): modele cadeias de 2 passos no estado atual (IDOR indireto, corrida TOCTOU, replay de webhook, cache deception, DoS lógico/custo e confiança entre serviços).

| Superfície | Verificação e correção |
|---|---|
| Auth e sessão | Compare tokens e HMAC em tempo constante (`timingSafeEqual` / `compare_digest`). Fixe algoritmo JWT explícito (rejeite `alg: none`), valide `iss`/`aud`/`exp`, elimine fallback hardcoded (`env.SECRET \|\| 'dev'`) e configure cookies com `HttpOnly`, `Secure`, `SameSite=Lax\|Strict` e rotação no login. |
| AuthZ, tenant e mass assignment | Exija verificação de posse (`user_id`/`tenant_id`) no servidor em toda leitura, mutação, download e webhook, nunca só na UI. Extraia campos por allowlist (`zod`/`pydantic`), sem passar `req.body` direto para ORM ou SQL. |
| Injeção e caminhos | Parametrize todo SQL (`?`, `$1`, ORM bindings) e use allowlist em `ORDER BY`/`LIMIT`. Troque `exec`/`shell=True` por lista de args sem shell. Resolva caminhos (`path.resolve`) e afirme prefixo dentro da raiz canônica contra `../` e symlinks. |
| XSS, prototype e upload | Elimine `dangerouslySetInnerHTML`, `innerHTML`, `document.write`, `eval`, `new Function` e `javascript:`/`data:` em `href`/`src` (use sanitizador dedicado se HTML rico for obrigatório). Bloqueie `__proto__`/`constructor`/`prototype` em merges dinâmicos. Valide upload por magic bytes, limite de tamanho, nome aleatório e `Content-Disposition: attachment`. |
| SSRF, redirect e webhooks | Em HTTP para URL influenciada por usuário, exija `https:`, bloqueie IPs privados, loopback e metadata (`127.0.0.0/8`, `10.0.0.0/8`, `169.254.169.254`, `::1`, `fc00::/7`) após DNS e recuse redirects cegos. Aceite `next`/`returnTo` só como path `/` (nunca `//`). Valide HMAC sobre raw body e janela `<= 5 min` em webhooks. |
| Headers, CORS e CSRF | Proíba `Access-Control-Allow-Origin: *` ou reflexão de `Origin` com `Access-Control-Allow-Credentials: true`. Emite `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, `X-Frame-Options: DENY` (ou `frame-ancestors`) e CSP sem `unsafe-eval`. Proteja mutação por cookie com `Origin`/CSRF. |
| Abuso, DoS e LLM | Imponha limite de payload, paginação (`LIMIT`), timeout em `fetch`/DB e rate limit em rotas sensíveis (login, signup, reset, OTP, busca cara, IA). Elimine regex com risco de ReDoS sobre entrada externa. Em fluxos de LLM, isole instrução de sistema de dado externo, valide schema antes de chamar tools e limite tokens por usuário. |
| Segredos, PII e logs | Proíba segredo em código, fixtures, erro 5xx, sourcemap público (`sourcemap: false` em prod) e variável de bundle cliente (`NEXT_PUBLIC_*`, `VITE_*`, `PUBLIC_*`, `REACT_APP_*`). Mascare `Authorization`, `Cookie`, senhas, tokens e PII em logs; nunca registre `req.headers` ou `env` inteiro. |
| Supply-chain e CI | Trave versões via lockfile (`npm ci`, `--frozen-lockfile`, `--locked`). Em `.github/workflows/*.yml`, fixe `permissions:` mínimo, rejeite `pull_request_target` com checkout do PR e passe `${{ github.event.* }}` via `env:`, nunca interpolado em `run:`. |

## Procedimento
1. Rode `python3 -B "$S/scripts/audit_sec_cf.py" --mode security "$ALVO"` (somente leitura, seguro em `--dry-run`).
   - Cruze os achados com rotas públicas, auth, middlewares, build e CI. Classifique em `CRITICO`, `ALTO`, `MEDIO` ou `BAIXO` exigindo vetor real; descarte falsos positivos com evidência.
   - Pronto quando todo achado tiver severidade, `arquivo:linha`, vetor de exploração e destino (corrigir no repo | rotação/ação manual | descartado).
2. Corrija na fronteira compartilhada, nunca duplicando checagens nos callers.
   - Fora de `--dry-run`, crie ou estenda teste focal por correção `CRITICO`/`ALTO` provando bloqueio do ataque (`401`/`403`/`400`/header) e preservação do fluxo legítimo.
   - Em alteração de CSP, CORS ou cookie em projeto com UI, inclua conferência de console e rede na fase 4.
   - Pronto quando cada correção retida tiver prova negativa e positiva sem quebra de contrato.
3. Fora de `--dry-run`, confirme `verify_gate.sh --scan` limpo e rode o auditor nativo já instalado (`npm audit --omit=dev`, `pnpm audit --prod`, `pip-audit`, `cargo audit`, `govulncheck`), sem baixar binários.
   - Com segredo já commitado antes da rodada, remova da árvore atual, masque no relato e emita alerta bloqueante de rotação imediata sem reescrever histórico.
   - Pronto quando zero segredos ativos restarem e toda CVE de dependência tiver patch aplicado ou risco residual registrado.

## Armadilhas
- Reflexão de `Origin` em `Access-Control-Allow-Origin` junto com `Allow-Credentials: true` abre sessão autenticada a qualquer origem; use allowlist exata.
- `script-src 'self'` sem nonce/hash quebra scripts inline de hidratação (Next.js/Astro/Vite); valide no navegador ou comece com `Content-Security-Policy-Report-Only` sem prova visual.
- Prefixos `NEXT_PUBLIC_*`, `VITE_*`, `PUBLIC_*` e `REACT_APP_*` embutem o valor em texto plano no JS do cliente; nunca coloque `SERVICE_ROLE`, secret ou token privado neles.
- Resposta com `Set-Cookie`, sessão ou `Authorization` servida com `Cache-Control: public` ou `s-maxage` vaza dados entre usuários (Web Cache Deception); fixe `Cache-Control: private, no-store` em rotas autenticadas.
