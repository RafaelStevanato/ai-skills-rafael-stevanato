# Skill Evaluation: stevanato-skill-ui-dopamine

> Evaluated: 2026-11-15
> Source: /home/rafael-stevanato/Área de trabalho/Global/Nova versão/Stevanato AI Agents Skills/Claude/stevanato-skill-ui-dopamine
> Evaluator: skill-evaluation v2.1.0 (avaliador independente, sem leitura de avaliações anteriores)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 81.19/100 |
| Grade | A |
| Category | code-quality-and-review |
| Invocation | model-invoked (sem `disable-model-invocation`, SKILL.md:1-6) |
| Files | 55 (SKILL.md, 3 de licença e NOTICE, 2 assets, 42 em references/ incluindo 10 papéis, 7 em scripts/ incluindo o teste HTML) |
| Criteria scored / N/A | 17 scored, 1 N/A |

Contagem de linhas (teto da casa, menos de 100): SKILL.md 65 | maior .md de references/ 90 (premium.md, design-md-tokens.md) | assets/slop-report.md 90. Nenhum .md chega a 100. LICENSE-APACHE (202) não é .md e é texto de licença literal.

### Categoria (decisão pela árvore de `references/categories.md`)

- Perguntas 1 a 4: não. A skill não ensina chamada de API, não verifica produto, não consulta dado, não automatiza rotina de time.
- Pergunta 5 (gera arquivo a partir de molde): em parte. BUILD escreve UI e SYSTEM entrega papéis com molde (`references/papeis/*`). Mas nada é boilerplate copiado: toda saída nasce sob restrição.
- Pergunta 6 (revisa, lint, impõe qualidade): é o eixo dominante. O que o usuário recebe ao invocar é UI sob gate (PRE-FLIGHT e SELF-CHECK, `references/build.md:4,25`), `slop_scan.py` com modo hook, Slop Index com 6 regras absolutas, auditoria RCD e lint de `DESIGN.md`. 3 dos 5 modos (CONVERSÃO em auditoria, VALIDATE, EVALUATE) são revisão pura.
- Resultado: `code-quality-and-review` (ação primária = impor qualidade). Aplicam-se 17 e 18. Ficam fora 15 (sem setup: `design-md.md:9` proíbe instalar a CLI) e, por regra, 16, com override explicado no critério 16.

## Evidência primária executada (critério 17)

| Execução | Saída |
|---|---|
| `python3 scripts/test_slop_scan.py` | `ok 233` (cobre slop_scan, `--hook`, score.py, revenue_math, check_usage_boundary: test_slop_scan.py:268-308, 322-326) |
| Chrome headless sobre `scripts/anchor_probe.test.html` | `ok 16` (o grep devolveu a linha 2 vezes: título e corpo) |
| `slop_scan.py` em HTML com `hover:-translate-y-1`, `bg-gradient-to-r from-purple-500`, travessão e "Unleash" | 4 FALHA + 1 REVISE, exit 1 (gate acusa o que o SKILL.md:34-37 e 43 bane) |
| `check_usage_boundary.py "cassino online"` | exit 2 com mensagem de veto |
| `revenue_math.py sample-size --baseline 0.03 --mde 0.20` | 13.914 por variante (bate com `rcd.md:13`) |
| `score.py overall --cap 59` | 72,50 limitado a 59,00, nota C |

## Scorecard

### Axis 1: Trigger

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 1 | Invocation design | 2x | 82/100 | Model-invoked é a escolha certa: a skill precisa disparar sozinha em toda tarefa de UI e ser alcançável por outras (SKILL.md:1-6, sem flag). O custo de contexto é 1 descrição de ~390 caracteres (SKILL.md:4), contida para uma skill de 5 modos. Desconto: as skills legadas anti-slop e anti-slop-ui-ux seguem model-invoked na mesma sessão e disputam o mesmo gatilho (portfólio, fora de nota; registrado como custo). |
| 2 | Description quality | 2x | 78/100 | Abre pelo domínio ("UI e front-end", SKILL.md:4), tem 1 ramo por modo (UI, conversão, design system, nota de slop) e gatilhos de fala real ("anti-slop", "Slop Index", "cara de IA"). Fecha com catch-all ("toda tarefa que cria, altera, revisa ou avalia interface"). Fraquezas: lista de sinônimos dentro do 1º ramo (tela, componente, animação, microcopy) re-nomeia o mesmo ramo; "microcopy" colide com a skill de prosa (SKILL.md:23); VALIDATE só aparece como `DESIGN.md` solto. Sem trigger eval rodado, o piso fica sem prova. |

### Axis 2: Structure

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 3 | Steps vs. reference clarity | 1x | 85/100 | Separação nítida: SKILL.md é roteador + regras sempre ativas (14-44), build.md é passo a passo numerado com "Pronto quando" (build.md:4-32), dopamina/visual/tells são referência com cabeçalho "leia quando" (dopamina.md:1, visual.md:1). Co-locação boa: motor de dopamina inteiro em dopamina.md:4-54. Desconto: SKILL.md:40-44 resume o motor que dopamina.md detalha (resumo + ponteiro, aceitável). |
| 4 | Branch-aware disclosure & pointers | 2x | 88/100 | Tabela de modos com "Leia e siga" (SKILL.md:15-21) e mapa com condição por arquivo (SKILL.md:47-57). Cada arquivo de modo reabre a escolha por tema: rcd.md:30-45 ("abra só o que a pergunta pede"), system.md:34-44, avaliacao.md:10. build.md:5-6 separa tela nova (5 leituras) de edição pontual. Ponteiros com ramo explícito, sem "see also". Fraqueza: SKILL.md:57 junta 8 grupos de arquivo em 1 linha com "só quando o arquivo do modo mandar", indireto; o agente precisa ter lido o arquivo do modo antes. |
| 5 | Conciseness | 2x | 78/100 | SKILL.md tem 65 linhas e todo .md fica abaixo de 100 (teto da casa cumprido). Mas várias linhas passam de 500 caracteres (SKILL.md:36, 43; build.md:27, 29) e custam leitura. BUILD de tela nova carrega ~525 linhas (SKILL.md 65 + build 39 + visual 63 + interacao 38 + copy 20 + dopamina 60 + premium 90 + tokens 18 + dois catálogos de tells 132) por mandato de build.md:5 e :30. Disclosure por ramo segura o sprawl, mas o caminho BUILD é pesado. |
| 6 | Coherent scope | 1x | 66/100 | Um domínio (UI de qualidade) e uma espinha comum (Slop Index = 0, motor de dopamina, veto: SKILL.md:26-44). Mas são 5 modos com saídas diferentes: código de UI, auditoria de receita (rcd.md), 10 geradores de marca/deck/Figma (system.md:34-44), CLI de `DESIGN.md` (design-md.md) e nota de slop. SYSTEM papéis 04 (47+ assets de marketing) e 10 (apresentação) já saem do campo "interface". A fusão é decisão registrada; nota é pelo resultado: composição real, escopo largo. |

### Axis 3: Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 90/100 | Vocabulário próprio, repetido igual em todos os arquivos: "Mesmo frame", "Carga fantasma", "Botão fixo" (SKILL.md:41-43, dopamina.md:14,19,28, build.md:31, system.md:52), "Slop Index = 0", PRE-FLIGHT/SELF-CHECK, "premium pair", IDs de tell (M1, X3). Trace-checkable de verdade: a linha `PRE-FLIGHT:` (build.md:7-8), o fecho `SELF-CHECK: pass` (build.md:32), `FALHA 0` (build.md:29) e a tag `BRIEF:` (SKILL.md:10) aparecem no output e dão grep. Desconto: a premissa "deficiência dopaminérgica" (SKILL.md:8) é longa e some depois; o que ancora é "estímulo" e "decoração: corte". |
| 8 | Completion criteria & legwork | 2x | 86/100 | "Pronto quando" checável em build.md:9,17,23; fecho com string exata em build.md:32; avaliacao.md:47,50,52,54,58,62 (cada passo com critério exaustivo: "todo grupo do catálogo foi varrido e todo tell registrado tem citação"); rcd.md:14 (3 condições); rcd-diagnostico-lp.md:10; papéis com "Critério de pronto" (papeis/01:31, papeis/06:27); regras absolutas como piso de reprovação (SKILL.md:26). Lacunas: rcd.md:11-13 e system.md:6-8 não fecham passo com critério; design-md.md:38 diz "confirme que o arquivo passa" sem número de findings. |
| 9 | Gotchas section | 2x | 92/100 | Seção Armadilhas em 6 arquivos: SKILL.md:63-65, build.md:34-39 (5 itens, "vistas em ensaio desta skill"), dopamina.md:56-60, tokens.md:15-18, rcd.md:47-57 (11 itens), avaliacao.md:64-71. Cada item é falha específica com mecanismo (build.md:35 "coluna `auto` cedeu 3 px", build.md:37 `--virtual-time-budget` congela `requestAnimationFrame`). SKILL.md:63-65 é fina (2 itens), mas o resto compensa. |
| 10 | Grounded in expertise | 2x | 82/100 | Alto onde houve ensaio: build.md:35-39 com números medidos (3 px, 16,4 px, 54,6 px), rcd-auditoria.md:21 (corrige regra que vazou no ensaio de CONVERSÃO), scripts testados contra regressão real. Versões e hashes reais em design-md.md:43,77. Pior onde herdou: papéis 01 a 10 são role-play genérico ("Principal Designer na Apple", papeis/01:2) e premium.md:45-47 traz opinião de gosto sem caso. SYSTEM, VALIDATE e EVALUATE não tiveram ensaio próprio. |
| 11 | Avoids railroading | 1x | 64/100 | Muita declaração fixa: faixas numéricas (dopamina.md:7-9, 41-44: 120 a 160 ms, stiffness 350-450), linha PRE-FLIGHT com 10 campos obrigatórios (build.md:8), "mantenha os moldes sem alteração" (system.md:49), "vale a mais estrita" (SKILL.md:11). Válvulas reais: `BRIEF:` e `motivo:` (SKILL.md:10, build.md:28), pares premium (SKILL.md:11), testes de alma como procedimento (premium.md:49-67) e "julgue" em build.md:27. A rigidez é a tese do dono, mas reduz adaptação. |

### Axis 4: Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 76/100 | Núcleo limpo: SKILL.md e build.md quase não têm frase removível. Candidatos a no-op, por linha: references/rcd-diagnostico-lp.md:58-60 (reapresenta a lista dos 10 passos), :69-77 (9 linhas de teoria e créditos), :4-5 (pergunta retórica); references/design-md.md:7 e :80 (repetem :10, :12, :33), :81 (exemplo de relatório); references/copy.md:9 (repete :8 "causa + conserto" e a regra global de microcopy); references/interacao.md:9 (repete :8 "campos que `goal` exige"); references/dopamina.md:2 (1ª frase restate da filosofia, SKILL.md:8); references/rcd.md:3 (1ª metade é slogan); SKILL.md:22 (último ramo "sem sinal -> pergunte qual" é default); references/premium.md:36 duplica a lógica de dopamina.md:41-48. Soma de ~30 a 40 linhas em ~2.170, concentradas fora do núcleo. |
| 13 | Single source of truth | 1x | 62/100 | Duplicações reais: (a) references/exclusoes.md:57-89 (checklist) repete avaliacao.md:46-63 (cite-or-cut :62-66 = avaliacao :46-49; "6 regras" :77 = :51; "math from script" :81 = :57); (b) pontuacao.md:77-82 repete avaliacao.md:51 e SKILL.md:26-33; (c) download local do `DESIGN.md` 3 vezes em design-md.md:7,10,33 e "relinte" 2 vezes em :12 e :38; (d) ban de eyebrow/pill em SKILL.md:36, visual.md:47, tells K2/K20, contextos.md:12; (e) "barra de progresso credita só passo concluído" em dopamina.md:12 e rcd.md:48; (f) `S` definido em SKILL.md:9 e build.md:2 (este último é defensável: arquivo carregado isolado). Boa prática: veto fica em 1 lugar com ponteiro (rcd.md:6) e `references/rcd-conversao.md:3` aponta o SKILL.md em vez de copiar. |
| 14 | Relevance & sediment | 1x | 72/100 | Obra de 2026-11-15, sem camadas velhas no núcleo. Sedimento visível: design-md.md:43-55 (lista de regras com versão e hash de 2026-07-27 que o próprio arquivo manda tratar como "fallback", :34), design-md.md:77-79 (nomes de skills externas "conferidos em 2026-09-16" e aviso de skill que "não existe mais"), rcd-diagnostico-lp.md:69-78 (citações). SKILL.md:23 e copy.md:2 apontam para `stevanato-skill-prose-ptbr` "quando instalada": referência condicional a skill que não está na lista da sessão. |

### Conditional criteria

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 15 | Setup flow | 1x | N/A | Fora da categoria. Nenhuma instalação: design-md.md:9 proíbe instalar a CLI e manda `npx`; scripts usam só a biblioteca padrão. Não há o que configurar além do veto, que o critério 18 cobre. |
| 16 | Memory mechanism | 1x | 78/100 | Override: fora das categorias listadas, mas CONVERSÃO tem memória projetada. `rcd-log.md` na raiz do projeto (rcd.md:11,16): formato fixo (`## <data>`, `via:`, `principle:`, `move:`, `result:`), leitura antes de agir ("nunca repita jogada que falhou"), atualização de `pending` e campo `via:` como telemetria de gatilho. Fica no projeto, não na pasta da skill, então sobrevive a atualização. Limites: só o modo CONVERSÃO usa; EVALUATE faz tracking por caminho de relatório (avaliacao.md:14), não por log. |
| 17 | Scripts & libraries | 1x | 92/100 | 5 scripts + sonda de navegador, todos documentados em SKILL.md:59-61. Executados por mim: test_slop_scan.py `ok 233`, anchor_probe.test.html `ok 16`, slop_scan, check_usage_boundary, revenue_math e score.py com saída correta (tabela acima). Cobertura de teste inclui score.py, revenue_math e boundary (test_slop_scan.py:322-326) e o modo hook (268-308). Contratos claros: exit 0/1/2 (slop_scan.py:3-14), limites declarados (slop_scan.py:14, SKILL.md:64). Descontos: a prova de âncora exige Chrome headless e a regex não vê layout em runtime (limite honesto, mas deixa um buraco no gate de BUILD). |
| 18 | On-demand hooks | 1x | 88/100 | references/hooks.md (13 linhas): 2 blocos JSON prontos (PostToolUse com `slop_scan.py --hook`, UserPromptSubmit e PreToolUse com o veto), instalação só com aprovação (hooks.md:1), prova antes de confiar (hooks.md:11), saída de falso positivo (hooks.md:12) e incerteza declarada sobre subagente (hooks.md:13). Modo `--hook` testado (test_slop_scan.py:268-308). Falta apenas a matriz de que ferramentas e de que modos o hook cobre. |

## Pontuação (saída literal do script)

```
$ python3 /home/rafael-stevanato/.claude/skills/skill-evaluation/scripts/score.py --fail-below 80 1:82:2 2:78:2 3:85:1 4:88:2 5:78:2 6:66:1 7:90:2 8:86:2 9:92:2 10:82:2 11:64:1 12:76:2 13:62:1 14:72:1 15:NA:1 16:78:1 17:92:1 18:88:1
applicable criteria: 17  |  N/A: 15
sum(score x weight) = 2111
sum(weight) = 26
overall = 81.19  ->  grade A
exit=0
```

## Trigger Eval

**Pulado.** Motivo: o kernel vivo ainda roteia UI para as skills legadas anti-slop e anti-slop-ui-ux; rodar depois de implantar o kernel novo. Hit rate e leak rate não foram medidos. Os critérios 1 e 2 ficam sem prova de gatilho e foram pontuados só por leitura da descrição (SKILL.md:4).

### Prompts de regressão (gerados, não executados)

| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Cria a tela de faturas do meu SaaS em React com Tailwind: tabela, filtro por status e botão de exportar. | should-trigger | não executado | n/a |
| 2 | Minha landing page recebe 4 mil visitas por mês e converte 0,8%. Onde a venda está quebrando? | should-trigger | não executado | n/a |
| 3 | Olha esse dashboard que a IA gerou. Tá com cara de IA? Me dá uma nota de 0 a 100. | should-trigger | não executado | n/a |
| 4 | Monta o design system da minha marca com tokens de cor e tipografia e valida o DESIGN.md. | should-trigger | não executado | n/a |
| 5 | O botão Salvar pula uns pixels quando aparece a mensagem de erro no formulário. Corrige no componente. | should-trigger | não executado | n/a |
| 6 | Escreve um post de LinkedIn de 900 caracteres sobre a nossa rodada de investimento. | should-not-trigger | não executado | n/a |
| 7 | Refatora essa função Python de juros compostos para usar Decimal e acrescenta teste. | should-not-trigger | não executado | n/a |
| 8 | Cria um endpoint FastAPI que lista pedidos com paginação por cursor. | should-not-trigger | não executado | n/a |
| 9 | Escreve o roteiro de 30 segundos de um Reels sobre o meu curso de fotografia. | should-not-trigger | não executado | n/a |
| 10 | Explica a diferença entre OAuth 2.0 e OIDC com um exemplo. | should-not-trigger | não executado | n/a |

### Results

| Metric | Value |
|--------|-------|
| Should-trigger hit rate | n/a (pulado) |
| Should-not-trigger leak rate | n/a (pulado) |
| Other skills observed | n/a (pulado) |

### Observations

- Alvos de vazamento prováveis: prompt 6 e 9 (texto autoral, território da skill de prosa; SKILL.md:23 já faz essa fronteira só para texto corrido) e prompt 7 (skill de código). O prompt 8 testa se "interface" na descrição puxa backend.
- Prompt 5 é o caso difícil do ramo positivo: não usa "UI" nem "tela", só um sintoma de layout. Mede se o catch-all de SKILL.md:4 basta.
- Rodar o conjunto inteiro depois de o kernel novo substituir as legadas, para que "Other skills" mostre só concorrência real.

## Failure Modes Detected

| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Duplication | references/exclusoes.md:57-89 vs references/avaliacao.md:46-63; references/pontuacao.md:77-82 vs avaliacao.md:51; references/design-md.md:7,10,33 e :12,38 | Cada arquivo de modo ou de apoio re-embala o procedimento que o outro já dá | Colapsar em fonte única; trocar a cópia por ponteiro com condição (mechanics.md §5) |
| Sediment | references/design-md.md:43-55,77-79; references/rcd-diagnostico-lp.md:69-78; SKILL.md:23 e references/copy.md:2 (skill de prosa condicional) | Material de versão datada e créditos copiados junto da fonte | Cortar o que o próprio arquivo manda tratar como fallback; deixar o comando que gera a lista em runtime |
| No-ops | references/rcd-diagnostico-lp.md:58-60; references/copy.md:9; references/interacao.md:9; references/dopamina.md:2; references/rcd.md:3 | Frases que restatam a vizinha ou a regra global | Teste de deleção frase a frase; apagar a frase inteira |
| Weak steering | SKILL.md:12 ("No 1º uso em cada projeto"): o agente não tem como saber se é o 1º uso; nada marca o que já rodou | Gatilho depende de memória que a sessão não guarda | Trocar por gatilho observável: "antes da 1ª edição de UI da sessão, em cada raiz de projeto" |
| Sprawl (por caminho) | references/build.md:5 e :30 mandam ~525 linhas de leitura em tela nova, com catálogos de tells inteiros (132 linhas) | Self-check lê catálogo por completo, não por eixo tocado | Ler só o catálogo do eixo que a mudança tocou; manter o catálogo completo para EVALUATE |
| Premature completion | Dispensado: build.md:9,17,23,32 e avaliacao.md:47-62 têm critério checável. Lacuna menor em references/rcd.md:11-13 e references/system.md:6-8 | n/a | n/a |
| Buried steps | Dispensado: referência pesada fica atrás de ponteiros (SKILL.md:47-57); passos de build.md ficam no topo | n/a | n/a |

## Prioritized Actions

### 1. Colapsar o checklist duplicado de exclusões

**Evidence:** references/exclusoes.md:57-89 repete references/avaliacao.md:46-63 (cite-or-cut, premium pair, 6 regras, math por script).

**Fix:** Em exclusoes.md, manter só os itens ausentes do fluxo (exclusion checks :71-74 e self-audit :86-89) e trocar o resto por "o fluxo em `references/avaliacao.md` passos 1 a 7 vale como checklist". Corta ~20 linhas e fecha a deriva entre cópias.

### 2. Dar gatilho observável ao veto

**Evidence:** SKILL.md:12 ("No 1º uso em cada projeto"); hooks.md:13 admite que o hook pode não alcançar subagente.

**Fix:** Reescrever como "antes da 1ª edição de UI da sessão em cada raiz de projeto, rode `python3 S/scripts/check_usage_boundary.py` na raiz; repita se a raiz mudar". Mantém o exit 2 e o `.rcd-boundary-ok` do usuário.

### 3. Podar sedimento e teoria copiada

**Evidence:** references/design-md.md:43-55 e :77-79; references/rcd-diagnostico-lp.md:58-60 e :69-78.

**Fix:** Apagar os 4 blocos. Em design-md.md deixar só a ordem canônica (:67) e "rode `spec --rules-only`" (:11,34). Em rcd-diagnostico-lp.md manter a autoria e a data do artigo (:77-78) por atribuição. Corta ~30 linhas sem mudar comportamento.

### 4. Apagar os no-ops e reduzir a leitura do self-check

**Evidence:** references/copy.md:9; references/interacao.md:9; references/dopamina.md:2; references/build.md:30.

**Fix:** Apagar copy.md:9, interacao.md:9 e a 1ª frase de dopamina.md:2. Em build.md:30 trocar "Varra os tells de [2 arquivos]" por "varra o catálogo do eixo que a mudança toca; EVALUATE lê os 2 inteiros".

## Bonus Patterns

| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | SELF-CHECK com gate `slop_scan.py` e prova `__ancora.confere()` até `FALHA 0` (build.md:25-32); relinte em design-md.md:38; passo 7 de avaliacao.md:63. |
| Output templates | Present | Linha PRE-FLIGHT (build.md:8), `assets/slop-report.md` e `assets/slop-report-evolucao.md`, molde de auditoria em rcd-auditoria.md:6-25, Prescription template em premium.md:69-90. Moldes em inglês de propósito, por decisão registrada. |
| Procedures over declarations | Present | Passos de BUILD, SOP de aquisição de evidência (avaliacao.md:24-44), testes de alma por eixo (premium.md:49-67), diagnóstico de LP em 10 passos. A camada de regras de visual.md e dopamina.md é declarativa. |
| Defaults over menus | Present | BUILD é o modo padrão (SKILL.md:17); `context: auto` (avaliacao.md:7); par premium como padrão de substituição (SKILL.md:11); planos "padrão 3" (rcd.md:56). Exceção declarada: menu dos 10 geradores é menu por natureza (system.md:34-44). |
| Trace-checkable steering | Present | `PRE-FLIGHT:` (build.md:7), `SELF-CHECK: pass` (build.md:32), `FALHA 0`/`__ancora` (build.md:29), `BRIEF:`/`motivo:` (SKILL.md:10), IDs de tell (M1, X3, K2): todos distintivos e fáceis de grep. |

## Grade Scale

|Grade|Range|Meaning|
|-------|-------|---------|
|A|80-100|Production-quality, reference skill|
|B|60-79|Good skill, minor improvements needed|
|C|40-59|Functional but significant gaps|
|D|20-39|Needs substantial rework|
|F|0-19|Skeleton only, not production-ready|

## Histórico

v1 75,00 (B) | v2 75,96 (B) | v3 75,08 (B) | v4 = esta avaliação (81,19, A)

---

*Gerado com [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0.*

## Pós-avaliação
- Depois desta avaliação mudou só `SKILL.md:12` (gatilho observável do veto: antes do 1º uso da skill na sessão, em cada raiz de projeto), ação 2 do avaliador. As ações 1, 3 e 4 ficaram abertas por decisão do autor: o checklist de `references/exclusoes.md` e as listas de `references/design-md.md` e de `references/rcd-diagnostico-lp.md` são conteúdo legado preservado (perda zero).
- Leia a nota com a margem: as 3 avaliações independentes anteriores deram 75,00, 75,96 e 75,08; esta deu 81,19 depois da 4ª rodada de correções.
