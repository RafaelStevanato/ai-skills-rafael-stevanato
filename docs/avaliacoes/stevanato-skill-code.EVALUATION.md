# Revisão de code (18/12/2026)

Revisão incremental das ações prioritárias. Mantive categoria, pesos e notas dos critérios não listados. A avaliação original segue abaixo.
As notas refletem leitura técnica. Não houve medição de disparo automático em uma instalação nova. O script calcula a média ponderada.

| Critério | Anterior | Atual | Evidência na pasta da skill |
|---|---|---|---|
| 4 | 85 | 91 | Ações 1 e 2. SKILL.md abre por papel. Só a tarefa de fecho roda o gate pelo planejador. Repetição só depois de sanar falha. |
| 5 | 74 | 87 | Ação 4. Chat e documentos locais saíram do fluxo comum para references/chat.md e repositorio.md. |
| 11 | 55 | 75 | Ação 5. Alcance dispensa espera sem contestação. Pedido explícito ainda exige anuência para corte. |
| 12 | 76 | 84 | Ação 4. Abertura sem persona e sem lista ornamental. A matriz de prova ainda prescreve o mínimo. |
| 13 | 72 | 88 | Ação 2. O kernel detém Ponytail. references/orquestracao.md usa Fecho do planejador. |
| 14 | 86 | 90 | Ação 3. Orquestração identifica a lacuna real do diff_gate em testes existentes. |
| 17 | 88 | 90 | scripts/test_diff_gate.py distingue aviso em stderr de reprovação. Extensão sem leitura ainda exige revisão. |

`python3 skills/stevanato-skill-ops/scripts/score.py --fail-below 80 1:88:2 2:78:2 3:90:1 4:91:2 5:87:2 6:65:1 7:88:2 8:88:2 9:86:2 10:80:2 11:75:1 12:84:2 13:88:1 14:90:1 15:NA:1 16:NA:1 17:90:1 18:NA:1`

`overall = 84.92  ->  grade A`

---

# Skill Evaluation - stevanato-skill-code

> Evaluated: 2026-11-15
> Source: /home/rafael-stevanato/Área de trabalho/Global/Nova versão/Stevanato AI Agents Skills/Claude/stevanato-skill-code
> Evaluator: skill-evaluation v2.1.0
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

Histórico de notas independentes nesta data, 1 avaliador novo por versão: v1 69,24 | v2 77,72 | v3 80,00 | v4 78,92 | esta versão: 80,92.

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 80.92/100 |
| Grade | A |
| Category | code-quality-and-review |
| Invocation | model-invoked |
| Files | 5 |
| Criteria scored / N/A | 15 scored, 3 N/A |

Comando usado: `python3 /home/rafael-stevanato/.claude/skills/skill-evaluation/scripts/score.py --fail-below 80 1:88:2 2:78:2 3:90:1 4:85:2 5:74:2 6:65:1 7:88:2 8:88:2 9:86:2 10:80:2 11:55:1 12:76:2 13:72:1 14:86:1 15:NA:1 16:NA:1 17:88:1 18:NA:1`

Saída literal:

```
applicable criteria: 15  |  N/A: 15, 16, 18
sum(score x weight) = 1942
sum(weight) = 24
overall = 80.92  ->  grade A
```

Categoria: a árvore de decisão para na pergunta 6 (revisar, impor qualidade em código existente). A skill escreve código, mas o que ela entrega de próprio é regra de enxugamento, critério de revisão (SKILL.md:8, "em revisão de código, os passos 2, 3 e 5 são o critério") e um gate
determinístico de diff (SKILL.md:50, scripts/diff_gate.py). Não há template de geração (pergunta 5 não casa).

Testes: `python3 test_diff_gate.py` devolveu `ok 49` com exit 0. Rodei também o gate em repositório git temporário: `# incrementa` virou REVISE, `# TODO fix` e `# ...` viraram FALHA com exit 1, arquivo de teste novo apareceu só como "arquivo novo" REVISE. A pasta `__pycache__` foi apagada.

Limites do ambiente que pesaram nas notas: teto do autor de menos de 100 linhas (SKILL.md tem 79 por `wc -l`, orquestracao.md tem 9); sintaxe comprimida e PT-BR aceitos; decisões 1 a 9 do autor tratadas como dadas.

## Scorecard

### Axis 1 - Trigger

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 1 | Invocation design | 2x | 88/100 | Model-invoked sem `disable-model-invocation` (SKILL.md:1-6). Combina com o uso: carregada em toda tarefa de código por roteamento global, precisa ser alcançável por outros agentes e por subagentes via ferramenta Skill. O custo de contexto é permanente (descrição de 1 parágrafo, SKILL.md:3-4, mais corpo de 79 linhas e 12 KB), mas é o preço do alcance escolhido. Sem sinal de que deveria ser user-invoked. |
| 2 | Description quality | 2x | 78/100 | Palavras líderes no início ("Código, refatoração, debug, arquitetura, dependência e testes", SKILL.md:4) e 1 ramo por situação: tarefa de código, delegação a modelo menor, pedido de simplicidade. Sem identidade redundante com o corpo. Desconto: "ponytail", "be lazy", "simplest solution", "yagni", "over-engineering" e "código inchado" (SKILL.md:4) são 6 sinônimos do mesmo ramo, o que o critério trata como duplicação. Literais herdados por ordem do dono (decisão 7), então o desconto é pequeno. A frase de abertura cobre "toda tarefa que escreve, altera ou revisa código", o que já subsume os termos de uso. |

### Axis 2 - Structure

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 3 | Steps vs. reference clarity | 1x | 90/100 | Passos 1 a 6 numerados e ordenados (SKILL.md:10-51), cada um com "Pronto quando"; referência separada em Código, Repositório, Chat e Armadilhas (SKILL.md:53-79), com a regra de aplicação declarada em SKILL.md:8 e :53. Cada conceito fica sob 1 título (matriz de testes em SKILL.md:38-47, gate em :49-51). Falta só um cabeçalho que una as 4 seções de referência. |
| 4 | Branch-aware disclosure & pointers | 2x | 85/100 | Ponteiro exemplar em SKILL.md:34: condição ("Você planeja e o host tem subagente"), gatilho temporal ("antes de delegar a 1ª tarefa, que pode ser a busca do passo 2") e conteúdo do alvo (6 itens). Só o ramo planejador paga por orquestracao.md. O ramo executor fica inline em SKILL.md:35, o que é correto porque o executor não vê o arquivo. Desconto: Repositório (SKILL.md:63-65, regras de arquivo de instrução e doc) só serve ao ramo que toca docs, e a seção Chat só ao ramo de resposta longa; ficam inline por ordem do dono (decisão 5), então o desconto é leve. |
| 5 | Conciseness | 2x | 74/100 | 79 linhas por `wc -l`, dentro do teto de 100 e da meta de 80 do autor, e 9 linhas de referência. Mas as linhas são densas: SKILL.md:11 (~620 caracteres), :50-51 (~1 400 caracteres juntas), :73 (~700). O arquivo pesa 12 242 bytes e a skill carrega em toda tarefa de código. A contagem de linhas esconde parte do custo real em tokens. Há candidatos a corte que não dependem de decisão do dono (ver critério 12). |
| 6 | Coherent scope | 1x | 65/100 | O núcleo é 1 coisa: mudança mínima de código com prova e fecho (passos 1-6). Ao redor vivem 3 assuntos separáveis: delegação a modelos (SKILL.md:32-36 e orquestracao.md), higiene de docs e arquivos de instrução do repositório (SKILL.md:60-65) e voz de chat Caveman Ultra (SKILL.md:67-74). A decisão 2 explica por que Chat mora aqui, e a skill compõe bem entre eles, mas o critério pergunta se ela faz 1 coisa. |

### Axis 3 - Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 88/100 | Palavras distintas e repetidas de forma consistente: "alcance" (SKILL.md:2, :19, :29, :57 e passo 2), "escada" e "degrau" (SKILL.md:22, :24, :30), "Pronto quando" (6 passos), "Fronteiras (nunca corte)" (SKILL.md:57, orquestracao.md:8), "carga literal" (SKILL.md:58, :69), "contorno:" (SKILL.md:58 e diff_gate.py:16, :68), "fecho" (SKILL.md:49, :51, orquestracao.md:7). "Quem pensa não digita" (SKILL.md:32) e "deleção vence adição" (SKILL.md:54) ancoram prioridade em poucas palavras. "Carga literal" cobre 2 contextos (comentário existente e chat) sem se desviar do sentido. |
| 8 | Completion criteria & legwork | 2x | 88/100 | Os 6 passos fecham em critério verificável e exaustivo: "cada contestação tem destino" (SKILL.md:13), "cada ocorrência tem destino: muda \| não muda, com motivo" (SKILL.md:20), "nomeia o degrau usado e por que cada degrau anterior não resolve" (SKILL.md:30), "toda tarefa voltou com prova, não com relato" (SKILL.md:36), "cada linha aplicável da matriz tem o seu teste passando e nenhuma linha de 0 ganhou teste" (SKILL.md:47), critério de fecho com 5 condições (SKILL.md:51). Desconto: os critérios dos passos 2 e 3 vivem "no seu raciocínio" (SKILL.md:20, :30), sem rastro externo para conferir. |
| 9 | Gotchas section | 2x | 86/100 | Seção Armadilhas com 3 itens concretos (SKILL.md:77-79): `rg` ignora `.gitignore` e uso dinâmico escapa do símbolo; pipe devolve exit do `tail`; gate é piso e não lê extensões fora de TOKEN. Mais a armadilha de orquestração (orquestracao.md:9, regravação com elisão) e os limites declarados em `contorno:` no script (diff_gate.py:16, :68). Cada item nomeia a falha e a saída. Faltam gotchas só do ramo planejador além da linha de elisão. |
| 10 | Grounded in expertise | 2x | 80/100 | Sinais de falha observada: os 49 casos de teste incluem falsos positivos reais (`...rest`, `Status.TODO`, `#define TODO`, `.skip(10)` em código de produção, test_diff_gate.py:15-63); a armadilha de elisão por modelo menor (orquestracao.md:9); o pipe que mascara exit (SKILL.md:78). Parte do corpo é prática geral de mínimo código (escada, YAGNI; SKILL.md:22-30, :54-55), herdada de ponytail por ordem do dono. Não há fato de projeto, e isso é coerente com uma skill global. |
| 11 | Avoids railroading | 1x | 55/100 | Prescritiva em excesso para uma skill carregada em toda tarefa: "Execute os passos 1 a 6 em ordem" (SKILL.md:8), contestação obrigatória com espera da resposta antes da 1ª edição no nível padrão (SKILL.md:11), linha de fecho com 6 campos e separador fixo (SKILL.md:51), matriz fechada de testes (SKILL.md:41-43), "Proíba sem pedido" com 8 itens (SKILL.md:55). Pontos a favor: default claro com alternativas curtas (`full`, `lite`, SKILL.md:12) e escada que o agente adapta (SKILL.md:22-30). O nível ultra vem do dono (decisão 5), então a nota reflete o efeito, não culpa o autor. |

### Axis 4 - Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 76/100 | Teste de deleção frase a frase, com ceticismo extra por ser skill nova. Candidatos: SKILL.md:8, "resolva o problema inteiro com o melhor código, organização limpa" (padrão do modelo; "menor quantidade de linhas" muda comportamento e fica); SKILL.md:65, "nunca crie doc não pedido (README, resumo, plano, changelog)" (o host já proíbe); SKILL.md:71, "sem emoji" (padrão do host); SKILL.md:74, "saudação, hedge, cortesia" (parcialmente padrão); SKILL.md:36, "toda tarefa voltou com prova, não com relato" (repete orquestracao.md:8, "aceite prova, não relato"); SKILL.md:53, o parêntese "(vale em todos os passos)" (repete SKILL.md:8). Não pontuei contra: "deleção vence adição", "simplicidade direta vence abstração", "voz ativa", "em empate de tamanho vence a solução mais legível" (SKILL.md:54, :70) e as 7 saídas de prosa plena (SKILL.md:73), por exigência do dono (decisão 9). Estimo 8 a 10% das frases como no-op fora dessas. O resto altera comportamento (SKILL.md:16, :17, :44, :46, :57, :63, :78). |
| 13 | Single source of truth | 1x | 72/100 | Cópia do executor no briefing (SKILL.md:35 vs orquestracao.md:6) é intencional (decisão 4) e não pesou. Duplicações que pesaram: "prova, não relato" (SKILL.md:36, orquestracao.md:8); "checagem do lote 1 única vez" em SKILL.md:45, :51 e orquestracao.md:7; elisão em SKILL.md:79, orquestracao.md:6 e :9 e no script; limite de 100 linhas em SKILL.md:63-64 e diff_gate.py:25, :120 (o script é a aplicação, a prosa é a regra: aceitável); destino da contestação em SKILL.md:11, :13 e :51. O trio de itens sobre o gate está bem distribuído, mas o rótulo "1 vez" não é único (ver Prioritized Actions 2). |
| 14 | Relevance & sediment | 1x | 86/100 | Sem camada velha. Referências cruzadas conferem com os arquivos: os 6 itens de SKILL.md:34 batem com os cabeçalhos de orquestracao.md:2-8; exit 0/1/2 de SKILL.md:50 batem com diff_gate.py:8 e :134; `sem leitura:` de SKILL.md:79 bate com diff_gate.py:129. Pendências: orquestracao.md:8 aponta "3ª linha de Armadilhas" por posição, o que quebra se alguém inserir item; orquestracao.md:6 diz que o gate cobre "sem teste fora do briefing", mas o gate só lista arquivo novo como REVISE (diff_gate.py:125-126) e não vê edição de teste existente; LICENSE com titular DietrichGebert (LICENSE:3) sem nota de origem na skill. |

### Conditional criteria

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 15 | Setup flow | 1x | N/A | Fora da categoria code-quality-and-review. A skill não precisa de configuração: o gate roda com `python3` da stdlib e `git` (diff_gate.py:10-14), sem credencial, sem estado. |
| 16 | Memory mechanism | 1x | N/A | Fora da categoria. O gate lê o diff de cada vez, sem histórico (diff_gate.py:109-117), e a skill não pede log entre execuções. |
| 17 | Scripts & libraries | 1x | 88/100 | `scripts/diff_gate.py` (141 linhas) é determinístico, com docstring de uso e exit codes (diff_gate.py:2-8), limites declarados como `contorno:` (diff_gate.py:16, :52, :68), tratamento de erro com exit 2 distinto de FALHA (diff_gate.py:138-141) e extensões sem leitura listadas no resumo (diff_gate.py:128-129). `test_diff_gate.py` traz 49 casos e 1 teste ponta a ponta com repositório git temporário (test_diff_gate.py:15-71), todos passando. Em teste manual o gate se comportou como o SKILL.md:50 descreve. Desconto: cobertura de "teste fora do briefing" é só "arquivo novo" (limitação, ver critério 14), e o teste ponta a ponta cobre 1 caminho. |
| 18 | On-demand hooks | 1x | N/A | Override explicado: a categoria aplica o critério, mas o autor decidiu sem hook porque a documentação do host não confirma hook de skill em subagente (quem grava arquivo) e a chave `hooks` impede o envio ao claude.ai (decisão 1). O padrão não cabe aqui, então não pontuei. O risco que sobra é a execução manual do gate (SKILL.md:50) depender de o agente seguir o passo 6, mitigado por "Pronto quando" (SKILL.md:51) e pela revisão em orquestracao.md:7-8. |

## Trigger Eval

Skipped: o roteamento global em vigor ainda manda carregar ponytail e caveman em toda tarefa de código (o kernel novo só é implantado depois da Skill 5/5), então rodar agora mediria a competição com as skills legadas e não a descrição. A skill carrega pela ferramenta Skill em subagente
(verificado em 2026-11-15). Rodar os 10 prompts abaixo depois de implantar o kernel.

### Prompts tested

| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Tem um bug no cálculo de frete: pedido acima de 200 reais ainda cobra frete. Arruma. | should-trigger | não rodado | - |
| 2 | Refatora o módulo de autenticação, tá com muita duplicação. | should-trigger | não rodado | - |
| 3 | Preciso de uma lib de datas pra esse projeto Node, qual você adiciona? | should-trigger | não rodado | - |
| 4 | Revisa esse PR antes de eu mergear: mudou o parser de CSV. | should-trigger | não rodado | - |
| 5 | Isso aqui tá over-engineered demais, simplifica essa classe de configuração. | should-trigger | não rodado | - |
| 6 | Escreve a legenda do Reels de lançamento do produto. | should-not-trigger | não rodado | - |
| 7 | Meu site não aparece no ChatGPT; como melhoro a descoberta por agentes? | should-not-trigger | não rodado | - |
| 8 | Abre o painel da Cloudflare e me diz quantos Workers estão ativos. | should-not-trigger | não rodado | - |
| 9 | Reescreve esse e-mail pro cliente pedindo o pagamento atrasado, sem soar grosso. | should-not-trigger | não rodado | - |
| 10 | Qual a diferença entre margem e markup? | should-not-trigger | não rodado | - |

### Results

| Metric | Value |
|--------|-------|
| Should-trigger hit rate | não rodado |
| Should-not-trigger leak rate | não rodado |
| Other skills observed | não rodado |

### Observations

Sem execução, sem dados de gatilho. Pontos a olhar quando rodar: o prompt 3 (escolha de dependência) e o 4 (revisão de PR) dependem de a descrição, que lista "dependência" e "revisa código" (SKILL.md:4), vencer a competição com ponytail; o prompt 10 (margem e markup) é pergunta de negócio sem
código e deve ficar fora; o prompt 8 (painel da Cloudflare) testa se "arquitetura" e "dependência" vazam para tarefa de operação sem código.

## Failure Modes Detected

| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Weak steering | SKILL.md:8 manda o planejador e quem carrega a skill "executar os passos 1 a 6 em ordem", e SKILL.md:35 manda o executor fazer "só o que o briefing lista" e não rodar o gate (SKILL.md:50 manda rodar). A skill carrega em subagente pela ferramenta Skill, então o executor lê as duas instruções. Regra de "gate 1 vez" em SKILL.md:35 e orquestracao.md:7 colide com "rode o gate de novo" em SKILL.md:50. | A precedência entre a regra geral e a do executor depende de o agente notar SKILL.md:35. | Pôr a distinção por papel na frase de abertura (SKILL.md:8) e unificar "1 vez" com a regra de reexecução após FALHA. |
| Duplication | "prova, não relato": SKILL.md:36 e orquestracao.md:8. "checagem do lote 1 vez": SKILL.md:45, :51, orquestracao.md:7. Elisão: SKILL.md:79, orquestracao.md:6 e :9. "Vale em todos os passos": SKILL.md:8 e :53. | Regras de papéis diferentes escritas em 2 lugares sem leading word única. | Manter 1 dono por regra e apontar para ele; a cópia do briefing (decisão 4) fica. |
| Sprawl | SKILL.md:11, :50-51, :73 são linhas de 600 a 700 caracteres; arquivo de 12 242 bytes carregado em toda tarefa de código. | A contagem de linhas cabe no teto, mas o custo em tokens está concentrado em poucas linhas densas. | Quebrar as linhas densas em sub-itens (ainda abaixo de 100 linhas) e cortar os candidatos a no-op. |
| No-ops | SKILL.md:8 (melhor código, organização limpa), :36, :53 (parêntese), :65, :71, :74. | Reafirmação de padrões do modelo e do host; a skill nova ainda não passou por poda. | Cortar as 6 frases; não tocar nas que o dono mandou preservar (decisão 9). |
| Premature completion | Dispensado: os 6 passos têm "Pronto quando" checável (SKILL.md:13, :20, :30, :36, :47, :51). | n/a | n/a |
| Sediment | Dispensado: skill recém-escrita, referências cruzadas conferem (critério 14). | n/a | n/a |
| Buried steps | Dispensado: os passos vêm primeiro (SKILL.md:10-51) e a referência fica depois (SKILL.md:53-79); orquestracao.md fica atrás de ponteiro. | n/a | n/a |

## Prioritized Actions

### 1. Resolver a precedência planejador versus executor (weak steering)

**Evidence:** SKILL.md:8 ("Execute os passos 1 a 6 em ordem") contra SKILL.md:35 ("faça só o que ele lista, não redelegue e não rode o gate do passo 6") e SKILL.md:50 ("Rode `python3 S/scripts/diff_gate.py`"). Um executor que carregue a skill em subagente lê as 3.

**Fix:** em SKILL.md:8, trocar "Execute os passos 1 a 6 em ordem; o passo 4 diz quem executa cada um;" por "Quem planeja executa os passos 1 a 6 em ordem; quem executa um briefing segue só o passo 4 (2ª regra);". Mantém 79 linhas.

### 2. Unificar a regra de execução do gate (weak steering e duplicação)

**Evidence:** SKILL.md:35 ("quem planeja o roda 1 vez no fecho do lote") e orquestracao.md:7 ("1 execução do `diff_gate.py`") contra SKILL.md:50 ("corrija a sua e rode o gate de novo").

**Fix:** em orquestracao.md:7, escrever "delegue ao nível menor a execução do `diff_gate.py` (repita só depois de corrigir uma `FALHA`)"; em SKILL.md:35, trocar "o roda 1 vez no fecho do lote" por "o roda no fecho do lote".

### 3. Corrigir a promessa que o gate não cumpre (sediment latente)

**Evidence:** orquestracao.md:6 lista "sem teste fora do briefing" entre o que o gate cobra. O gate só emite `REVISE arquivo novo (n)` (diff_gate.py:125-126, lista os 10 primeiros) e não detecta edição em teste existente. Confirmado em repositório temporário.

**Fix:** em orquestracao.md:6, trocar "sem teste fora do briefing" por "teste novo só se o briefing manda (o gate lista arquivo novo como `REVISE`)". Em orquestracao.md:8, trocar "3ª linha de Armadilhas" por "a linha do gate em Armadilhas (`sem leitura:`)", para não quebrar com inserção de item.

### 4. Podar os candidatos a no-op e reduzir a densidade (no-ops e sprawl)

**Evidence:** SKILL.md:8 ("com o melhor código, organização limpa"), :36 (repete orquestracao.md:8), :53 (parêntese repete :8), :65 ("nunca crie doc não pedido", padrão do host), :71 ("sem emoji", padrão do host), :74 ("saudação, hedge, cortesia"). Densidade: SKILL.md:11, :50-51, :73.

**Fix:** apagar "com o melhor código, organização limpa e" em SKILL.md:8; apagar a frase "Pronto quando toda tarefa voltou com prova, não com relato." e trocá-la por "Pronto quando toda tarefa voltou com a cauda literal do comando de prova." (checável); apagar "(vale em todos os passos)" em
:53; trocar "sem seta, emoji nem tabela decorativa" em :71 por "sem seta nem tabela decorativa"; quebrar SKILL.md:51 em "Pronto quando:" e uma linha "Linha de fecho:" (fica em 80 linhas, dentro da meta). Não tocar nas frases preservadas por ordem do dono.

### 5. Reduzir o efeito de railroading do nível padrão sem trocar a decisão do dono

**Evidence:** SKILL.md:8 e :11 impõem os 6 passos e a espera por resposta em toda tarefa de código, inclusive correção de 1 linha.

**Fix:** em SKILL.md:11, acrescentar depois de "e espere a resposta" o limite "(sem contestação a fazer, siga direto)"; a regra "Pronto quando cada contestação tem destino: ... | nenhuma" (SKILL.md:13) já aceita o caso "nenhuma", então a frase só torna o atalho explícito, sem mudar o nível ultra.

## Bonus Patterns

| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | Passo 6 roda o gate e repete até zerar `FALHA` (SKILL.md:50-51); checagem do lote única com `typecheck` ou `lint` (SKILL.md:45); revisão por prova literal (orquestracao.md:8). |
| Output templates | Present | Forma da linha de fecho com 6 campos e separador (SKILL.md:51); molde de resposta `[coisa] [ação] [motivo]. [próximo passo]` (SKILL.md:68); matriz de testes (SKILL.md:38-43); retorno do executor (SKILL.md:35). |
| Procedures over declarations | Present | Escada com ordem e condição de parada (SKILL.md:22-30), alcance com `rg` e destino por ocorrência (SKILL.md:15-20), escalonamento por falhas (orquestracao.md:4). |
| Defaults over menus | Present | Nível `ultra` como padrão com `full` e `lite` em 1 linha (SKILL.md:11-12); runner e fixtures da casa em vez de escolha (SKILL.md:44); 1 degrau por vez (SKILL.md:22). |
| Trace-checkable steering | Present | Prefixos gregáveis `motivo:`, `invariante:`, `custo:`, `contorno:` (SKILL.md:58, gate em diff_gate.py:29); "nomeia o degrau usado" (SKILL.md:30); linha de resumo literal do gate na linha de fecho (SKILL.md:51); "ultra", "escada", "degrau" e "alcance" aparecem em rastro de raciocínio. |

## Grade Scale

| Grade | Range | Meaning |
|-------|-------|---------|
| A | 80-100 | Production-quality, reference skill |
| B | 60-79 | Good skill, minor improvements needed |
| C | 40-59 | Functional but significant gaps |
| D | 20-39 | Needs substantial rework |
| F | 0-19 | Skeleton only, not production-ready |

---

*Generated by [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0, merging the [Anthropic skill quality framework](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) with Matt Pocock's
[writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0) methodology.*

> Pós-avaliação (2026-11-15): as ações priorizadas desta nota foram aplicadas depois dela, exceto o corte das frases preservadas pela decisão 9 do autor; o SKILL.md final tem 80 linhas.
