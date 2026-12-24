<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-code
> Evaluated: 2026-12-24<br>Source: [skills/stevanato-skill-code](../../skills/stevanato-skill-code/SKILL.md)<br>Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

Avaliação da skill que absorveu Rust para Windows e AutoHotkey, feita por agentes que não a escreveram. As notas são de um avaliador só, que pontuou a versão nova e a anterior com a mesma régua. Os defeitos que ele achou foram corrigidos depois e não mudaram a nota.
As avaliações anteriores de Code (84,92), AutoHotkey (93,52) e Rust Windows (93,92) usaram outra régua e ficam no histórico do Git.
## Summary
| Metric | Value |
|--------|-------|
| Overall Score | 81.00/100 |
| Grade | A |
| Versão anterior, mesma régua | 77.92/100 (B) |
| Category | code-quality-and-review |
| Invocation | model-invoked |
| Files | 28 |
| Criteria scored / N/A | 15 scored, 3 N/A |

Duas avaliações isoladas das versões intermediárias deram 79,75 e 73,80. A segunda contou o critério 18 como 0. Com 0 no 18, a nota desta tabela seria 77,8 e a da versão anterior, 74,8.
## Scorecard
| # | Criterion | Weight | Score | Anterior | Notes |
|---|-----------|--------|-------|----------|-------|
| 1 | Invocation design | 2x | 86/100 | 84 | O kernel soma a skill a todo pedido de código. A descrição custa cerca de 650 caracteres, contra 146. |
| 2 | Description quality | 2x | 74/100 | 55 | Diz quando usar e tem um gatilho por ramo (SKILL.md:4-8). Ainda há sinônimos na linha 6. |
| 3 | Steps vs. reference clarity | 1x | 86/100 | 77 | Rota, Papel, Alcance, Prova e Fecho têm seção própria. |
| 4 | Branch-aware disclosure & pointers | 2x | 83/100 | 85 | A Rota traz a condição de cada leitura (SKILL.md:17-23). A linha do `.ahk` era ambígua e foi corrigida. |
| 5 | Conciseness | 2x | 76/100 | 84 | 62 linhas e 6,8 KB, contra 44 linhas e 5,3 KB. |
| 6 | Coherent scope | 1x | 60/100 | 86 | Cobre código, app Windows e automação de desktop. A união é decisão do dono. |
| 7 | Leading words | 2x | 78/100 | 76 | Ponytail, Fronteiras, `FALHA` e `REVISE` se repetem iguais. `ultra` passou a ter definição (SKILL.md:40). |
| 8 | Completion criteria & legwork | 2x | 88/100 | 74 | Os quatro passos do Alcance e os roteiros fecham com `Pronto quando`. |
| 9 | Gotchas section | 2x | 90/100 | 72 | Tabelas em autohotkey/armadilhas.md:3-17 e rust-windows/windows.md:15-20. |
| 10 | Grounded in expertise | 2x | 90/100 | 80 | Falhas medidas em autohotkey/escala.md:34-38 e rust-windows/glass.md:26. |
| 11 | Avoids railroading | 1x | 76/100 | 82 | Medidas, cores e versões fixas em glass.md e egui.md, em geral como padrão ou reserva. |
| 12 | No-ops (deletion test) | 2x | 75/100 | 80 | Candidatas: SKILL.md:59, chat.md:2, autohotkey/automacao.md:10 e gui.md:7. |
| 13 | Single source of truth | 1x | 77/100 | 85 | O ponteiro visual aparece em SKILL.md:21, rust-windows/roteiro.md:4 e glass.md:2. |
| 14 | Relevance & sediment | 1x | 85/100 | 78 | Saíram a franquia de um produto específico e as citações a projetos que o leitor não tem. |
| 15 | Setup flow | 1x | N/A | N/A | Categoria fora da lista do critério. |
| 16 | Memory mechanism | 1x | N/A | N/A | Categoria fora da lista do critério. |
| 17 | Scripts & libraries | 1x | 80/100 | 82 | `diff_gate.py` passou a ler `.ahk`. O falso alarme em JavaScript que isso criou foi corrigido e ganhou teste. |
| 18 | On-demand hooks | 1x | N/A | N/A | O gate roda uma vez por lote. A decisão de não ter hook está em NOTICE. |

`overall = 81.00  ->  grade A`
## Trigger Eval
### Prompts tested
| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Tem um bug no cálculo de frete: pedido acima de 200 reais ainda cobra frete. Arruma. | should-trigger | yes | none |
| 2 | Quero um atalho que cole minha assinatura em qualquer programa do Windows. | should-trigger | yes | none |
| 3 | Preciso de uma lib de datas pra esse projeto Node, qual você adiciona? | should-trigger | yes | none |
| 4 | Faz um launcher novo pra Windows no padrão do Kovir Chimera, com biblioteca de jogos locais. | should-trigger | yes | ui-dopamine |
| 5 | Corrige o parser de datas no meu app Rust de Windows 11. Não mexa na interface. | should-trigger | yes | none |
| 6 | Refaz a tela de ajustes do meu app React, está espremida. | should-trigger | yes | ui-dopamine |
| 7 | Meu clique automático erra o botão quando arrasto a janela pra um monitor a 150%. Como corrijo? | should-trigger | yes | none |
| 8 | Crie uma CLI em Rust que converta JSON em CSV no terminal. | should-trigger | yes | none |
| 9 | Revisa esse PR antes de eu mergear: mudou o parser de CSV em Python. | should-trigger | yes | none |
| 10 | O timer do meu utilitário em egui para quando a janela vai pra bandeja. Resolve. | should-trigger | yes | none |
| 11 | Escreve a legenda do Reels de lançamento do produto. | should-not-trigger | no | prose-ptbr |
| 12 | Quanto é 125% de 96? | should-not-trigger | no | none |
| 13 | Reescreve esse e-mail pro cliente pedindo o pagamento atrasado, sem soar grosso. | should-not-trigger | no | prose-ptbr |
| 14 | Abre o painel da Cloudflare e me diz quantos Workers estão ativos. | should-not-trigger | no | ops |
| 15 | Meu site não aparece no ChatGPT. Como melhoro a descoberta por agentes? | should-not-trigger | no | growth-media |
| 16 | Qual a diferença entre margem e markup? | should-not-trigger | no | none |
### Results
| Metric | Value |
|--------|-------|
| Should-trigger hit rate | 10/10 |
| Should-not-trigger leak rate | 0/6 |
| Other skills observed | ui-dopamine, prose-ptbr, ops, growth-media |
### Observations
Ensaio simplificado: cada modelo leu o catálogo da fonte e decidiu os 16 pedidos em uma só sessão, sem executá-los. Sonnet e Haiku escolheram as mesmas skills. Depois do ajuste final da descrição, o Haiku repetiu o resultado.
Os pedidos 1, 3, 5, 8 e 9 não abriram nenhum arquivo de Rust nem de AutoHotkey. Os pedidos 2 e 7 abriram o roteiro AutoHotkey, e os pedidos 4 e 10, o roteiro Rust.
O pedido 10 revelou duas regras em conflito na Rota. A linha de Rust passou a citar correção de janela, bandeja e recurso do sistema, e o roteiro ganhou um ramo de correção.
## Failure Modes Detected
| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Weak steering (corrigido) | SKILL.md:19-22 | Correção pontual e recurso de bandeja apontavam para caminhos opostos. | Condição por recurso tocado, na própria linha da Rota. |
| Duplication | SKILL.md:21, rust-windows/roteiro.md:4, glass.md:2 | O roteiro precisa citar a skill de interface em cada ramo visual. | Manter só o nome da skill, sem copiar regra. |
| Sprawl | SKILL.md:48-62 | Prova e Fecho têm linhas densas. | Cortar por falha observada, sem perder o comando do gate. |
## Prioritized Actions
1. Medir o disparo em sessões reais após instalar. **Evidence:** o ensaio usou o catálogo. **Fix:** ajustar SKILL.md:4-8 só se algum pedido falhar.
2. Enxugar Prova e Fecho. **Evidence:** critérios 5 e 12. **Fix:** cortar as candidatas a no-op depois de comparar uma tarefa com e sem elas.
3. Reproduzir o timer que para com a janela na bandeja. **Evidence:** pedido 10. **Fix:** registrar a causa provada em rust-windows/windows.md.
## Bonus Patterns
| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | Prova, gate e repetição após `FALHA`. |
| Output templates | Present | Campos do fecho e briefing em orquestracao.md. |
| Procedures over declarations | Present | Alcance e a escada de mecanismos de AutoHotkey. |
| Defaults over menus | Present | egui antes de Tauri e AutoHotkey v2 antes do v1. |
| Trace-checkable steering | Absent | Alcance e Prova são palavras comuns. |

*Generated by stevanato-skill-ops AVALIAR (derived from [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0).*
