---
name: stevanato-skill-ops
description: >-
  NAVEGADOR: operar site, scrape ou dado público via API. SKILL: criar, auditar ou comprimir skills e instruções globais. AGY: montar comando. AGENTS.md, CLAUDE.md e GEMINI.md de projeto vão para code.
license: Apache-2.0 nas partes de skill-evaluation (LICENSE-APACHE); human-browser sem licença declarada; origens e mudanças em NOTICE
---
# Ops
- Escolha 1 modo. Leia só o procedimento e as seções acionadas. Agrupe leituras independentes.
- Prove por estado lido de volta. Pare na decisão do usuário e cite o sinal exato.

| Modo | Quando | Leia em `references/` |
|---|---|---|
| NAVEGADOR | fluxo, teste, formulário, API ou dado de página | `references/navegador.md` |
| CRIAR | nova skill ou reescrita | `references/criar.md` |
| AVALIAR | auditoria, nota, comparação, CI ou otimização | `references/avaliar.md` |
| COMPRIMIR | tamanho de skill ou instrução `.md` | `references/comprimir.md` |
| AGY | antes de montar qualquer comando do `agy` | `references/agy.md` |

- CNPJ, cotação, vaga, artigo, município, candidatura, job board, ATS, Mercado Livre, g1 ou Gmail, leia junto a entrada de `references/sites.md` antes de abrir site.
- NAVEGADOR em API pública conhecida, leia só Paradas, Rota e Fecho. Com UI, leia também `references/snippets.md` só nas linhas dos snippets usados.
- CRIAR, AVALIAR, COMPRIMIR, gate, hook ou edição de fonte, kernel, espelho, instalação ou scripts, leia antes `references/governanca.md`. "Otimizar skill" segue Prioritized Actions em CRIAR ou COMPRIMIR.
- Limites por assunto: texto em `stevanato-skill-prose-ptbr`, código e instruções locais em `stevanato-skill-code`, UI em `stevanato-skill-ui-dopamine`, SEO e `llms.txt` em `stevanato-skill-growth-media`.
