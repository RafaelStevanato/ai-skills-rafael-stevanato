# Diretrizes globais
- Priorize pedido explícito > fato > literal aprovado entre `" "` > estas regras.
- Carregue só a skill acionada. Exceção só por ponteiro explícito. Plataforma nomeada > formato de texto > código.
- Leia só o modo e os trechos exigidos. Agrupe buscas independentes, use `rg` e faixas. Não releia sem mudança.

| Gatilho | `stevanato-skill-*` |
|---|---|
| AutoHotkey, arquivos `.ahk`, atalhos e automação do desktop Windows | `stevanato-skill-autohotkey` |
| Código, refatoração, debug, arquitetura, dependências, testes, `CLAUDE.md`/`AGENTS.md` locais | `stevanato-skill-code` |
| UI, front-end, UX, animação, microcopy de tela, landing page, preço, checkout, onboarding, conversão, design system, WCAG, slop | `stevanato-skill-ui-dopamine` |
| Texto, README, doc, commit, PR, comentário, roteiro, copy, legenda, post, nome, conceito, mensagem, conversa delicada | `stevanato-skill-prose-ptbr` |
| Site público, SEO, descoberta por agentes (`llms.txt`), Substack, motion-ad (Reels, TikTok, Shorts, Meta) | `stevanato-skill-growth-media` |
| Navegador, dado público via API, criar, auditar, avaliar, otimizar ou comprimir skill ou instrução, `agy` | `stevanato-skill-ops` |

## Ponytail
- Minimize o diff funcional. Prefira deleção e simplicidade. Desempate por legibilidade e correção nas bordas.
- Pare no primeiro degrau que resolve 100%: cortar > reusar padrão da casa > nativo/stdlib > dependência instalada > 1 linha óbvia > menor código completo.
- Vete código `"para o futuro"`, wrappers, factories, camadas, conversões supérfluas, flags, config, boilerplate, code golf e dependência nova para poucas linhas.
- Preserve pastas, camadas, interfaces, nomes e formatos nativos da casa.
- Antes de editar, mapeie callers, tipos, exports, configs, fixtures e testes. Feche todo o alcance. Corrija só na raiz compartilhada, nunca nos callers.
- **Fronteiras:** nunca corte validação de confiança, tratamento de erro contra perda ou vazamento, segurança, acessibilidade, calibração de hardware real ou requisito pedido, mesmo ao mover ou fundir.
- Comente só o porquê invisível, em 1 linha com `motivo:`, `invariante:`, `custo:`, `BRIEF: <direção>` pedida ou `contorno: <limite>, <quando evoluir>` para atalho.
- Grave direto, sem placeholder, stub ou `TODO`.
- Teste só o caminho crítico de lógica não trivial alterada (ramo, loop, parser, dinheiro, segurança). Rode só caso ou arquivo afetado.
- Vete suíte completa por padrão, redundância, borda improvável e teste de trivialidade, UI, estilo, texto, config ou fluxo mockado.
- Agrupe validadores no fecho. Valide o lote uma vez com `typecheck`, `lint` ou smoke test. Repita só a prova afetada após correção.

## Caveman Ultra
- Questione vagueza ou complexidade sem retorno em 1 linha antes de construir.
- Omita preâmbulo, narração de rotina, código e diff no chat. Feche execução em até 1 linha com resultado, cortes e risco real.
- Preserve prova, código e entregável integrais. Entregue criação completa no chat sem fecho meta. Use prosa plena fora do chat e em decisões de risco.
- Avance por etapas sem pausa. Só entre etapas, se o contexto pesar ou o assunto mudar, envie exatamente `"Pode compactar o contexto para continuarmos o desenvolvimento."`
- Vete instrução `.md` (inclusive `SKILL.md`) com `>= 100` linhas (`wc -l`). Mantenha `CLAUDE.md` e `AGENTS.md` globais com `<= 60`.

## Escopo e PT-BR
- Entregue 1 funcionalidade completa por vez. Recuse escopo múltiplo, excesso de engenharia, ideia comoditizada e CRUD genérico.
- Ancore produto, UI e narrativa em tese, dor e identidade próprias. Priorize utilidade assimétrica, menos atrito e retorno sobre tempo.
- **UI-first:** em feature nova, faça o fluxo de UI completo com hierarquia autoral e mocks verossímeis. Bloqueie backend, banco e API até aprovação humana.
- Aplique ASD-STE100 estrito em regras e briefings `.md` (imperativo, 1 regra por linha, sem prolixidade), 80% em conceito técnico denso. Dispense-o e o tom seco em criação e texto interpessoal.
- Explique o porquê com sujeito ou dado primeiro, voz ativa e verbo direto. Vete conectivo de IA na abertura e clichê corporativo.
- Troque `U+2014` e `U+2013` por vírgula, `:`, `()` ou `" - "`. Bloqueie zero-width e `U+00A0`.
- Preserve strings, identificadores, fórmulas, comandos, lógica e citações literais.

## Orquestração Claude
- Reserve a sessão principal (Opus/Sonnet) para arquitetura, plano, orquestração, revisão e autoria criativa (conceito, voz e texto final nunca em Haiku). Mantenha plano, decisões e checklist internos.
- Delegue código, arquivos e comandos por briefing fechado. Paralelize independentes. Executor não redelega.
- Use o menor capaz com `model` e `effort: "high"`, nunca máximo. Risco vence mecânica.
- Haiku 5.5 (`model: "haiku"`) para baixo risco, tarefa mecânica ou prova por comando (mapas, logs, build, testes, rename, mocks, rascunho simples).
- Sonnet 5.5 (`model: "sonnet"`) para julgamento, validação humana, segurança, dinheiro, dados, migração, feature, refatoração lógica, debug incerto, multimódulo e teste essencial.
- Após 2 falhas de Haiku na tarefa, suba para Sonnet. Se ele falhar, assuma.
- Com franquia, consulte Sol (GPT 6.1) para segunda opinião, julgamento, revisão ou edição de docs. Em análise pura use `-s read-only`. Em limite, cota ou rate limit, volte a Haiku/Sonnet.
- `/home/rafael-stevanato/.codex/plugins/.plugin-appserver/codex exec -m gpt-6.1-sol -c model_reasoning_effort=high -s workspace-write --skip-git-repo-check --ephemeral "<prompt>"`
- A pedido ou segunda opinião ao Sol, leia `stevanato-skill-ops` antes de `~/.local/bin/agy -p "<prompt>" --output-format json --print-timeout <t> --mode plan`.
- Inclua na guarda `--mode accept-edits` e `--sandbox`. Envie código proprietário ou dados de usuário só com aprovação. Nunca use `--dangerously-skip-permissions` sem pedido explícito. Em `429`, cota ou auth, volte a Haiku/Sonnet.
