# Revisão de growth-media (18/12/2026)

Revisão incremental das ações prioritárias. Mantive categoria, pesos e notas dos critérios não listados. A avaliação original segue abaixo.
As notas refletem leitura técnica. Não houve medição de disparo automático em uma instalação nova. O script calcula a média ponderada.

| Critério | Anterior | Atual | Evidência na pasta da skill |
|---|---|---|---|
| 2 | 72 | 85 | Ação 1. SKILL.md separa descoberta, SEO, Substack e motion-ad. Remove a enumeração dos 25 checks. |
| 4 | 85 | 91 | Ação 1. O teste de vídeo só entra em references/video.md, Preflight. IMPLEMENT aponta a política de bots. |
| 5 | 78 | 88 | Ação 1. O roteador não carrega o procedimento de vídeo ou o mapa de implementações. |
| 11 | 70 | 78 | Ação 5. references/geo.md mantém Full GEO Audit como padrão e permite recorte. |
| 12 | 72 | 83 | Ação 3. scan.py relê o relatório de --dir. references/scan.md separa validação manual sem diretório. |
| 13 | 74 | 84 | Ação 4. A prova de newsletter referencia os passos. O guia define o limiar de site grande. |
| 14 | 70 | 84 | Ação 2. guia-mcp-agentes.md distingue o molde do scanner do suporte disponível. video.md consulta a revisão do lock. |
| 17 | 90 | 93 | scripts/test_scan.py prova a consulta conjunta de checks e diagnósticos JSON-LD. A API pública continua externa. |

`python3 skills/stevanato-skill-ops/scripts/score.py --fail-below 80 1:80:2 2:85:2 3:85:1 4:91:2 5:88:2 6:62:1 7:86:2 8:92:2 9:90:2 10:88:2 11:78:1 12:83:2 13:84:1 14:84:1 15:85:1 16:68:1 17:93:1 18:NA:1`

`overall = 84.81  ->  grade A`

---

# Skill Evaluation - stevanato-skill-growth-media

> Evaluated: 2026-11-17
> Source: /home/rafael-stevanato/Área de trabalho/Global/Nova versão/Stevanato AI Agents Skills/Claude/stevanato-skill-growth-media/
> Evaluator: skill-evaluation v2.1.0
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 80.38/100 |
| Grade | A |
| Category | data-fetching-and-analysis |
| Invocation | model-invoked |
| Files | 37 |
| Criteria scored / N/A | 17 scored, 1 N/A |

Categoria: a ação primária é auditar (scan de domínio, taxa de citação por LLM, scan de vídeo e de post com contagem por comando). A skill também gera arquivo e vídeo, mas o gatilho de uso é "audita, cria ou corrige", e o dado medido vem de fonte externa (scanner, LLMs, página de destino). A
árvore de classificação não tem ramo "growth"; o ramo 3 é o mais próximo.

Auto-teste rodado na leitura: `python3 -B scripts/test_scan.py` imprimiu `ok 49` e `python3 -B scripts/test_video.py` imprimiu `ok 41`, ambos com exit 0.

## Scorecard

### Axis 1 - Trigger

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 1 | Invocation design | 2x | 80/100 | Model-invoked sem `disable-model-invocation` (SKILL.md:1-6). A escolha é certa: o kernel e as skills irmãs precisam alcançar a skill sozinhos (SKILL.md:26 roteia para as irmãs). Custo de contexto: a descrição tem 723 caracteres por turno (SKILL.md:4), alto para 1 skill, mas menor que o de 3 skills separadas. Sem eval de gatilho, a nota não tem medida de vazamento. |
| 2 | Description quality | 2x | 72/100 | Palavra de entrada forte ("Descoberta por agentes e LLMs em site público") e fronteira negativa explícita no fim (SKILL.md:4: UI de app, anúncio estático, vídeo longo, locução). Perde nota por 2 motivos: a metade inicial lista nomes de arquivo e checks (`x402`, WebMCP, OAuth, Content Signals, MCP Server Card) que pertencem ao IMPLEMENT e empurram os ramos Substack e vídeo para o fim da frase; e o ramo vídeo repete o mesmo gatilho em sinônimos ("vídeo promocional, anúncio animado", "corte 9:16 ou 1:1, master 2x, re-render"). Separador ` | ` entre ramos funciona, mas a frase única de ~720 caracteres é difícil de varrer. |

### Axis 2 - Structure

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 3 | Steps vs. reference clarity | 1x | 85/100 | SKILL.md é roteador mais referência (tabela em SKILL.md:15-21) e cada arquivo de modo é de passos numerados com `Pronto quando` (ex.: references/video.md:12-79). A fronteira entre passo e referência é nítida e a regra, a armadilha e o critério de cada check ficam no mesmo bloco (references/guia-bots.md:3-4). Desconto leve: SKILL.md:29-31 mistura lista de scripts e self-check no mesmo bloco. |
| 4 | Branch-aware disclosure & pointers | 2x | 85/100 | Roteador de 5 ramos com "leia o arquivo do modo antes de agir" (SKILL.md:14) e tabela de ponteiros com a condição de leitura (SKILL.md:33-38). Cada guia abre com a condição de uso (ex.: references/guia-bots.md:1). Ponteiros fortes e checáveis (ex.: references/video.md:57 "antes da 1ª edição de `index.html`, leia `assets/template-config.md`"). Desconto: SKILL.md:24 e SKILL.md:25 carregam regra que só IMPLEMENT e GEO usam, em todos os 5 ramos, quando poderiam morar atrás de ponteiro. |
| 5 | Conciseness | 2x | 78/100 | SKILL.md tem 38 linhas e 5,5 KB, bem abaixo do teto de 500. Pesa a densidade: linhas de 400 a 700 caracteres com `|` e `->` (SKILL.md:4, 12, 25, 26, 31), difíceis de ler de uma vez. Os modos são longos (references/video.md tem 94 linhas e 14,5 KB, geo.md 54, scan.md 59), mas só o ramo ativo é lido. Cada linha cobre um fato de campo, não um conselho solto. |
| 6 | Coherent scope | 1x | 62/100 | Ver "Critério 6" abaixo. A skill cobre 3 domínios sem elo de execução (descoberta e SEO técnico por agente, Substack, vídeo motion-ad). O roteador isola cada modo e a seção de fronteiras (SKILL.md:26) compõe com as irmãs, então o custo é de carga compartilhada, não de confusão de método. |

#### Critério 6 (a fusão é decisão do dono do plano, tratada como dado)

Fato dado: a skill é 1 de 5 que substituem 11 legadas, e o plano rejeitou separar os ramos. Avaliei a skill como ela é, sem exigir a separação.

Custo concreto medido na pasta:
1. A descrição de 723 caracteres (SKILL.md:4) carrega nome de check do IMPLEMENT em todo turno de qualquer sessão, mesmo quando a tarefa é um post de Substack; os ramos Substack e vídeo ficam na metade final da frase.
2. Cerca de 1,3 KB dos 5,5 KB de SKILL.md serve a um ramo só: SKILL.md:24 e SKILL.md:25 (política de crawler e definição de site grande: IMPLEMENT e GEO) e SKILL.md:31 (self-check que roda `test_video.py` mesmo quando a tarefa é de `scan.py`; o `AVISO` do vídeo diz que o VIDEO não roda no
   ambiente, informação inútil para os outros 4 modos).
3. Licença mista na mesma pasta: Apache-2.0 e CC-BY-NC-4.0 "por arquivo" (SKILL.md:5), mapa em NOTICE (29 linhas, 9,5 KB) e aviso de uso comercial na entrega do vídeo (references/video.md:5). O ramo Substack e o ramo scan herdam esse risco de licença sem usar o material do vídeo.
4. `scripts/` mistura Python sem dependência (`scan.py`) e Node com `npm install` (`render.cjs`, `package.json`): quem só faz SCAN abre uma pasta em que metade do conteúdo exige Chrome e gsap.

Correção que cabe dentro de 1 skill (nenhuma exige separar):
- Mover SKILL.md:24 para o início de `references/implement.md` e de `references/geo.md` (os 2 ramos que mexem no `robots.txt`; a regra já mora em `references/guia-bots.md:4-5`). Mover SKILL.md:25 para `references/conteudo-agentes.md` (já define site grande na linha 2).
- Dividir SKILL.md:31: `test_scan.py` fica no roteador (vale para SCAN, IMPLEMENT e GEO) e `test_video.py` vai para o passo 0 de `references/video.md`.
- Encolher a descrição: trocar a lista de nomes de check por "arquivo ou check de descoberta nomeado" e subir Substack e vídeo para a mesma altura, 1 gatilho por ramo.

Com isso a nota do critério 6 sobe para a faixa de 75 a 80: o escopo continua amplo por decisão do dono, mas a carga compartilhada some.

### Axis 3 - Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 86/100 | "Lastro", "Prova", "Pronto quando", "Trava factual", "não verificado: <motivo>" e "Armadilha" repetem em SKILL.md e nos 5 modos (SKILL.md:9-12; references/geo.md:54; references/newsletter.md:47). Cada um é distintivo e dá para grepar no raciocínio do agente. Desconto: "Lastro" também vira prosa comum em "sem lastro" (SKILL.md:9) e perde um pouco da distinção. |
| 8 | Completion criteria & legwork | 2x | 92/100 | Todo passo fecha em `Pronto quando` checável: contagens por comando (references/video.md:61 `grep -cE ... imprime 4`; references/video.md:76 `ffprobe` imprime `1080,1350,450`), igualdade de contagem (references/scan.md:59) e exaustividade ("cada título, cada Block Quote e Pull Quote", references/newsletter.md:14). Desconto: "a lista não é listicle só de autopromoção" (references/geo.md:29) é subjetivo. |
| 9 | Gotchas section | 2x | 90/100 | Armadilhas de campo em cada modo, com a origem do fato: meta description contada de cabeça saiu com 137 e 148 caracteres (references/newsletter.md:42), `$2` expandido pelo shell (references/newsletter.md:43), `.avif` que o Pillow não abre (references/video.md:89), `pass` que aceita forma frouxa (SKILL.md:12; references/implement.md:19; references/geo.md:45). Desconto: as armadilhas ficam em seções de nomes diferentes (`Armadilhas`, `Armadilha (vista...)` inline) e não há seção própria em implement.md nem em scan.md. |
| 10 | Grounded in expertise | 2x | 88/100 | Falhas observadas e fatos medidos aparecem com marca de origem: revisão de browser 1243 contra 1248 (references/video.md:22), render de 450 frames em 1m24s (NOTICE), `mcpServerCard` aceito em 3 caminhos pelo scanner (references/implement.md:19). Parte do conteúdo é herdada de fonte alheia, sem teste próprio: dicas de Substack (poll só para pago, references/newsletter.md:44), 31% menos tokens e 66% mais rápido da Cloudflare (references/conteudo-agentes.md:2). A skill marca a procedência, o que segura a nota. |
| 11 | Avoids railroading | 1x | 70/100 | Tem padrão com alternativa breve (`--agent` só sob pedido, references/scan.md:10; ramos do preflight, references/video.md:20-23). Mas é prescritiva em volume: faixa de caracteres fixa para título, slug e meta (references/newsletter.md:17-19), ordem fixa de implementação dos checks (references/implement.md:6), menu de 7 ações no GEO (references/geo.md:3-12, com padrão na ação 1), e `Pronto quando` com comandos exatos. O railroading é deliberado para entrega reproduzível, mas o menu do GEO é o ponto mais fraco. |

### Axis 4 - Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 72/100 | Candidatos por frase: references/scan.md:32-38 (tabela Status: as linhas `pass` e `fail` repetem ícone e ação óbvia, e o relatório do script já imprime o ícone); references/video.md:85 (lista de flags com valores padrão, que o `--help` e o código mostram); references/newsletter.md:10-11 (hierarquia de Heading e diferença entre Block Quote e Pull Quote: o modelo sabe); references/scan.md:4-5 (a frase "use só domínio que o usuário deu" aparece de novo como `Pronto quando`); SKILL.md:31, última frase ("O `-B` impede `__pycache__`", o motivo já está no flag). Apesar disso, a maior parte das linhas muda comportamento (limites, caminhos, ordem, armadilhas). |
| 13 | Single source of truth | 1x | 74/100 | Boa disciplina por ponteiro: a Regra Crawler de IA mora em references/guia-bots.md:4-5 e os outros arquivos só apontam (SKILL.md:24; references/geo.md:46; references/conteudo-agentes.md:13). Duplicações restantes: blocos `Prova` repetem os `Pronto quando` (references/newsletter.md:47-50; references/geo.md:54; references/video.md:6); as armadilhas de vídeo repetem receitas dos passos (references/video.md:87 repete a receita "Cortar um beat" de assets/template-receitas.md; references/video.md:90 repete o orçamento da linha 54); site grande é definido em SKILL.md:25 e redefinido de outra forma em references/geo.md:37. |
| 14 | Relevance & sediment | 1x | 70/100 | Sedimento a limpar: nota de conflito aberto sem decisão (references/guia-mcp-agentes.md:17, em 3 linhas); armadilha de `zsh` (references/video.md:92) quando o shell do dono é bash; anedota datada sobre bloqueio da Perplexity (references/geo.md:46); números de revisão de browser fixos (references/video.md:22); lista de clientes que enviam `Accept: text/markdown` "de 2026" (references/conteudo-agentes.md:9). Essas linhas envelhecem sem aviso. Não achei camada morta nem instrução contraditória fora delas, e a skill é recente. |

### Conditional criteria

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 15 | Setup flow | 1x | 85/100 | O VIDEO traz preflight com checagem e 3 ramos de browser (references/video.md:12-24), e o "sim" do usuário antes de `npm install`. O SCAN não pede setup (só rede e `python3`). O setup é concreto e provado contra falha observada. Desconto: o preflight fica no meio do arquivo de modo e `test_video.py` não é chamado dele. |
| 16 | Memory mechanism | 1x | 68/100 | Existe memória por arquivo onde o fluxo repete: `PASTA/<host>.json` e `.md` do scan (references/scan.md:8), `geo/citacao-<AAAA-MM-DD>.csv` comparado no passo 6 do GEO (references/geo.md:8, 53), vídeo versionado `vN` sem sobrescrever (references/video.md:79). NEWSLETTER e SEO de post não guardam nada entre sessões (nenhum registro de títulos, slugs ou Notes publicados). |
| 17 | Scripts & libraries | 1x | 90/100 | `scan.py` (245 linhas, com `--check`, `--json`, `--agent`), `jsonld_check.py`, `render.cjs`, `fetch-images.cjs`, `contact-sheet.py`, com `test_scan.py` (ok 49) e `test_video.py` (ok 41) que rodam sem rede. A skill declara o que os scripts não provam (references/geo.md:45). Desconto: a contagem de caracteres do NEWSLETTER roda por `python3 -c` inline (references/newsletter.md:48), sem script. |
| 18 | On-demand hooks | 1x | N/A | Categoria `data-fetching-and-analysis` não lista hook. Um hook não tem o que impor aqui: nenhum passo é por evento de edição ou de ferramenta; a entrega é por provas de saída. |

## Trigger Eval

skipped: o kernel global vivo ainda roteia para as 11 skills legadas, que seguem instaladas e disputam o gatilho; o eval só mede algo depois do deploy do kernel novo.

### Prompts tested

| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | skipped | should-trigger | skipped | skipped |
| 2 | skipped | should-trigger | skipped | skipped |
| 3 | skipped | should-trigger | skipped | skipped |
| 4 | skipped | should-trigger | skipped | skipped |
| 5 | skipped | should-trigger | skipped | skipped |
| 6 | skipped | should-not-trigger | skipped | skipped |
| 7 | skipped | should-not-trigger | skipped | skipped |
| 8 | skipped | should-not-trigger | skipped | skipped |
| 9 | skipped | should-not-trigger | skipped | skipped |
| 10 | skipped | should-not-trigger | skipped | skipped |

### Results

| Metric | Value |
|--------|-------|
| Should-trigger hit rate | skipped |
| Should-not-trigger leak rate | skipped |
| Other skills observed | skipped |

### Observations

Sem medida de gatilho, os critérios 1 e 2 se apoiam só na leitura da descrição (SKILL.md:4). Rodar o eval depois do deploy do kernel novo, com os 10 prompts escritos para o ramo de cada modo e para as 4 fronteiras de SKILL.md:26 (voz e copy, landing page, navegador, alteração de script). O
risco a medir é o vazamento para `stevanato-skill-ui-dopamine` (anúncio estático e landing page) e `stevanato-skill-ops` (extração de dado de página).

## Failure Modes Detected

| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Sprawl (por escopo) | SKILL.md:4, 24, 25, 31 | Os 5 ramos compartilham descrição e roteador; carga de IMPLEMENT, GEO e VIDEO fica no corpo comum | Divulgação por ponteiro: mover cada bloco para o arquivo do ramo, sem separar a skill (mechanics.md §5, Sprawl) |
| Sediment | references/guia-mcp-agentes.md:17; references/geo.md:46; references/video.md:22, 92; references/conteudo-agentes.md:9 | Fato datado, anedota e conflito aberto ficaram sem dono para podar | Poda por linha; fato de versão vai para a saída do script, não para a prosa |
| No-ops | references/scan.md:32-38; references/video.md:85; references/newsletter.md:10-11; references/scan.md:4-5 | Linha repete o que o script imprime ou o que o modelo faz por padrão | Teste de deleção por frase (mechanics.md §5, No-op) |
| Duplication | references/newsletter.md:47-50; references/geo.md:54; references/video.md:6, 87, 90; SKILL.md:25 e references/geo.md:37 | `Prova` repete `Pronto quando`; armadilha repete receita; site grande tem 2 definições | Fonte única, apontada por palavra-guia (mechanics.md §5, Duplication) |
| Weak steering | references/geo.md:3-12 | Menu de 7 ações dilui o padrão; mitigado por "padrão" na ação 1 e pela regra de menu sem ação nomeada | Padrão claro e as demais ações em 1 linha (já no sentido certo) |
| Premature completion | dispensado: todo passo traz `Pronto quando` checável (references/video.md:61, 76; references/scan.md:59) | n/a | n/a |
| Buried steps | dispensado: o preflight de código (references/video.md:12-25) é o passo 0 e os passos seguintes seguem curtos | n/a | n/a |

## Prioritized Actions

### 1. Tirar do roteador a carga que só 1 ramo usa

**Evidence:** SKILL.md:24, SKILL.md:25, SKILL.md:31, SKILL.md:4 (failure mode Sprawl; critério 6).

**Fix:** mover SKILL.md:24 para a abertura de references/implement.md e de references/geo.md (a regra mora em references/guia-bots.md:4-5); mover SKILL.md:25 para references/conteudo-agentes.md; dividir SKILL.md:31 e levar `test_video.py` ao passo 0 de references/video.md. Na descrição, trocar
os nomes de check por "arquivo ou check de descoberta nomeado" e pôr Substack e vídeo à mesma altura de descoberta.

### 2. Podar o sedimento datado

**Evidence:** references/guia-mcp-agentes.md:17; references/geo.md:46; references/video.md:22 e 92; references/conteudo-agentes.md:9 (failure mode Sediment).

**Fix:** decidir o conflito de `webMcp` (guia-mcp-agentes.md:17) e apagar a nota; cortar a anedota da Perplexity (geo.md:46); trocar os números de revisão por "revisão diferente da do lock" (video.md:22); trocar `zsh` por regra de shell genérica ou apagar (video.md:92); apagar "de 2026" e a
lista de clientes (conteudo-agentes.md:9).

### 3. Aplicar o teste de deleção nas tabelas e listas que o script já cobre

**Evidence:** references/scan.md:32-38; references/video.md:85; references/newsletter.md:10-11; references/scan.md:4-5 (failure mode No-ops).

**Fix:** reduzir a tabela Status às linhas `neutral` e `unableToCheck`; cortar a lista de flags em video.md:85 e mandar o leitor ao `--help`; apagar a explicação de Heading e Block Quote em newsletter.md:10-11; manter a frase de domínio só como `Pronto quando` em scan.md:5.

### 4. Colapsar `Prova` e armadilhas que repetem os passos

**Evidence:** references/newsletter.md:47-50; references/geo.md:54; references/video.md:6, 87, 90 (failure mode Duplication).

**Fix:** manter só o comando de contagem em newsletter.md:48 e apontar o resto ao `Pronto quando` de cada passo; em video.md, trocar as armadilhas das linhas 87 e 90 por um ponteiro para a receita (assets/template-receitas.md "Cortar um beat") e o orçamento da linha 54; definir "site grande"
uma vez (references/conteudo-agentes.md:2) e fazer references/geo.md:37 apontar para lá.

### 5. Reduzir o menu do GEO a padrão mais alternativas em 1 linha

**Evidence:** references/geo.md:3-12 (failure mode Weak steering; critério 11).

**Fix:** manter `Full GEO Audit` como padrão (geo.md:4) e reunir as ações 2 a 7 em 1 linha com o passo de cada uma, sem os 7 itens numerados.

## Bonus Patterns

| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | Bloco `Prova` por modo e `Pronto quando` por passo; `exit 0` de `scan.py`, `jsonld_check.py` e `ffprobe` fecham a entrega (references/scan.md:56-59; references/video.md:76). A skill avisa que `exit 0` aceita forma frouxa (SKILL.md:12). |
| Output templates | Present | Estrutura do relatório do scan (references/scan.md:17), `assets/jsonld-faqpage.json` e `jsonld-product.json`, `assets/template.html` e `CONFIG` do vídeo. |
| Procedures over declarations | Present | Passos de método (do domínio ao relatório, do briefing ao MP4) com a razão de cada trava (SKILL.md:9; references/video.md:7-11). |
| Defaults over menus | Present | Padrão por ramo (`goal` padrão em references/newsletter.md:2, 4:5 como formato padrão em references/video.md:27, `Full GEO Audit` em references/geo.md:4). O menu de 7 ações do GEO é o único desvio. |
| Trace-checkable steering | Present | "Lastro", "Prova", "Pronto quando" e "não verificado:" aparecem na entrega e no raciocínio de modo que um grep confirma que a skill disparou. |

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

Notas por avaliação, na ordem: v1 77.8 (B) | v2 76.58 (B) | v3 79.12 (B) | v4 77.69 (B) | v5 = esta avaliação, 80.38 (A).
Conferência (2026-11-17): `score.py` com as 17 notas desta avaliação (critério 18 N/A) deu `overall = 80.38  ->  grade A` (soma 2090, peso 26).
A v5 foi feita sem leitura das notas por critério da v4, para não ancorar: a comparação por critério entre v4 e v5 não foi feita.
