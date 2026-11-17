# Critérios: 18 em 4 eixos, condicionais, nota e bônus (leia no passo 4 de AVALIAR e no passo 2 de CRIAR)
- Pontue cada critério de 0 a 100: 14 centrais em toda skill + 4 condicionais | N/A em critério central só pela regra do critério 8 ou com motivo escrito, sob cite-or-cut.
- **Eixos:** 1 Trigger (invocação): critérios 1 e 2 | 2 Structure: 3 a 6 | 3 Steering: 7 a 11 | 4 Pruning: 12 a 14.
## Centrais
| # | Critério | Peso | Pergunta-chave |
|---|---|---|---|
| 1 | Invocation design | 2x | A escolha entre model-invoked e user-invoked é deliberada e adequada ao custo que cada modo paga? Teste: seção Invocação de `references/mecanica.md`. |
| 2 | Description quality | 2x | Model-invoked: leading word na frente, 1 gatilho por ramo (sinônimo que renomeia o mesmo ramo é duplicação), nenhuma identidade redundante com o corpo. User-invoked: 1 linha para o humano, sem lista de gatilhos. Pontue contra o modo que a skill usa de fato: nunca penalize skill user-invoked por falta de gatilho. |
| 3 | Steps vs. reference clarity | 1x | A skill separa passo ordenado de referência sob demanda? Pontue a clareza da separação, não a mistura. O material relacionado tem co-locação? |
| 4 | Branch-aware disclosure & pointers | 2x | O que todo ramo precisa está inline, e o que só alguns ramos precisam fica atrás de ponteiro? A redação de cada ponteiro diz quando segui-lo ("se precisar de X, leia Y")? |
| 5 | Conciseness | 2x | O `SKILL.md` é enxuto, sem `Sprawl` (teto: menos de 100 linhas; menor é melhor), com cada linha pagando o seu custo de contexto? |
| 6 | Coherent scope | 1x | A skill faz 1 coisa e compõe com outras, em vez de cobrir demais? |
| 7 | Leading words | 2x | A skill ancora o comportamento em termos compactos e de alto prior ("vertical slice", "tight", "red"), repetidos sempre iguais? Algum trecho verboso cabe em 1 leading word? |
| 8 | Completion criteria & legwork | 2x | Skill com passos: cada passo fecha em critério de pronto conferível e exaustivo? Skill só de referência: há barra de exaustividade sobre a própria referência ("toda regra aplicada")? Nenhum dos 2 casos: marque N/A. |
| 9 | Gotchas section | 2x | Há registro explícito de pontos de falha, casos de borda e armadilhas? |
| 10 | Grounded in expertise | 2x | O conteúdo vem de falha observada e de fato real do projeto, ou de "boas práticas" genéricas? |
| 11 | Avoids railroading | 1x | A skill deixa espaço para adaptar (procedimento em vez de declaração, padrão em vez de menu), sem prescrever demais? |
| 12 | No-ops (deletion test) | 2x | O teste de deleção, frase a frase, acha no-op (inclusive frase que repete o que o modelo já faz por padrão)? Cite o número da linha de cada candidata. |
| 13 | Single source of truth | 1x | Cada significado vive em exatamente 1 lugar, contados juntos `SKILL.md` e `references/`? |
| 14 | Relevance & sediment | 1x | Há linha velha, camada acumulada ou material que já não influi no que a skill faz? |
## Condicionais
| # | Critério | Peso | Vale nas categorias |
|---|---|---|---|
| 15 | Setup flow | 1x | `library-and-api-reference`, `data-fetching-and-analysis`, `ci-cd-and-deployment`, `infrastructure-operations` |
| 16 | Memory mechanism | 1x | `business-process-automation`, `data-fetching-and-analysis`, `runbooks` |
| 17 | Scripts & libraries | 1x | `product-verification`, `code-scaffolding-and-templates`, `code-quality-and-review`, `data-fetching-and-analysis`, `infrastructure-operations` |
| 18 | On-demand hooks | 1x | `code-quality-and-review`, `ci-cd-and-deployment` |
- Pontue cada um só quando a categoria da skill (de `references/categorias.md`) está na linha dele; senão marque N/A.
  - Categoria listada e nenhum artefato do critério na skill = `0` (ausente); N/A ali só pela regra de "não cabe" abaixo, com motivo.
- Julgamento vence a tabela, nos 2 sentidos: explique cada exceção no scorecard.
- Pontue fora das categorias listadas quando a skill ganha com o critério de forma clara (ex.: skill que não é `product-verification` e precisa, de modo óbvio, de script auxiliar).
- Marque N/A dentro de categoria listada quando o critério não cabe (ex.: skill de vocabulário, só referência, em `code-quality-and-review`: não há o que um hook impor).
## Nota
- Nota de cada critério: `0` ausente | `1-25` esforço mínimo ou simbólico, mal toca o critério | `26-50` atendido em parte, com lacunas significativas | `51-75` implementação sólida, com espaço para melhorar
  - `76-90` implementação forte, só lacunas pequenas | `91-100` exemplar: serviria de referência para outros.
- Nota geral: `overall = sum(score × weight) / sum(weight)`.
- N/A fica fora das 2 somas: nunca vale 0, nunca conta o peso.
## Bônus
| Bônus | Vale quando | O que procurar |
|---|---|---|
| Validation loops | a skill produz saída ou altera estado | manda o agente se conferir antes de finalizar |
| Output templates | a skill gera saída estruturada | traz molde ou exemplo concreto do formato esperado |
| Procedures over declarations | a skill ensina um método | ensina como abordar o problema, não o que produzir em 1 caso |
| Defaults over menus | a skill oferece escolha de ferramenta ou de abordagem | escolhe 1 padrão claro e cita as alternativas em poucas palavras |
| Trace-checkable steering | a skill usa leading words | cada leading word é trace-checkable: um `grep` nos traços de raciocínio do agente confirma que a skill disparou |
- Reporte cada um como Present / Absent / N/A.
