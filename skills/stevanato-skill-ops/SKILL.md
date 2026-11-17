---
name: stevanato-skill-ops
description: >-
  NAVEGADOR: use para operar site no navegador (ler página, preencher formulário, testar app web, raspar dado, "scrape").
  SKILL: use para criar, auditar, avaliar, otimizar ou comprimir skill ou `.md` de instrução (`SKILL.md`, `CLAUDE.md`, `AGENTS.md`, "evaluate this skill").
  AGY: use antes de montar comando do `agy` (Antigravity).
  Não use para escrever o conteúdo do `CLAUDE.md` ou `AGENTS.md` local de um repositório: isso é de `stevanato-skill-code`.
license: Apache-2.0 nas partes de skill-evaluation (LICENSE-APACHE); human-browser sem licença declarada; origens e mudanças em NOTICE
---
# Ops: navegador, skill e `agy` pelo caminho que prova
Tese: opere pelo caminho de menor **custo** que dá **prova** do resultado e pare na **parada**: custo = menos chamadas, menos linhas | prova = estado lido de volta (verificador, saída de script, campo da resposta), nunca relato | parada = a decisão é do usuário: cite o sinal exato e devolva o passo.
- `S` = caminho absoluto da pasta deste arquivo: troque nos comandos de toda referência e cite entre aspas duplas (`python3 "S/scripts/doc_gate.py"`), porque o caminho pode ter espaço.

## Roteador (1 modo por tarefa; leia o arquivo do modo antes de agir)
| Modo | Quando | Leia e siga |
|---|---|---|
| NAVEGADOR | abre site, lê página, preenche formulário, roda fluxo de vários passos, testa app web no navegador, raspa dado ou procura a API que a página chama | `references/navegador.md` e `references/snippets.md`, na mesma chamada (o passo 2 já roda o snippet 1) |
| CRIAR | cria skill nova ou reescreve uma existente | `references/criar.md` |
| AVALIAR | avalia, audita, dá nota, compara skill ou trava skill em CI | `references/avaliar.md` |
| COMPRIMIR | comprime ou põe no teto skill, `SKILL.md`, `CLAUDE.md`, `AGENTS.md` ou outro `.md` de instrução | `references/comprimir.md` |
| AGY | o comando do `agy` leva `--mode accept-edits` ou `--sandbox`, escolhe modelo ou agente, faz login ou update, ou envia código proprietário ou dado de usuário | `references/agy.md` |
- "Otimizar skill" -> AVALIAR; depois as Prioritized Actions vão a CRIAR (regra ou passo) ou a COMPRIMIR (tamanho).
- Dado público que uma API pode dar (empresa, cotação, vaga, artigo, município) ou tarefa de candidatura, job board, ATS, Mercado Livre, g1 ou Gmail -> leia `references/sites.md` antes de abrir o navegador: a API pública pode dispensá-lo.
- Só conferir teto e bytes de doc de instrução -> `python3 "S/scripts/doc_gate.py" ALVO...`, sem modo (saída e exit: linha Gate de `references/governanca.md`).
- **Fronteiras:** regra de escrita, frase banida e limpeza de texto -> `stevanato-skill-prose-ptbr` | código, teste e gate de diff -> `stevanato-skill-code` | UI -> `stevanato-skill-ui-dopamine` | scan de site, SEO e `llms.txt` -> `stevanato-skill-growth-media`.

## Mapa de referências (fora do arquivo do modo; leia só quando a condição vale)
| Arquivo | Leia quando |
|---|---|
| `references/governanca.md` | antes de gravar em pasta de skill, kernel, espelho ou instalação, fora de CRIAR e COMPRIMIR (ex.: regenerar cópias), ou antes de mexer em `scripts/` desta skill (teste na linha Gate) |
| `references/hooks.md` | o usuário aprova instalar o hook do `doc_gate.py` |
