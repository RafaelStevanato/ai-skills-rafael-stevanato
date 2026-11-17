# Português simplificado: operações, R1 a R15, métricas e conflito com a trava factual (leia quando o pedido é "simplificar" ou "linguagem simples", ou o texto é institucional, manual ou FAQ para leigo)
- **Vale também para:** documentação técnica para público não-especialista | comunicação governamental | onboarding de usuários | texto para público com letramento funcional variado | pedido de "mais claro" ou "acessível".
- **Governo e comunicação pública** (cidadão comum, letramento variado): aplique R1 a R15 com a meta de governo de `## Métricas`; a base legal é a Lei 15.263/2025 (Política Nacional de Linguagem Simples).

## Operações (como aplicar; a prioridade de cada uma está em R1 a R15)
1. **Divida o período composto:** frase com mais de 1 oração -> frases independentes, 1 ideia por frase. Frase com mais de 25 palavras: divida na vírgula seguida de pronome relativo ("que", "o qual", "onde") ou de conjunção subordinativa.
2. **Passiva -> ativa:** a ativa mostra quem age. A passiva fica só quando o agente é irrelevante ou desconhecido (forçar a ativa inventaria informação) ou quando a ativa cria ambiguidade.
3. **Reordene para SVO:** desfaça a inversão sintática: sujeito antes do verbo, verbo antes do complemento.
4. **Troque o marcador discursivo complexo** (conectivo erudito ou ambíguo) pelo equivalente direto (9 pares; "outrossim", "destarte" e "no que tange a": troca na seção 6 de `references/palavras-banidas.md`):
   - "não obstante" -> mas / porém | "em que pese" -> apesar de | "haja vista" -> já que / porque | "mister se faz" -> é preciso / é necessário
   - "em face de" -> por causa de / diante de | "à medida que" -> conforme / enquanto | "conquanto" -> embora | "porquanto" -> porque | "sem prejuízo de" -> mantendo / sem afetar
5. **Aposto longo vira frase:** aposto com mais de 5 palavras -> frase separada; aposto de até 5 palavras fica.
6. **Palavra rara -> sinônimo frequente**, sem perder precisão técnica (listas em Trocas lexicais). Termo de domínio: explique na 1ª ocorrência; nunca o elimine.
7. **Explicite o sujeito oculto ou o pronome ambíguo** quando há dúvida sobre quem age; sujeito oculto claro fica: explicitar seria redundante.

## Trocas lexicais (troque só se o substituto não altera a precisão do texto-fonte; "viabilizar", "otimizar", "no âmbito de" e "holístico": troca na tabela de `references/palavras-banidas.md`)
- **Burocrático -> direto (13 pares):** "implementar" -> fazer / criar / colocar em prática | "operacionalizar" -> fazer funcionar / executar | "priorizar" -> dar prioridade a / fazer primeiro | "protocolar" -> registrar / entregar | "subsidiar" -> dar informações para / apoiar | "deliberar" -> decidir
  - "aferir" -> medir / verificar | "pleitear" -> pedir | "ensejar" -> causar / dar origem a | "auferir" -> receber / obter | "prospectar" -> buscar / procurar | "dirimir" -> resolver / esclarecer | "perfectibilizar" -> melhorar
- **Locução -> forma direta (13 pares):** "no que diz respeito a" -> sobre | "no tocante a" -> sobre | "com vistas a" -> para | "a fim de que" -> para que | "em virtude de" -> por causa de / porque | "por intermédio de" -> por meio de / com
  - "com o fito de" -> para | "a nível de" -> em (ou corte) | "via de regra" -> geralmente | "de forma que" -> então / por isso | "tendo em vista que" -> porque / já que | "em consonância com" -> de acordo com | "face ao exposto" -> por isso
- **Adjetivo inflado -> preciso (7 pares):** "exponencial" (figurativo) -> grande / rápido / [número real] | "robusto" (figurativo) -> completo / forte / confiável | "disruptivo" -> novo / que muda tudo
  - "inovador" (vazio) -> [descrever a novidade] | "paradigmático" -> que muda o padrão / importante | "multifacetado" -> com vários aspectos | "emblemático" -> representativo / simbólico
- **Não troque (4):** termo técnico do domínio do leitor ("API", "endpoint", "deploy", "churn": fica em texto para desenvolvedores) | termo jurídico em peça jurídica ("litisconsórcio", "agravo": fica no perfil Jurídico) | termo médico em texto para profissional de saúde ("dispneia", "hemodinâmica")
  - nome próprio e sigla estabelecida ("INSS", "FGTS", "SUS"): mantenha e, para público leigo, explique na 1ª ocorrência.

## Métricas (guia, não regra rígida: gênero e público-alvo modulam os limites)
- **Conferência:** `python3 "S/scripts/cadencia.py" --max 25 ARQUIVO` imprime o ASL e lista cada frase acima de 25 palavras (R5); TTR e os 6 indicadores ficam sem número quando não há ferramenta (`## Indicadores` de `references/entrega.md`).
- **ASL** (palavras por frase) por nível de simplificação: Original ~20 (letramento pleno) | Natural ~16 (letramento básico) | Strong ~13 (letramento rudimentar).
- **Meta do perfil:** ASL de 13 a 18 palavras, conforme o domínio: governo ou saúde para público geral <= 15 | documentação técnica para não-especialista <= 18 | FAQ ou onboarding <= 13.
- **Comprimento da frase:** curta: até 11 palavras | média: 11 a 12 | longa: 12 a 15 | muito longa: acima de 15. Meta: maioria das frases entre curtas e longas; minimize as muito longas (> 15 palavras); divida a que passa de 25.
- **TTR** (diversidade lexical): Original 0.19 | Natural 0.17 | Strong 0.16. TTR mais baixo = mais repetição de palavras, desejável na simplificação: não force sinônimo para a mesma coisa.
- **6 indicadores de complexidade** (texto complexo x texto simples): orações por sentença > 2.3 x <= 1.5 | palavras antes do verbo principal > 1.5 x <= 1.0 | proporção de orações não-SVO > 0.33 x <= 0.15 | de orações relativas > 0.13 x <= 0.05 | de orações subordinadas > 0.44 x <= 0.20 | de voz passiva: alta x baixa.

## Regras R1 a R15 (prioridade 1: sempre | 2: quando possível | 3: conforme o gênero)
| ID | Prioridade | Regra |
|---|---|---|
| R1 | 1 | uma ideia por frase: 2 proposições independentes -> divida (operação 1) |
| R2 | 1 | ordem direta (SVO); inverta só com razão estilística forte (operação 3) |
| R3 | 1 | voz ativa: converta a passiva quando o agente é conhecido e relevante (operação 2) |
| R4 | 1 | palavras comuns: prefira o sinônimo mais frequente quando não há perda de precisão (operação 6) |
| R5 | 1 | frases curtas: máximo de 25 palavras por frase; meta de 13 a 18 |
| R6 | 1 | conectivos explícitos e simples: "porque", "por isso", "então", "mas", "e", "também" (operação 4) |
| R7 | 2 | explique termo técnico na 1ª ocorrência, entre parênteses ou em frase curta seguinte |
| R8 | 2 | evite dupla negação: "Não é impossível" -> "É possível" (só se não altera a modalidade) |
| R9 | 2 | evite subjuntivo desnecessário: "Caso haja necessidade" -> "Se for necessário" |
| R10 | 2 | lista para 3 ou mais itens: frase que enumera 3 ou mais elementos vira lista com marcadores |
| R11 | 2 | sujeito explícito quando o sujeito oculto pode causar ambiguidade (operação 7) |
| R12 | 2 | sem oração intercalada longa: aposto com mais de 5 palavras vira frase nova (operação 5) |
| R13 | 3 | sem estrangeirismo fora do domínio: mantenha o termo consagrado no domínio do leitor; remova o que o público-alvo não conhece |
| R14 | 3 | repetição deliberada: repita o substantivo, não o pronome, quando o referente está distante (> 2 frases) |
| R15 | 3 | estrutura visual: subtítulo, tabela e destaque organizam informação densa; nunca converta toda prosa em bullets |
- R13: o público define o estrangeirismo desconhecido; para leigo, o termo consagrado fica, explicado na 1ª ocorrência (PT11 em `references/padroes-ptbr.md`).
- **Nunca** (além de **sem infantilização**, na `## Trava factual` do `SKILL.md`): remova terminologia de domínio (explique, não substitua) | acrescente exemplo fictício para "ajudar" (use só os do texto-fonte).
- **Armadilha:** explicar para leigo puxa exemplo e instrução que o texto-fonte não traz ("documento de identificação com foto" virou "RG ou CNH"; "anti-inflamatórios não esteroidais" ganhou "como ibuprofeno" e "Tome com alimento"). Explique o termo; nunca o complete.

## Conflito com a trava factual
| Não simplifique quando | Como falha | Faça |
|---|---|---|
| a simplificação altera a relação causal | "A causou B" vira "A e B aconteceram" | mantenha a forma complexa |
| a simplificação remove qualificação necessária | "Possivelmente eficaz" vira "eficaz" | mantenha a modalidade |
| a simplificação elimina exceção | "Exceto em casos de X" desaparece ao dividir | preserve a exceção em frase separada |
| o termo técnico é o nome oficial | "litisconsórcio" vira "várias partes" em petição | mantenha o termo; explique se o público for leigo |
| o dado numérico exige contexto adjacente | "15% a mais que 2023" perde sentido separado de "2023" | mantenha na mesma frase |
- Simplificação ideal em conflito com a preservação factual, ou que cria ambiguidade factual ou técnica: mantenha a forma complexa e anote no relatório com o molde literal:
```
⚠️ CONFLITO SIMPLIFICAÇÃO × TRAVA FACTUAL: [descrever o trecho].
Mantida forma complexa para preservar [precisão / modalidade / causalidade / exceção].
```
- **Citações, dados e siglas:** citação direta: nunca simplifique; preserve ipsis litteris | dado numérico: mantenha todos; explicação entre parênteses só se o texto-fonte permite | nome próprio e sigla: mantenha; expanda a sigla na 1ª ocorrência.

## Diferença para Didático e Jornalístico (decida o perfil por ela quando o pedido cabe em mais de 1)
| Aspecto | Português simplificado | Didático | Jornalístico |
|---|---|---|---|
| foco | acessibilidade por simplificação formal | explicação com exemplos | informação factual concisa |
| frases | R5 | variadas, com ritmo pedagógico | curtas, ordem direta |
| vocabulário | R4 e R7 | acessível, mas com progressão | preciso, sem adjetivação |
| listas | R10 | sim, com passos numerados | não (exceto infográfico) |
| exemplos | só os do texto-fonte | incentivados, nunca inventados | não cabem |
| repetição | R14 | permitida em reforço | evitada (concisão) |
| estrutura visual | R15 | pergunta -> explicação -> exemplo | lide + pirâmide invertida |
- Pronto quando, na candidata: cada regra de R1 a R15 que cabe no texto está aplicada | nenhuma informação foi removida nem acrescentada | modalidade igual ("pode" não virou "vai", "talvez" não sumiu) | citação direta intacta | dado numérico completo e no contexto correto | todo conflito tem o molde no relatório.
