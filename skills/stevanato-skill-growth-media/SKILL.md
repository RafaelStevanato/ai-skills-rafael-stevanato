---
name: stevanato-skill-growth-media
description: >-
  Site público: scan "agent ready" (isitagentready), check de descoberta por agentes (llms.txt), SEO técnico, GEO/AEO e JSON-LD.
  Título, slug e meta description de SEO. Substack. Motion-ad de 15 s (Reels, TikTok, Shorts, Meta).
  Não use para UI de app, anúncio estático, vídeo longo ou com locução.
license: "Apache-2.0 e CC-BY-NC-4.0, por arquivo; mapa das licenças e do aviso de uso comercial em NOTICE e references/video.md"
---
# Growth Media
- Exija **Lastro** para cada afirmação, nome, número, política e asset no site real, com o dono ou nos scripts da skill. Sem fonte, corte, use campo nulo ou faça 1 pergunta. Nunca invente preço, endpoint, política nem asset.
- Antes de pôr cliente, review ou número em texto, leia a **Trava factual** de `stevanato-skill-prose-ptbr`.
- Feche com a **Prova** do modo. Confira forma estrita e lastro na fonte mesmo com exit 0 ou `"pass"`. O que não rodou sai como `não verificado: <motivo>`, nunca como feito.
- Pare ao provar ou se faltar decisão do dono. Por falha, tente mais 1 vez só com causa corrigida ou erro transitório. Se persistir, devolva o sinal e a pendência.
- **Rodada de melhoria:** a partir do estado atual do site, escale além de checks básicos para ganho real de descoberta, citação e conversão em vez de ajustes cosméticos.
- **4 travas de melhoria:** preserve headers e políticas de segurança, sirva arquivos de descoberta de forma estática/cacheável (sem queimar franquia Cloudflare) e evite inflar docs ou contexto a longo prazo (`zero-bloat`).

## Roteador
Leia só o trecho do modo e os ponteiros acionados. Substitua `S` pelo caminho absoluto desta pasta e ponha o caminho entre aspas nos comandos (`S/scripts/...`).

| Pedido | Modo e leitura |
|---|---|
| Auditar ou comparar domínios, interpretar scan, melhorar prontidão sem check nomeado | SCAN em `references/scan.md` até Prova. Para interpretar, vá direto à seção pedida |
| "SEO técnico" de descoberta, check ou arquivo nomeado (`robots.txt`, `sitemap.xml`, `llms.txt`), cada `fail` a corrigir após SCAN | IMPLEMENT em `references/implement.md` |
| Citação por LLM, terminologia e metadados SEO, roundup, FAQ, schema e JSON-LD | GEO em `references/geo.md`, abertura e passos da ação |
| Substack, inclusive SEO de post e conversão de grátis para pago | NEWSLETTER em `references/newsletter.md`, escopo, passos pelo `goal` e Prova |
| Motion-ad novo, 9:16, 1:1, master 2x ou re-render | VIDEO em `references/video.md`, abertura e roteiro do formato |

- Mantenha aqui regras do canal e texto de título, slug e meta description de SEO. Voz, copy, roteiro, headline e corpo de post vão a `stevanato-skill-prose-ptbr`.
- Landing page, conversão e motion de UI vão a `stevanato-skill-ui-dopamine`, navegador e dado exato de página a `stevanato-skill-ops`, alteração de scripts a `stevanato-skill-code`.
- Após instalação ou mudança de dados ou scripts de SCAN, IMPLEMENT ou GEO, exija `ok N` e exit 0 de `python3 -B S/scripts/test_scan.py`. Para VIDEO, siga o preflight.
