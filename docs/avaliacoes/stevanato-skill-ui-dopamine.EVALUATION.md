<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-ui-dopamine
> Evaluated: 2026-12-24<br>Source: [skills/stevanato-skill-ui-dopamine](../../skills/stevanato-skill-ui-dopamine/SKILL.md)<br>Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

Avaliação da skill refeita, feita pelo mesmo autor que a escreveu. Ela já conta a correção dos achados de três críticas independentes. Ela substitui a de 20/11 e a revisão de 18/12, que descreviam arquivos já retirados e continuam no histórico do Git.
## Summary
| Metric | Value |
|--------|-------|
| Overall Score | 85.77/100 |
| Grade | A |
| Category | code-quality-and-review |
| Invocation | model-invoked |
| Files | 63 |
| Criteria scored / N/A | 17 scored, 1 N/A |
## Scorecard
| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| | **Axis 1: Trigger** | | | |
| 1 | Invocation design | 2x | 86/100 | A skill precisa disparar sozinha em toda tela (SKILL.md:3-6). A descrição custa 463 caracteres para cinco modos. |
| 2 | Description quality | 2x | 84/100 | Abre por UI e UX e nomeia web, celular, desktop, ERP e estudo (SKILL.md:4). Cita o padrão da casa e o kit (SKILL.md:5). O disparo em sessão nova não foi medido. |
| | **Axis 2: Structure** | | | |
| 3 | Steps vs. reference clarity | 1x | 88/100 | build.md:2-61 traz o procedimento. padrao.md e acao.md são consulta por assunto, sem passos misturados. |
| 4 | Branch-aware disclosure & pointers | 2x | 91/100 | A rota BUILD nomeia três arquivos (SKILL.md:24). O resto abre por assunto da tela (build.md:9-17) ou por sintoma (armadilhas.md). |
| 5 | Conciseness | 2x | 88/100 | SKILL.md tem 50 linhas. Uma tela nova pede 249 linhas de leitura, contra cerca de 619 na avaliação de 20/11. Os `.md` caíram de 2.895 para 2.195 linhas. |
| 6 | Coherent scope | 1x | 68/100 | Cinco modos seguem na mesma pasta (SKILL.md:22-28). Conversão e papéis SYSTEM poderiam ser skills próprias. O escopo é decisão do dono. |
| | **Axis 3: Steering** | | | |
| 7 | Leading words | 2x | 88/100 | Palco, ficha, Central, tinta, chama e barra de conclusão aparecem iguais em padrao.md, acao.md, kit.css e nas sondas. São termos da casa e dependem da definição em padrao.md:11-74. |
| 8 | Completion criteria & legwork | 2x | 89/100 | build.md:50-61 pede fotos em quatro larguras, teclado, âncora e fases com `FALHA 0`, e manda declarar o que não foi provado. O juízo de hierarquia continua do revisor. |
| 9 | Gotchas section | 2x | 90/100 | armadilhas.md:4-28 liga sintoma, causa e conserto de 25 casos. Só parte dos casos traz a medida. |
| 10 | Grounded in expertise | 2x | 90/100 | As regras vêm de aplicativos em uso, e o kit as executa. NOTICE registra a origem sem expor código deles. |
| 11 | Avoids railroading | 1x | 74/100 | Brief, marca pronta e documento original vencem o padrão (SKILL.md:34-38). Medidas, tempos e cores são prescritos. |
| | **Axis 4: Pruning** | | | |
| 12 | No-ops (deletion test) | 2x | 84/100 | Candidata: SKILL.md:44 repete X1. O resto muda a decisão padrão do modelo. |
| 13 | Single source of truth | 1x | 80/100 | Tons vivem em padrao.md, kit.css e tons.py. Tempos vivem em acao.md, kit.js e fase_probe.js. Os testes comparam as cópias. As regras 7 a 9 do SKILL.md resumem acao.md. |
| 14 | Relevance & sediment | 1x | 84/100 | A cor por ação, o relevo e o hover elástico saíram de todos os arquivos. NOTICE:12-20 guarda decisões antigas por exigência da licença. |
| | **Conditional criteria** | | | |
| 15 | Setup flow | 1x | N/A | Nada a instalar. Os scripts usam a biblioteca padrão e o kit abre do disco. |
| 16 | Memory mechanism | 1x | 78/100 | O modo CONVERSÃO guarda `rcd-log.md` no projeto. O arquivo não mudou nesta revisão, salvo uma linha de forma. |
| 17 | Scripts & libraries | 1x | 94/100 | Gate, duas sondas, gerador de tons e kit foram executados. O veto travava no Windows com o stdin aberto e ganhou teste. O gate não vê hierarquia nem degradê montado só com variável. |
| 18 | On-demand hooks | 1x | 84/100 | O comando do hook não mudou (hooks.md:3-9). O modo `--hook` recusou o exemplo do arquivo com exit 2. Falta prova de `PreToolUse` em sessão real. |
## Evidence
| Execução | Saída |
|---|---|
| `python -B scripts/test_slop_scan.py` | `ok 362` |
| `python -B scripts/tons.py`, dez cores e dois temas | `tons: ok`, pior par de texto 5.13:1 |
| `python -B scripts/slop_scan.py assets/kit` | `FALHA 0`, `REVISE 0` |
| `anchor_probe.test.html` e `fase_probe.test.html`, navegador sem janela | `ok 16` e `ok 60` |
| Kit em 1120, 960, 640 e 390, só com teclado | foco à vista em todas as paradas, nenhum erro no console, nenhum estouro lateral |
| Gestos do kit (Central, lista, faixa, menu, Desfazer, barra, erro) | 29 de 29 |
| Foco, folha, registro, formulário, toque, letra a 130% em 360 e página sem JS | 38 de 38 |
| `doc_gate.py --largura` sobre a skill | `FALHA 0` |
## Trigger Eval
trigger eval: skipped (no agent access)
### Observations
Conjunto de regressão, gerado e não executado. Devem acionar:
1. "Refaz a tela de ajustes do meu app, está espremida."
2. "Quero um painel de contas a pagar para usar o dia todo."
3. "Minha landing converte 0,8%. Onde a venda quebra?"
4. "Dá uma nota de slop a esse dashboard."
5. "Põe tema claro e som nos botões do meu app Android."

Não devem acionar: post de LinkedIn, refatoração de função Python, endpoint com paginação, roteiro de Reels e explicação de OAuth.
## Failure Modes Detected
| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Duplication | padrao.md:53-67, assets/kit/kit.css, scripts/tons.py | Prosa, CSS e conferência de contraste precisam do mesmo número. | Manter a comparação em test_slop_scan.py e mudar tudo no mesmo lote (build.md:62-64). |
| Sprawl | SKILL.md:22-28 | Cinco modos herdados na mesma pasta. | Manter cada modo atrás da rota. Separar só por decisão do dono. |
| Weak steering | build.md:53 | Comparar foto com o kit depende de quem olha. | Exigir as quatro larguras nos dois temas e declarar o que ficou sem foto. |
## Prioritized Actions
1. Medir o disparo em sessão nova com os dez pedidos acima. **Evidence:** seção Trigger Eval. **Fix:** ajustar SKILL.md:4 só se algum pedido falhar.
2. Provar o padrão fora da web. **Evidence:** plataformas.md descreve egui e Android sem amostra pública. **Fix:** registrar em armadilhas.md a primeira falha observada em cada porte.
3. Pedir a uma pessoa que use leitor de tela no kit. **Evidence:** papéis e nomes foram conferidos só pelo DOM. **Fix:** corrigir o que o NVDA e o TalkBack mostrarem.
## Bonus Patterns
| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | Gate, âncora e fases até `FALHA 0` (build.md:50-61). |
| Output templates | Present | Kit web, molde de Slop Report e `DESIGN.md`. |
| Procedures over declarations | Present | build.md é procedimento. padrao.md é declaração por escolha. |
| Defaults over menus | Present | Uma navegação, uma ação principal e uma linha para cada tipo de valor. |
| Trace-checkable steering | Present | `data-fase`, `__ancora`, `__fase`, `FALHA 0`, `BRIEF:` e `motivo:`. |

*Generated by stevanato-skill-ops AVALIAR (derived from [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0).*
