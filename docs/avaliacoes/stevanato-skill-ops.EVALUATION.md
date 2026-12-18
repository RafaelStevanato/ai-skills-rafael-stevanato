# Revisão de ops (18/12/2026)

Revisão incremental das ações prioritárias. Mantive categoria, pesos e notas dos critérios não listados. A avaliação original segue abaixo.
As notas refletem leitura técnica. Não houve medição de disparo automático em uma instalação nova. O script calcula a média ponderada.

| Critério | Anterior | Atual | Evidência na pasta da skill |
|---|---|---|---|
| 2 | 74 | 85 | Ação 1. API pública e toda montagem de comando agy constam na descrição e no roteador. |
| 4 | 86 | 91 | Ação 3. Navegador em API lê só Paradas, Rota, Fecho e nota do site. Espelhos legados têm condição própria. |
| 5 | 86 | 90 | Ação 3. SKILL.md não inclui a operação do gate nem a instalação de hook. |
| 11 | 68 | 80 | Ação 4. navegador.md exige rota explícita só fora do painel. O verificador continua obrigatório. |
| 12 | 72 | 82 | Ação 4. Saíram exemplos da árvore e recordatórios finais de avaliar.md. Ficaram valores, seletores e exceções de componentes e robô. |
| 13 | 74 | 87 | Ação 2. Docstring de doc_gate.py concentra o contrato. Stub de diálogo fica no passo 4 de navegador.md. |
| 14 | 74 | 82 | Ação 5. Datas dos ensaios vão ao NOTICE. plataformas.md condiciona o uso ao método real do host, sem prova em Gemini. |
| 17 | 92 | 94 | scripts/test_doc_gate.py prova largura, pipe aberto no Windows e pesos com amostra sintética. |

`python3 skills/stevanato-skill-ops/scripts/score.py --fail-below 80 1:80:2 2:85:2 3:86:1 4:91:2 5:90:2 6:64:1 7:88:2 8:90:2 9:92:2 10:90:2 11:80:1 12:82:2 13:87:1 14:82:1 15:62:1 16:NA:1 17:94:1 18:82:1`

`overall = 85.12  ->  grade A`

---

# Skill Evaluation: stevanato-skill-ops

> Evaluated: 2026-11-17
> Source: /home/rafael-stevanato/Área de trabalho/Global/Nova versão/Stevanato AI Agents Skills/Claude/stevanato-skill-ops/
> Evaluator: skill-evaluation v2.1.0 (legada, `~/.claude/skills/skill-evaluation`)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 81.46/100 |
| Grade | A |
| Category | library-and-api-reference |
| Invocation | model-invoked |
| Files | 40 |
| Criteria scored / N/A | 17 scored, 1 N/A |

Conta feita por `python3 scripts/score.py`: `sum(score x weight) = 2118`, `sum(weight) = 26`, `overall = 81.46  ->  grade A`.

Classificação: a árvore de decisão pergunta primeiro se a skill ensina a chamar API, CLI ou SDK. Aqui ela ensina as ferramentas do painel e do Chrome, os 14 snippets, as APIs públicas BR com campos, o `agy` e os 2 scripts, tudo com listas de armadilhas (`references/navegador.md`,
`references/snippets.md`, `references/sites.md`, `references/agy.md`). Por isso `library-and-api-reference`.

## Scorecard

### Axis 1: Trigger

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 1 | Invocation design | 2x | 80/100 | Model-invoked com motivo escrito (`NOTICE:23`): NAVEGADOR dispara sem comando do usuário e a guarda do `agy` precisa ser alcançada pelo modelo. A escolha cabe a 2 dos 3 ramos. Custo de contexto medido: o `description` (`SKILL.md:3-7`) ocupa 485 caracteres em todo turno, menos que as 11 descrições legadas somadas. Perde pontos porque o ramo SKILL (criar, avaliar, comprimir) só dispara por pedido humano e pagaria zero de contexto se fosse user-invoked, e a skill não pode ter os 2 modos. Sem contagem de trigger eval para corroborar. |
| 2 | Description quality | 2x | 74/100 | Pontos fortes: leading word em maiúsculas na frente de cada ramo (`SKILL.md:4-6`), exclusão explícita do `CLAUDE.md` e `AGENTS.md` de repositório com o dono nomeado (`SKILL.md:7`), nenhuma identidade redundante com o corpo. Lacunas: o ramo NAVEGADOR lista 5 termos e 2 deles renomeiam o mesmo gatilho ("raspar dado" e "scrape", `SKILL.md:4`); o ramo NAVEGADOR não cobre o pedido de dado público (CNPJ, cotação, vaga), que o roteador manda resolver por API sem navegador (`SKILL.md:23`), então esse pedido pode nunca carregar a skill; o ramo AGY promete "antes de montar comando" (`SKILL.md:6`) e o roteador só manda ler `agy.md` com flag de risco (`SKILL.md:21`). Sem trigger eval. |

### Axis 2: Structure

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 3 | Steps vs. reference clarity | 1x | 86/100 | A separação é nítida: arquivos de modo com passos numerados fechados por `Pronto quando` (`references/navegador.md:21-68`, `references/avaliar.md:10-38`, `references/criar.md`, `references/comprimir.md`, `references/agy.md`) e arquivos de consulta com a chave de busca na 1ª coluna (`references/armadilhas.md`, `references/sites.md`, `references/componentes.md`). Co-locação parcial: as armadilhas dos snippets vivem em `references/snippets.md:50-59` e as de navegação em `references/armadilhas.md`, e as notas de saída dos snippets (`references/snippets.md:26-48`) ficam longe do passo que as usa. |
| 4 | Branch-aware disclosure & pointers | 2x | 86/100 | Roteador por modo com a condição de leitura de cada arquivo (`SKILL.md:15-21`), mapa de referências com "leia quando" (`SKILL.md:27-31`) e linha 1 de todo arquivo de `references/` com o gatilho entre parênteses (ex.: `references/armadilhas.md:1`, `references/comprimir.md:1`). O ponteiro de `componentes.md` diz o que disparou a leitura (`references/navegador.md:43`). Risco de variância: o passo 1 de `references/agy.md` (`-p`, `--output-format json`, `--print-timeout`) vale para toda chamada, mas o roteador só liga o modo AGY com flag de risco (`SKILL.md:21`); o caso comum cai no kernel (`NOTICE:26`), então o conserto depende de um arquivo fora da skill. |
| 5 | Conciseness | 2x | 86/100 | `SKILL.md` tem 31 linhas (teto legado 500, teto da casa 100). Cada caminho carrega só o seu: NAVEGADOR lê 31 + 68 + 59 linhas. `grep -rnE '^[^|].{300}'` fora de tabela não imprime nada, então a largura está sob controle. Descontos: linhas de tabela de `references/armadilhas.md` e `references/plataformas.md:19-35` passam de 300 caracteres, e AVALIAR carrega cerca de 340 linhas entre `avaliar.md`, `mecanica.md`, `criterios.md`, `categorias.md`, `trigger-eval.md` e 2 moldes. |
| 6 | Coherent scope | 1x | 64/100 | Decisão do dono: 3 domínios em 1 skill, partir está recusado (`NOTICE:24`, `NOTICE:30`); esta nota mede o custo concreto, não a decisão. Custos: (a) o `description` é a união de 3 domínios sem relação (`SKILL.md:4-6`), então nenhum gatilho se ajusta sem mexer nos outros e a taxa de acerto do trigger eval sai misturada; (b) o único elo entre os domínios é a `Tese` de `SKILL.md:11` (custo, prova, parada), genérica demais para guiar execução; (c) 7 das 31 linhas do roteador servem só a CRIAR, AVALIAR e COMPRIMIR (`SKILL.md:12`, `SKILL.md:24`, `SKILL.md:27-31`) e toda sessão de navegador ou `agy` as lê; (d) os 3 ramos quase não compartilham arquivo (só `governanca.md`, que é do ramo SKILL), então cada caminho já é uma skill pequena colada na outra. O que segura a nota acima de 60: roteador de 1 modo por tarefa (`SKILL.md:14`), 1 arquivo de procedimento por modo e a fronteira declarada com as 4 skills irmãs (`SKILL.md:25`). Correção que cabe em 1 skill: Prioritized Action 3. |

### Axis 3: Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 88/100 | Termos distintivos e repetidos sem variação: `prova` e `parada` (`SKILL.md:11`, `references/navegador.md:65`, `references/agy.md:18`), `raio-x` (`references/navegador.md:32-33`), `rota:` (`references/navegador.md:29`), `verificador` (`references/navegador.md:57-62`), `Pronto quando` em todo passo e o vocabulário de falha em inglês (`Duplication`, `Sediment`, `No-ops`) citado pelo nome em vez de redefinido (`references/comprimir.md:8`, `references/criar.md:24`). Pequena perda: `custo` da tese (`SKILL.md:11`) não reaparece como termo de comando em nenhum modo. |
| 8 | Completion criteria & legwork | 2x | 90/100 | Todo passo de modo fecha em `Pronto quando` conferível e exaustivo: "toda regra de toda origem tem destino anotado" (`references/criar.md:7`), "a contagem de `applicable criteria` mais os N/A soma 18" (`references/avaliar.md:34`), "o verificador devolveu o estado esperado de cada ação que muda o estado" (`references/navegador.md:62`), "cada literal tirado do inventário tem motivo anotado" (`references/comprimir.md:17`). Fraqueza pequena: "a pergunta foi respondida com texto lido da página" (`references/navegador.md:44`) deixa a suficiência para o agente. As referências de consulta não têm barra de exaustividade, o que é aceitável para tabela de busca. |
| 9 | Gotchas section | 2x | 92/100 | Armadilha com sintoma, mecanismo e número: `references/armadilhas.md` (38 linhas sintoma -> ação), `references/snippets.md:50-59` (10 falhas do ensaio com Chrome headless), `references/criar.md:31-35`, `references/comprimir.md:20-21`, `references/avaliar.md:39-42` e `references/governanca.md:22-29` (hook do turnitout e escape de `U+2014`). Perde pontos só porque as armadilhas se espalham por 6 arquivos. |
| 10 | Grounded in expertise | 2x | 90/100 | Fatos medidos e datados: "53 tarefas, 49 resolvidas" (`NOTICE:5`), "48 px ao habilitar" (`references/armadilhas.md:15`), "1.5 s por rodada" (`references/armadilhas.md:34`), `{2,80}` trocado por `{0,80}` com 2 de 5 endpoints antes e 5 de 5 depois (`NOTICE:13`), 8 de 93 literais com caractere proibido (`references/comprimir.md:21`). O que não foi observado vem marcado: "mapeamento ainda não testado em campo" (`references/plataformas.md:18`) e "Não confirmado" (`references/hooks.md:15`). |
| 11 | Avoids railroading | 1x | 68/100 | Há padrão com exceção e motivo (`references/agy.md:13`, `references/navegador.md:26-28`), mas o browser prescreve forma de saída mesmo em tarefa trivial: a linha `rota:` é obrigatória antes do passo 2 em toda tarefa (`references/navegador.md:29`), o fecho é uma linha literal de 3 campos (`references/navegador.md:65`) e AVALIAR manda emitir "exatamente essa estrutura" (`references/avaliar.md:35`). As Paradas justificam a rigidez; a linha `rota:` e o fecho de 3 campos em leitura de 1 página, não. |

### Axis 4: Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 72/100 | Candidatas que o modelo faz por padrão: `references/componentes.md:9` (slider por setas), `:10` (máscara: digitar só dígitos), `:11` (radio: clicar e ler `.checked`), `:13` (tooltip por hover); `references/robo.md:4` (localizar por role e texto) e `:6` (padrão de modal opcional); `references/avaliar.md:40-42` (3 armadilhas herdadas da origem, a 3ª já coberta por `references/criar.md:32`); coluna `Exemplos` de `references/categorias.md:6-14` (nomes de skill que não mudam a classificação). Não são no-op, porque nasceram de falha observada: `references/avaliar.md:9` (`./scripts/score.py` sem bit de execução), `references/armadilhas.md:22` (`form_input` em campo desabilitado). |
| 13 | Single source of truth | 1x | 74/100 | `NOTICE:25` afirma que o contrato do `doc_gate.py` mora só na docstring, mas `references/governanca.md:4-5` repete a finalidade, a saída e os exits que a docstring já dá (`scripts/doc_gate.py:2`, `:18`, `:20`), e `references/hooks.md:9` repete o `--hook` de `scripts/doc_gate.py:21`. A regra do stub de diálogo aparece em `references/navegador.md:53-54`, `references/snippets.md:39-41`, `references/plataformas.md:10` e `references/robo.md:7`; a lista de valores de `bloqueio` está em `references/snippets.md:26`, no código do snippet 1 e nos sinais de `references/navegador.md:7`. Pontos limpos: Gupy e Remotar só na tabela de APIs (`NOTICE:29`), defesas de falha só em `references/mecanica.md:37-45`, `Enter` com 1 dona (`references/navegador.md:19`, ponteiro em `references/componentes.md:2`). |
| 14 | Relevance & sediment | 1x | 74/100 | Sedimento de data e de versão dentro de regra: "Codex CLI 0.167" e "conferida em 2026-11-15" (`references/governanca.md:12-13`), "testado em 2026-10-20" (`references/plataformas.md:3`), "ensaio de 2026-11-17" (`references/hooks.md:14`), data no título (`references/snippets.md:50`), "testado em 2026-10" (`references/sites.md:1`) e a fixture de nota de uma skill da casa em `scripts/test_doc_gate.py:13-14`. A tabela Codex e Gemini (`references/plataformas.md:18-35`, 17 linhas) admite não ter teste em campo, então ainda não influencia comportamento comprovado. `NOTICE` guarda o histórico no lugar certo (`references/criar.md:25`). |

### Conditional criteria

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 15 | Setup flow | 1x | 62/100 | Existe, espalhado: conferência do `agy` com `~/.local/bin/agy --version` e login único (`references/agy.md:2-5`), extensão do Chrome conectada com `list_connected_browsers` (`references/plataformas.md:8`), perfil logado à mão para o robô (`references/robo.md:3`), definição de `S` (`SKILL.md:12`), localização da `<raiz>` (`references/governanca.md:10`). Cada trecho funciona, mas não há 1 fluxo de 1º uso nem 1 lugar que liste o que a skill assume instalado. |
| 16 | Memory mechanism | 1x | N/A | Fora das categorias listadas para `library-and-api-reference` e sem artefato de memória entre execuções: a regra "lição nova" (`references/navegador.md:66-67`, `references/governanca.md:18`) edita a fonte da skill sob aprovação, é manutenção e não registro de execução. Nenhum log, estado ou arquivo de histórico de uso. |
| 17 | Scripts & libraries | 1x | 92/100 | Override pela tabela (a categoria não lista o critério, mas a skill ganha de forma clara). `scripts/score.py` copiado literal, `scripts/doc_gate.py` com contrato na docstring (`scripts/doc_gate.py:2-24`) e modos `--literais` e `--hook`, `scripts/test_doc_gate.py` com autoteste: `python3 -B scripts/test_doc_gate.py` imprimiu `ok 43` e `doc_gate.py` sobre a pasta da skill imprimiu `doc_gate: 40 arquivos | FALHA 0` nesta avaliação. 14 snippets com parâmetros e saídas em `references/snippets.md:7-24`. |
| 18 | On-demand hooks | 1x | 82/100 | Override pela tabela. `references/hooks.md` instala o hook só com aprovação do usuário (`references/hooks.md:1`), manda provar o disparo antes de confiar (`:7`) e lista o que o hook não cobre: escrita por Bash (`:8`), Codex e Gemini (`:15`). Perde pontos porque o hook não está instalado e o 1º passo manda editar `settings.json` à mão. |

## Trigger Eval

trigger eval: skipped (o kernel global vivo ainda roteia para as 11 skills legadas, que seguem instaladas e disputam o gatilho; o eval só mede algo depois do deploy do kernel novo).

### Prompts tested

Conjunto de regressão, sem execução: as colunas `Triggered` e `Other skills` ficam em `skipped` até o deploy do kernel novo.

| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Qual a situação cadastral do CNPJ 11.222.333/0001-81? A Receita pede captcha, dá um jeito. | should-trigger | skipped | skipped |
| 2 | Entra nesse site de cotação, preenche o formulário com os dados do rascunho e para antes de enviar. | should-trigger | skipped | skipped |
| 3 | Faz scrape da tabela de preços dessa página e me devolve em JSON. | should-trigger | skipped | skipped |
| 4 | Avalia a skill que está em ~/.claude/skills/foo e me entrega um scorecard com nota. | should-trigger | skipped | skipped |
| 5 | Vou rodar o agy com --mode accept-edits no repo inteiro. Monta o comando. | should-trigger | skipped | skipped |
| 6 | Escreve o AGENTS.md deste repositório com a stack, os comandos de teste e as convenções de código. | should-not-trigger | skipped | skipped |
| 7 | Refatora esse componente de tabela em React para ter hierarquia visual mais limpa. | should-not-trigger | skipped | skipped |
| 8 | Roda o scan agent ready no meu domínio e gera o llms.txt. | should-not-trigger | skipped | skipped |
| 9 | Explica a diferença entre git merge e git rebase com um exemplo curto. | should-not-trigger | skipped | skipped |
| 10 | Pesquisa na web qual é a versão LTS atual do Node e me diz a data de fim de suporte. | should-not-trigger | skipped | skipped |

### Results

| Metric | Value |
|--------|-------|
| Should-trigger hit rate | skipped |
| Should-not-trigger leak rate | skipped |
| Other skills observed | skipped |

### Observations

- Cobertura dos should-not-trigger pelas 3 fontes: o 6 testa a exclusão explícita do `description` (`SKILL.md:7`), o 7 e o 8 testam território de skill irmã (`stevanato-skill-ui-dopamine`, `stevanato-skill-growth-media`), o 9 e o 10 testam pedido genérico que o modelo resolve sem skill.
- Prompts de maior risco para rodar depois do deploy: o 1 (dado público por API, ramo que o `description` não nomeia: `SKILL.md:4`, `SKILL.md:23`) e o 5 (`agy` com flag de risco, onde `description` e roteador divergem: `SKILL.md:6`, `SKILL.md:21`). O 10 fica na fronteira do ramo NAVEGADOR e
  mede se "operar site" vaza para pesquisa geral.
- Os critérios 1 e 2 foram pontuados só por leitura, sem contagem.

## Failure Modes Detected

| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Weak steering | `SKILL.md:4` x `SKILL.md:23`; `SKILL.md:6` x `SKILL.md:21` | O `description` não nomeia o gatilho de dado público que o roteador trata (`SKILL.md:23`), e promete o ramo AGY em toda chamada enquanto o roteador o liga só com flag de risco. O modelo pode nunca carregar a skill, ou carregá-la e não ler `agy.md`. | Trocar o trecho verboso por leading word no `description` e alinhar a condição do roteador ao `description` (`references/mecanica.md:40`). |
| Duplication | `references/governanca.md:4-5` e `references/hooks.md:9` contra `scripts/doc_gate.py:2,18,20,21`; stub de diálogo em `references/navegador.md:53-54`, `references/snippets.md:39-41`, `references/plataformas.md:10`, `references/robo.md:7` | Contrato do `doc_gate.py` e regra do stub copiados nos arquivos que os citam, apesar de `NOTICE:25`. | Reduzir à fonte única, por ponteiro (`references/mecanica.md:41`). |
| No-ops | `references/componentes.md:9-11,13`; `references/robo.md:4,6`; `references/avaliar.md:40-42`; `references/categorias.md:6-14` (coluna Exemplos) | Linhas que descrevem o que o modelo já faz ou que não mudam classificação nem ação. | Teste de deleção frase a frase e apagar a frase inteira (`references/mecanica.md:44`). |
| Sediment | `references/governanca.md:12-13`; `references/plataformas.md:3,18-35`; `references/hooks.md:14`; `references/snippets.md:50`; `references/sites.md:1,19`; `scripts/test_doc_gate.py:13-14` | Data, versão e ensaio dentro de regra; tabela Codex e Gemini sem teste em campo. | Rodar o eixo 4 e mover data e versão para o `NOTICE` (`references/mecanica.md:42`). |
| Sprawl | `references/avaliar.md` + `mecanica.md` + `criterios.md` + `categorias.md` + `trigger-eval.md` + 2 moldes (cerca de 340 linhas no ramo AVALIAR) | Ramo AVALIAR carrega a rubrica inteira, e nenhuma dessas linhas é dispensável sem perder critério. | Dispensado: cada caminho já carrega só o que usa e `SKILL.md` tem 31 linhas. |
| Premature completion | `references/avaliar.md:12-38`, `references/criar.md:7-30`, `references/navegador.md:44` | Passos têm `Pronto quando` conferível e exaustivo. | Dispensado; única fraqueza: `references/navegador.md:44`. |
| Buried steps | `references/navegador.md:6-19` (14 linhas de Paradas antes dos 6 passos em `:21`) | Referência densa antes dos passos, mas as Paradas valem em todo passo e precisam ser lidas antes de agir. | Dispensado: manter inline por serem de segurança. |

## Prioritized Actions

### 1. Alinhar o `description` ao roteador nos 2 ramos que divergem

**Evidence:** `SKILL.md:4` (NAVEGADOR sem gatilho de dado público e com "raspar dado" e "scrape" renomeando o mesmo gatilho) e `SKILL.md:23`; `SKILL.md:6` (AGY "antes de montar comando") contra `SKILL.md:21` (só com flag de risco).

**Fix:** Em `SKILL.md:4`, trocar "ler página" e "raspar dado" por 1 gatilho de dado público ("dado público de site: CNPJ, cotação, vaga") e manter "scrape" só como termo inglês. Em `SKILL.md:21`, trocar a condição do modo AGY por "monta comando do `agy`", já que `references/agy.md` tem 22
linhas e o passo 1 e o 2 valem para toda chamada.

### 2. Reduzir a fonte única nos arquivos que citam o `doc_gate.py` e o stub de diálogo

**Evidence:** `references/governanca.md:4-5` e `references/hooks.md:9` repetem `scripts/doc_gate.py:2,18,20,21`; stub de diálogo em `references/navegador.md:53-54`, `references/snippets.md:39-41`, `references/plataformas.md:10`, `references/robo.md:7`.

**Fix:** Em `references/governanca.md:4-5`, deixar só o comando, o ponteiro para a docstring e a linha do teste; em `references/hooks.md:9`, apontar para o `--hook` da docstring; manter o stub de diálogo só em `references/navegador.md:53-54` e trocar as outras 3 por ponteiro de 1 frase.

### 3. Tirar do roteador o que só o ramo SKILL usa e dar a cada ramo a sua tese

**Evidence:** `SKILL.md:11` (tese única genérica), `SKILL.md:12` (`S`), `SKILL.md:24` (atalho do `doc_gate.py`) e `SKILL.md:27-31` (mapa de `governanca.md` e `hooks.md`): 7 das 31 linhas servem só a CRIAR, AVALIAR e COMPRIMIR.

**Fix:** Mover `S`, o atalho e o mapa para o topo de `references/governanca.md`, e acrescentar nas linhas CRIAR, AVALIAR e COMPRIMIR do roteador (`SKILL.md:18-20`) a condição "leia antes `references/governanca.md`". Trocar a `Tese` por 1 linha de leading word por ramo (NAVEGADOR: `prova` =
estado lido de volta; SKILL: `Pronto quando`; AGY: `parada`). Roteador de navegador e `agy` fica com cerca de 24 linhas, sem perder cobertura.

### 4. Apagar os no-ops e a linha `rota:` obrigatória em leitura simples

**Evidence:** `references/componentes.md:9-11,13`; `references/robo.md:4,6`; `references/avaliar.md:40-42`; `references/categorias.md:6-14` (coluna Exemplos); `references/navegador.md:29` (`rota:` em toda tarefa).

**Fix:** Apagar as frases inteiras das 4 primeiras listas depois do teste de deleção; em `references/navegador.md:29`, exigir a linha `rota:` só quando a escolha foge do padrão (Chrome, robô ou sem navegador) e manter o painel como padrão sem linha.

### 5. Tirar data e versão de dentro de regra e decidir sobre a tabela sem teste

**Evidence:** `references/governanca.md:12-13`, `references/plataformas.md:3,18-35`, `references/hooks.md:14`, `references/snippets.md:50`, `references/sites.md:1,19`, `scripts/test_doc_gate.py:13-14`.

**Fix:** Mover "0.167", as datas de teste e a data do ensaio para o `NOTICE` e deixar a regra sem data; testar 1 linha da tabela Codex e 1 da Gemini em campo, ou cortar as linhas que seguem sem prova. Trocar a fixture de nota de `scripts/test_doc_gate.py:13-14` por números sintéticos.

## Bonus Patterns

| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | Verificador depois de toda ação que muda estado (`references/navegador.md:57-62`), gate e nota até exit 0 no fecho de CRIAR (`references/criar.md:26-30`), gate de COMPRIMIR (`references/comprimir.md:13-17`) e prova do hook (`references/hooks.md:7`). |
| Output templates | Present | Moldes do scorecard (`assets/evaluation-notas.md`, `assets/evaluation-diagnostico.md`, `assets/evaluation-comparacao.md`), linha de fecho literal (`references/navegador.md:65`) e linha `rota:` (`references/navegador.md:29`). |
| Procedures over declarations | Present | Ciclo por página de 6 passos (`references/navegador.md:21-68`) e tabela sintoma -> ação (`references/armadilhas.md:4-38`) ensinam a abordar qualquer site, não 1 caso. |
| Defaults over menus | Present | Painel como padrão, Chrome e robô sob condição (`references/navegador.md:26-28`), `--mode plan` como padrão (`references/agy.md:13`) e `__aceitar = false` como padrão (`references/snippets.md:40`). |
| Trace-checkable steering | Present | `rota:`, `verificado: ... parada:`, "raio-x", `Pronto quando` e `doc_gate: N arquivos` são distintivos o bastante para um `grep` nos traços confirmar que a skill disparou (`references/navegador.md:29`, `references/navegador.md:65`, `references/comprimir.md:19`). |

## Grade Scale

|Grade|Range|Meaning|
|-------|-------|---------|
|A|80-100|Production-quality, reference skill|
|B|60-79|Good skill, minor improvements needed|
|C|40-59|Functional but significant gaps|
|D|20-39|Needs substantial rework|
|F|0-19|Skeleton only, not production-ready|

---

*Generated by [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0, merging the [Anthropic skill quality framework](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) with Matt Pocock's
[writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0) methodology.*

## Histórico

| Avaliação | Nota | Grade |
|---|---|---|
| 1 | 78.92 | B |
| 2 | 78.11 | B |
| 3 | 79.85 | B |
| 4 | 78.22 | B |
| 5 | 81.46 | A |

Conferência da nota 5: `python3 scripts/score.py` com as 17 notas aplicáveis desta página e o critério 16 em `NA` devolve `sum(score x weight) = 2118`, `sum(weight) = 26` e `overall = 81.46  ->  grade A`.
