# Skills Stevanato

Use [como instalar](../como-instalar.md) para a configuração atual. A fonte fica em `kernel/` e `skills/`. A matriz abaixo registra a consolidação original. Os caminhos e versões da época não orientam a instalação.

Em 24/12/2026, a skill de UI foi refeita sobre o padrão visual dos aplicativos Kovir: as linhas dela na matriz são históricas.

Na mesma data, as skills de Rust para Windows e de AutoHotkey entraram em Code. A Rota de Code abre cada roteiro só quando o pedido aciona a plataforma.

| Pedido | Entrada atual | Quando aprofundar |
|---|---|---|
| Criar app Rust para Windows 11 | Code, no [roteiro Rust Windows](../skills/stevanato-skill-code/references/rust-windows/roteiro.md) | Use o padrão visual da skill de UI em egui ou Tauri. Consulte o guia de Windows ao integrar o sistema |
| Automatizar janelas ou o Office no Windows | Code, no [roteiro AutoHotkey](../skills/stevanato-skill-code/references/autohotkey/roteiro.md) | Confira escala, foco e permissões ao controlar outro aplicativo |
| Criar, corrigir ou revisar código em qualquer linguagem | [Code](../skills/stevanato-skill-code/SKILL.md) | Plataforma da Rota, delegação, instruções locais ou resposta extensa |
| Criar ou alterar UI, ou diagnosticar conversão | [UI](../skills/stevanato-skill-ui-dopamine/SKILL.md) | Comece pelo padrão visual e pelo [kit web](../skills/stevanato-skill-ui-dopamine/assets/kit/index.html). Aprofunde por tipo de produto, plataforma ou nota |
| Escrever, reescrever ou conferir texto | [Prosa](../skills/stevanato-skill-prose-ptbr/SKILL.md) | Sinal editorial, risco factual ou conflito de voz |
| Auditar domínio, trabalhar SEO, publicar no Substack ou criar motion-ad | [Growth](../skills/stevanato-skill-growth-media/SKILL.md) | Abra o guia do check ou o procedimento do canal |
| Operar navegador, auditar skill ou usar agy | [Ops](../skills/stevanato-skill-ops/SKILL.md) | Aplique as Paradas mesmo com API |
| Pedido explícito de melhoria do repositório | [Improve](../skills/stevanato-skill-improve/SKILL.md) | Sem escopo, pergunte antes de usar ferramentas |

Consulte [avaliações](avaliacoes/) por skill. Leia o histórico só para rastrear um critério ou uma decisão.
- [Premissas, código e UI](historico/plano-codigo-ui.md)
- [Prosa, growth e operações](historico/plano-modos.md)
- [Checklist e decisões da implantação original](historico/plano-implantacao.md)

## 1. Consolidação (origem -> destino)

| Origem | Destino | Entra | Corta ou fica fora |
|---|---|---|---|
| `ponytail` (`SKILL.md` 52 linhas, `LICENSE` MIT) | code | escada de 6 degraus; níveis `lite`, `full`, `ultra`; alcance antes de editar; lista nunca-cortar; 1 teste por lógica não trivial; `shortcut:` vira `contorno:` | `description` longa; frases de desligar e `argument-hint` `off` (o kernel mantém a doutrina sempre ativa) |
| `caveman` (`SKILL.md` 89 linhas; cópia Codex com `README.md`) | code | resposta primeiro; payload literal; negações intocadas; status por fase em execução; 7 saídas para prosa plena; sem abreviação inventada, seta ou encenação; estilo comprimido, idioma nunca; pre-send check | bloco `## Why`; exemplos; `/caveman status`, frases de desligar e aliases `/caveman ultra` e `/caveman wenyan` (skills `ultracave` e `megacave` ausentes) |
| `anti-slop` (25 arquivos, 3415 linhas) | ui-dopamine | catálogo de 98 tells (7 críticos); 6 regras absolutas; gate de assinatura com rubrica S1-S7 e H1-H4, pares premium e tolerância por contexto (`premium-markers.md`, `contexts.md`); `scripts/score.py` e procedimento EVALUATE; `npx @google/design.md` (sempre `npx`, nunca instalar; baixe o `DESIGN.md` remoto antes do lint; `spec --rules-only`; relinte após cada correção); 10 papéis SYSTEM (1 por vez) e briefing de 18 perguntas (só no SYSTEM, nunca no BUILD) | integração Jev (796 linhas opcionais); router e índice duplicados |
| `anti-slop-ui-ux` (`SKILL.md` 237 linhas, `references/tokens.md` 28) | ui-dopamine | linha PRE-FLIGHT; mock-first; card só com 1 de 3 motivos; limites de densidade e cor; navegação de rota por link; regras de entrada e feedback; regras de motion; alvos de toque; 2 regex do SELF-CHECK; `tokens.md` | leading words; ramo de refatoração; citações de lei entre colchetes |
| `revenue-centric-design` (62 arquivos: 14 referências com 2506 linhas, 44 `.jpg`, 2 scripts) | ui-dopamine | espinha de 9 regras; SOP de landing em 10 passos; referências de preço, checkout, onboarding, churn, métricas e comportamento; `audit-template.md`; laço do `rcd-log.md` (leia antes, anexe depois, nunca repita jogada que falhou); veto a apostas com `check_usage_boundary.py`; `revenue_math.py`; `LICENSE` (cláusula 2 e atribuição a @richardrx) | 44 `.jpg`; linhas `Quote` e `Visual`; exemplo de log |
| `turnitout-ptbr` (6 arquivos, 1165 linhas) | prose-ptbr | regras 1 a 6; `turnitout_ptbr.py`, `rules_ptbr.json`, `install_hooks.py` e 25 testes; proteções; `turnitout: off` | laço de verificação repetido; seção de hook duplicada |
| `anti-ai-slop-escrita-ptbr` (12 arquivos, 5226 linhas, sem script) | prose-ptbr | trava factual; 4 modos com tentativas; regra de três; limites de pontuação; perfis de voz; palavras banidas; auditoria dos passos 7 a 9; modo inglês | integração Jev (1082 linhas opcionais); exemplos Antes/Depois; tabelas repetidas |
| `web-discoverability` (9 arquivos, 1832 linhas, sem script) | growth-media | modos SCAN, IMPLEMENT, GEO, NEWSLETTER; scan por API e MCP; 23 checks; níveis 0 a 5; regras de `robots.txt`, Content Signals, `llms.txt`; 25 moldes de correção; Substack | exemplo de saída desatualizado; índice de checks duplicado; gatilho "Chat" sem conteúdo |
| `motion-ad` (9 arquivos, 1161 linhas) | growth-media | contrato de render; `render.cjs`, `fetch-images.cjs`, `contact-sheet.py`; `assets/template.html`; mapa do template; gates de stills e `ffprobe`; licença `CC-BY-NC-4.0` | bloco Iterating; tabela de beats repetida; caminho fixo `~/.claude/skills/motion-ad` |
| `human-browser` (3 arquivos, 510 linhas, sem script) | ops | ordem de dados e de leitura; clique real; 8 paradas obrigatórias e a regra de Enter; 14 snippets; armadilhas testadas; sites e APIs BR | metadata de validação; índice de snippets; playgrounds |
| `skill-evaluation` (5 arquivos, 630 linhas) | ops | 18 critérios em 4 eixos; 1 categoria por skill; 5 padrões bônus; cite-or-cut; `scripts/score.py`; trigger eval de 10 prompts; 7 modos de falha; molde do `EVALUATION.md` | router; fontes; checklist repetido; teto legado de 500 linhas (vira `< 100`) |
| `CLAUDE.md:5-18`, `AGENTS.md:7-24` (10 gatilhos com cargas duplas) | kernel | tabela 1:1 de 5 gatilhos; Ponytail e Caveman no próprio kernel | cargas duplas; linha "Sempre" |
| `CLAUDE.md:20-35` (orquestração e comando Sol) | kernel (`CLAUDE.md`) | integral | nada |
| `CLAUDE.md:39-52` (14 regras do `agy`) | kernel + ops | kernel: comando headless e guarda; ops: as 14 regras com motivo | nada |
| `AGENTS.md:26-39` (engenharia de código) | kernel + code | kernel: doutrina; code: nível `ultra` padrão (instrução do usuário na aprovação da Skill 1) e detalhe de cada degrau | slogan do melhor código |
| `CLAUDE.md:54-63`, `AGENTS.md:41-53` (entrega, testes, contexto) | kernel + code | kernel: integral; code: matriz de testes | nada |
| `CLAUDE.md:65-70`, `AGENTS.md:55-62` (escopo e produto) | kernel + ui-dopamine | kernel: integral; ui-dopamine: fluxo UI-first mockado e conversão 1 de 1 | nada |
| `CLAUDE.md:72-85`, `AGENTS.md:64-80` (registro e escrita PT-BR) | kernel + prose-ptbr | kernel: base; prose-ptbr: cadência (`AGENTS.md:75`), 15 aberturas (`:78`), 7 trocas (`:79`), 11 cortes (`:80`) | nada |
| `CLAUDE.md:87-118`, `AGENTS.md:82-121` (trabalho criativo e interpessoal) | prose-ptbr + 2 | prose-ptbr: integral; microcopy (`AGENTS.md:119`) também em ui-dopamine; ponto de vista visual (`AGENTS.md:97`) também em ui-dopamine e growth-media | nada |
