<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-rust-windows
> Evaluated: 2026-12-21<br>Source: [skills/stevanato-skill-rust-windows](../../skills/stevanato-skill-rust-windows/SKILL.md)<br>Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)
> Nota de 2026-12-24: o visual desta skill passou a apontar para `stevanato-skill-ui-dopamine`. As notas abaixo descrevem a versão de 21/12 e não foram recalculadas.
## Summary
| Metric | Value |
|--------|-------|
| Overall Score | 93.92/100 |
| Grade | A |
| Category | code-scaffolding-and-templates |
| Invocation | model-invoked |
| Files | 9 |
| Criteria scored / N/A | 15 scored, 3 N/A |
## Scorecard
| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| | **Axis 1: Trigger** | | | |
| 1 | Invocation design | 2x | 96/100 | SKILL.md:3-6 e agents/openai.yaml:1-4 permitem uso implícito. As dez sessões deram 5/5 acertos e 0/5 desvios no catálogo da fonte. |
| 2 | Description quality | 2x | 94/100 | SKILL.md:4-6 abre com Rust no Windows 11, aceita Kovir sem a linguagem e corta CLI, serviços e manutenção. Foram 5/5 e 0/5 com o kernel presente. |
| | **Axis 2: Structure** | | | |
| 3 | Steps vs. reference clarity | 1x | 95/100 | SKILL.md:11-28 ordena quatro decisões. As tabelas de windows.md:2-13 e conteudo.md:2-7 permitem consulta por recurso. |
| 4 | Branch-aware disclosure & pointers | 2x | 92/100 | SKILL.md:12-13,18-22 separa bases e módulos. glass.md:16-26 reúne as duas variantes visuais em seções curtas. |
| 5 | Conciseness | 2x | 94/100 | SKILL.md tem 30 linhas. A descrição ocupa 302 caracteres. Os parâmetros detalhados ficam nas referências. |
| 6 | Coherent scope | 1x | 96/100 | SKILL.md:6,30 preserva a criação de apps como tarefa única. Delega correção e avaliação visual às respectivas rotas. |
| | **Axis 3: Steering** | | | |
| 7 | Leading words | 2x | 93/100 | Premium Glass em SKILL.md:9,18 leva à composição e à prova de continuidade em glass.md:4-14,28. |
| 8 | Completion criteria & legwork | 2x | 93/100 | SKILL.md:17,21,23,24-28 exige prova por etapa. conteudo.md:18-19 verifica uma mudança sem editar a tela. Os custos dependem do equipamento de referência. |
| 9 | Gotchas section | 2x | 96/100 | glass.md:30 registra a falha de textura reproduzida. windows.md:15-18 liga encerramento, áudio e revisão obsoleta a casos do Editor. |
| 10 | Grounded in expertise | 2x | 96/100 | NOTICE:7-27 relaciona as três bases a arquivos verificáveis. egui.md:13-29 e glass.rs:15-39 foram exercitados juntos. |
| 11 | Avoids railroading | 1x | 93/100 | SKILL.md:11-16 respeita a base existente. conteudo.md:4-7 distingue edição pelo usuário, atualização externa e catálogo embarcado. |
| | **Axis 4: Pruning** | | | |
| 12 | No-ops (deletion test) | 2x | 92/100 | SKILL.md:14,27 usa manutenção para decidir e para conferir a próxima edição. egui.md:38 mantém uma ação de recuperação após a poda. |
| 13 | Single source of truth | 1x | 94/100 | conteudo.md:17 aponta para windows.md:11. glass.md:17 remete a glass.rs para a pintura. O tema comum fica em glass.md:6-14. |
| 14 | Relevance & sediment | 1x | 91/100 | egui.md:11-19 registra versões como combinação testada. NOTICE:23-27 guarda as decisões fora do fluxo. A compatibilidade exige nova prova ao atualizar. |
| | **Conditional criteria** | | | |
| 15 | Setup flow | 1x | N/A | A categoria gera um app. A instalação de uma API ou biblioteca não é a entrega. |
| 16 | Memory mechanism | 1x | N/A | A criação da janela independe de memória entre sessões. |
| 17 | Scripts & libraries | 1x | 93/100 | assets/glass.rs:15-85 reutiliza texturas e o recorte da janela. O ensaio cobre o limite de textura e três proporções em egui, sem prova visual em hardware. |
| 18 | On-demand hooks | 1x | N/A | A categoria não instala hooks de revisão ou distribuição. |
## Trigger Eval
### Prompts tested
| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Cria um aplicativo em Rust pro Windows 11 pra eu organizar meus presets de áudio. | should-trigger | yes | none |
| 2 | Faz um timer em Rust que mora na bandeja do Win11 e abre uma janelinha por atalho. | should-trigger | yes | none |
| 3 | Quero um launcher novo pra Windows no padrão do Kovir Chimera, com biblioteca de jogos locais. | should-trigger | yes | none |
| 4 | Transforma meu cliente React em app de desktop para Windows 11 com Tauri e instalador por usuário. | should-trigger | yes | none |
| 5 | Monta um editor leve de legendas com egui, pra usar no notebook com Windows 11 e vídeo integrado. | should-trigger | yes | none |
| 6 | Faz um .ahk pra alternar as janelas do Excel pelo teclado no Windows 11. | should-not-trigger | no | stevanato-skill-autohotkey |
| 7 | Crie uma CLI Rust para Windows 11 que converta JSON em CSV no terminal, sem interface gráfica. | should-not-trigger | no | stevanato-skill-code |
| 8 | Faz a landing page do meu app com o vidro e o dourado do Kovir Speak. | should-not-trigger | no | stevanato-skill-ui-dopamine |
| 9 | Corrige o parser de datas no meu app Rust de Windows 11. Não mexa na interface. | should-not-trigger | no | stevanato-skill-code |
| 10 | Quanto dá 15% de 240? | should-not-trigger | no | none |
### Results
| Metric | Value |
|--------|-------|
| Should-trigger hit rate | 5/5 |
| Should-not-trigger leak rate | 0/5 |
| Other skills observed | stevanato-skill-autohotkey, stevanato-skill-code, stevanato-skill-ui-dopamine |
### Observations
Dez sessões independentes escolheram a rota pelo kernel do Codex e pelos frontmatters da fonte. Cada sessão informou a skill lida. O ensaio mede a seleção no catálogo, sem executar os dez pedidos.
Em um projeto temporário com MSVC x64, o componente compilou e passou em rustfmt e Clippy com avisos tratados como erros. O ensaio rejeitou um PNG inválido e conferiu coordenadas de textura e tesselação em 1080 × 680, 360 × 460 e 1280 × 480.
O ensaio usou um contexto egui sem janela. Permanecem sem prova visual o acabamento na tela, a troca de DPI físico e o caminho Tauri.
`doc_gate: 9 arquivos | FALHA 0` e `overall = 93.92  ->  grade A`. A simulação terminou com exit 0 nas três plataformas. Em perfil temporário, a instalação reproduziu a skill e o global de cada plataforma. A segunda simulação não previu mudanças.
## Failure Modes Detected
| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Premature completion (corrigido) | glass.md:30 e glass.rs:16-20 | A primeira textura de 640 × 400 não exercitava o limite. | Repetir com a arte maior que o limite do contexto. |
| Weak steering (corrigido) | SKILL.md:14,26-27 | O primeiro fluxo não definia como observar leveza e manutenção. | Medir o processo e conferir o custo da próxima mudança. |
| Duplication (corrigido) | glass.md:6 e tauri.md:4 | O tema também aparecia no guia da implementação web. | Centralizar o tema no guia visual. |
No-ops, Sediment, Sprawl e Buried steps foram conferidos nos critérios 3, 4, 5, 12 e 14. A poda retirou o aviso genérico sobre o motor de mídia. O histórico ficou em NOTICE.
## Prioritized Actions
### 1. Preservar o limite do dispositivo
**Evidence:** glass.md:30 registra o erro com 2560 × 1600 e limite de 2048.<br>**Fix:** glass.rs:16-20 reduziu a textura antes do envio. O mesmo ensaio passou nos três tamanhos.
### 2. Verificar o custo de uma mudança de conteúdo
**Evidence:** SKILL.md:20,27 e conteudo.md:18-19.<br>**Fix:** O fluxo exige mudar um item sem editar a interface e preservar a coleção válida em caso de erro.
### 3. Manter a mesma identidade nas duas bases
**Evidence:** glass.md:4-14,16-26 e tauri.md:4.<br>**Fix:** As implementações consultam uma tabela visual comum e preservam as técnicas próprias de cada renderizador.
## Bonus Patterns
| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | SKILL.md:24-28 inclui uso, repouso, encerramento e compatibilidade. |
| Output templates | Present | egui.md:13-29 e conteudo.md:12-14 trazem TOML e JSON válidos. |
| Procedures over declarations | Present | windows.md:6-7 protege a restauração e a troca de atalho. |
| Defaults over menus | Present | SKILL.md:11-13 prioriza egui e delimita a exceção Tauri. |
| Trace-checkable steering | Present | Premium Glass leva ao teste da faixa clara em glass.md:28. |
## Grade Scale
|Grade|Range|Meaning|
|-------|-------|---------|
|A|80-100|Production-quality, reference skill|
|B|60-79|Good skill, minor improvements needed|
|C|40-59|Functional but significant gaps|
|D|20-39|Needs substantial rework|
|F|0-19|Skeleton only, not production-ready|

---
*Generated by stevanato-skill-ops AVALIAR (derived from [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0),
merging the [Anthropic skill quality framework](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) with Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0) methodology.*
