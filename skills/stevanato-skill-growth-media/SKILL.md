---
name: stevanato-skill-growth-media
description: >
  Descoberta por agentes e LLMs em site público: scan "agent ready" de domínio (isitagentready), arquivo de descoberta e SEO técnico (`robots.txt`, `sitemap.xml`, `llms.txt`, Content Signals, MCP Server Card, WebMCP, OAuth, x402),
  GEO e AEO (taxa de citação em ChatGPT, Perplexity e AI Overview; schema e JSON-LD) |
  post de Substack (título, slug, assunto de e-mail, Notes, paywall, conversão de grátis para pago) |
  título, slug e meta description de SEO |
  anúncio motion-ad de 15 s para Reels, TikTok, Shorts, Facebook, Instagram e Meta Ads (vídeo promocional, anúncio animado, corte 9:16 ou 1:1, master 2x, re-render):
  use em toda tarefa que audita, cria ou corrige um desses itens. Não use para animação de UI de app, anúncio estático, vídeo longo ou com locução.
license: "Apache-2.0 e CC-BY-NC-4.0, por arquivo; mapa das licenças e do aviso de uso comercial em NOTICE e references/video.md"
---
# Growth Media: tudo que vai a público (arquivo para agente, página, post, vídeo) sai com lastro e fecha com prova
- `S` = pasta deste `SKILL.md`. Comando escrito `S/scripts/...`: troque `S` pelo caminho absoluto e ponha o caminho entre aspas (pode ter espaço).
- **Lastro:** toda afirmação, nome, número, valor de política e asset vem do site real, do dono (quem responde pelo site e escolhe os valores de política) ou da saída de um script desta skill. Sem lastro -> corte, campo nulo ou 1 pergunta ao usuário. Nunca invente preço, endpoint, valor de política nem asset.
- **Trava factual:** antes de pôr cliente, review ou número em texto, leia a Trava factual de `stevanato-skill-prose-ptbr`.
- **Prova:** toda entrega fecha com o bloco Prova do arquivo do modo; item que não rodou sai como `não verificado: <motivo>`, nunca como feito.
  - Armadilha: exit 0 ou `"pass"` aceita forma frouxa e valor sem lastro; confira forma estrita e lastro contra a fonte antes de aceitar (casos vistos: passo 5 de `references/geo.md`, passo 3 de `references/implement.md`, passo 4 de `references/video.md`).

## Roteador (1 modo por tarefa; leia o arquivo do modo antes de agir)
| Modo | Quando | Arquivo |
|---|---|---|
| SCAN | auditar, pontuar ou comparar domínios no scanner (isitagentready.com); ler o status ou o nível de um scan; melhorar a prontidão para agentes sem check nomeado | `references/scan.md` |
| IMPLEMENT | check ou arquivo de descoberta nomeado (`robots.txt`, `sitemap.xml`, Link headers, `llms.txt`, Content Signals, OAuth, MCP Server Card, WebMCP, x402 e os demais); check `fail` de um scan | `references/implement.md` |
| GEO | citação por LLM: GEO, AEO, AI SEO, taxa de citação, página roundup, FAQ com schema, JSON-LD | `references/geo.md` |
| NEWSLETTER | Substack: formatação e SEO de post, assunto de e-mail, Notes, crescimento, conversão de grátis para pago | `references/newsletter.md` |
| VIDEO | anúncio motion-graphics de 15 s, corte 9:16 ou 1:1, master 2x, re-render | `references/video.md` |
- Encadeie SCAN -> IMPLEMENT: cada check `fail` do relatório vira 1 tarefa de IMPLEMENT.
- "SEO técnico": `robots.txt` e `sitemap.xml` -> IMPLEMENT | schema e terminologia -> GEO | SEO de post -> NEWSLETTER.
- Política de crawler de IA no `robots.txt` (`Allow`, `Disallow`, `Content-Signal`), em todo modo: regra Crawler de IA, `references/guia-bots.md`.
- **Site grande** = site cujo `llms.txt` não cabe em 1 janela de contexto: só nele valem o sharding e os demais blocos de `references/conteudo-agentes.md`; fora dele, 1 `/llms.txt` na raiz.
- **Fronteiras:** voz, copy, roteiro, headline e corpo de post -> `stevanato-skill-prose-ptbr` (aqui ficam as regras do canal: limite de caracteres, orçamento de linha, formato, filtro de spam, tom do anúncio e lastro) | landing page, conversão, UI e motion de interface -> `stevanato-skill-ui-dopamine` | operar navegador ou extrair dado exato de página -> `stevanato-skill-ops` | alterar script desta skill -> `stevanato-skill-code`.
- **Exceção de SEO (todo modo):** o texto de título, slug e meta description de SEO fica nesta skill, não em `stevanato-skill-prose-ptbr`.

## Scripts e referências (leia só quando a condição vale)
- **Scripts** (`python3` ou `node`, com o comando do arquivo do modo): `scan.py`: SCAN e IMPLEMENT | `jsonld_check.py`: GEO | `render.cjs`, `fetch-images.cjs`, `contact-sheet.py`: VIDEO.
- **Self-check** (skill recém-instalada, script ou dado alterado): `python3 -B S/scripts/test_scan.py` e `python3 -B S/scripts/test_video.py` imprimem `ok N` e saem com exit 0 | linha `AVISO` no stderr do `test_video.py` = checagem pulada (sem node ou sem Pillow): o VIDEO não roda nesse ambiente. O `-B` impede `__pycache__` na pasta da skill.

| Arquivo | Leia quando |
|---|---|
| `references/guia-descoberta.md`, `references/guia-bots.md`, `references/guia-api-auth.md`, `references/guia-mcp-agentes.md`, `references/guia-ard-poppy.md`, `references/guia-comercio.md` | a linha `Guia` de `scan.py --check` ou `references/implement.md` apontar o guia |
| `references/conteudo-agentes.md` | passo 4.5 do GEO; IMPLEMENT de `llmsTxt`, `llmsFullTxt` ou `markdownNegotiation` em site grande |
| `assets/template-config.md`, `assets/template-geometria.md`, `assets/template-timeline.md`, `assets/template-receitas.md` | o passo de `references/video.md` ou o mapa em uso apontar o arquivo (o ponteiro traz a condição) |
| demais arquivos de `assets/` | o arquivo do modo ou o guia mandar; `assets/checks.json` nunca à mão: `scan.py --check` lê por você |
