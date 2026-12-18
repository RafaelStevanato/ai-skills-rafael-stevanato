# Revisão de ui-dopamine (18/12/2026)

Revisão incremental das ações prioritárias. Mantive categoria, pesos e notas dos critérios não listados. A avaliação original segue abaixo.
As notas refletem leitura técnica. Não houve medição de disparo automático em uma instalação nova. O script calcula a média ponderada.

| Critério | Anterior | Atual | Evidência na pasta da skill |
|---|---|---|---|
| 4 | 88 | 91 | Ação 5. build.md distingue componente isolado e revisão completa. rcd.md aponta a busca por título. |
| 5 | 70 | 86 | Ação 5. Contrato visual em build.md. SKILL.md mantém veto e seis regras absolutas. O caminho de tela nova ainda é longo. |
| 8 | 86 | 91 | Ação 4. botoes.md atribui ao revisor a prova de família. slop_scan.py reprova disabled nativo salvo BRIEF. |
| 12 | 78 | 85 | Ação 2. fases.md remete aos resultados da sonda. premium.md separa testes de alma de receitas. |
| 13 | 62 | 88 | Ação 1. assets/fases/fases.js fornece os tempos. scripts/fase_probe.test.html compara os mínimos da sonda. |
| 14 | 74 | 85 | Ação 3. build.md distingue navegação e filtro. dopamina.md separa superfície de fase. interacao.md aponta a regra de exclusão. |
| 17 | 92 | 95 | scripts/test_slop_scan.py cobre recusa de ação e consulta RCD. A condição sem navegador permanece não verificada. |

`python3 skills/stevanato-skill-ops/scripts/score.py --fail-below 80 1:84:2 2:80:2 3:80:1 4:91:2 5:86:2 6:70:1 7:90:2 8:91:2 9:94:2 10:88:2 11:62:1 12:85:2 13:88:1 14:85:1 15:NA:1 16:78:1 17:95:1 18:86:1`

`overall = 85.46  ->  grade A`

---

# Skill Evaluation: stevanato-skill-ui-dopamine

> Evaluated: 2026-11-20
> Source: /home/rafael-stevanato/Área de trabalho/Global/Nova versão/Stevanato AI Agents Skills/Claude/stevanato-skill-ui-dopamine
> Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 81.54/100 |
| Grade | A |
| Category | code-quality-and-review |
| Invocation | model-invoked (sem `disable-model-invocation`, SKILL.md:1-6) |
| Files | 63 (SKILL.md, LICENSE-APACHE, LICENSE-RCD, NOTICE, 2 moldes de relatório, 3 em assets/fases/, 44 .md em references/ incluindo 10 papéis, 8 em scripts/ incluindo 2 testes HTML) |
| Criteria scored / N/A | 17 scored, 1 N/A |

Contagem de linhas (teto da casa, menos de 100): SKILL.md 73 (9.425 bytes; base 65) | maior .md de references/ 90 | novos: fases.md 61, botoes.md 30, fases-armadilhas.md 24. `doc_gate.py` sobre a pasta: `63 arquivos | FALHA 0`. A nota fica 1,54 ponto acima do corte de 80: qualquer regressão de
duplicação a derruba.

Esta avaliação é da versão com fases do botão, família de ação, veto a botão apagado e card de atrito na exclusão, lida contra a cópia de antes da mudança (diff: SKILL.md, build.md, copy.md, dopamina.md, interacao.md, system.md, visual.md, tells-l-m-x.md, papeis/03 e 05, NOTICE, slop_scan.py,
test_slop_scan.py, mais os arquivos novos e assets/fases/ e fase_probe). Escopo, critérios 6 e 11: o dono tornou obrigatórias em toda interface as fases, a família de ação, o veto a botão apagado e o card de atrito; a válvula é `BRIEF:` (SKILL.md:10) e o módulo de fases que o projeto já tem
(fases.md:17). A obrigatoriedade em si não foi punida; só a prescrição que a válvula não alcança.

Delta contra a avaliação anterior desta skill (79,77, B): a contradição sobre `espera` sumiu (SKILL.md:42 e fases.md:13 agora dizem "`espera` antes só quando a ação abre superfície"); papeis/03:17 e 05:17 pedem família e fases na origem e system.md:52-53 não sobrepõe mais exceção; a linha
off-topic de blob saiu de fases-armadilhas.md; build.md:5 só manda ler fases e botões "com botão de ação"; as linhas de SKILL.md:41-48 caíram abaixo de 280 caracteres; interacao.md, visual.md e dopamina.md passaram a apontar para botoes.md e fases.md em vez de repetir a regra.

### Categoria (árvore de `references/categorias.md`)

- Perguntas 1 a 4: não. Não ensina API, não verifica produto, não consulta dado, não automatiza rotina de time.
- Pergunta 5 (gera arquivo de molde): em parte. `assets/fases/` é molde de copiar (fases.md:55), mas a saída do BUILD nasce sob restrição, não de boilerplate.
- Pergunta 6 (impõe qualidade): dominante. O usuário recebe UI sob gate (PRE-FLIGHT e SELF-CHECK, build.md:7-12 e 28-38), `slop_scan.py` com modo hook, 3 sondas de navegador e nota de slop. Categoria: `code-quality-and-review`. Aplicam-se 17 e 18; 15 fica fora (sem setup: design-md.md proíbe
  instalar a CLI); 16 pontuado por override (CONVERSÃO tem memória: rcd.md:11 e 16).

## Evidência primária executada (critério 17)

| Execução | Saída |
|---|---|
| `python3 scripts/test_slop_scan.py` | `ok 283` (avaliação anterior: 277; base: 233) |
| `scripts/fase_probe.test.html` no chrome-headless-shell (título lido por CDP depois de 28 s) | `ok 45` (antes: 35) |
| `scripts/anchor_probe.test.html`, mesmo método | `ok 16` |
| `slop_scan.py` em `.tsx` com `variant="ghost"`, `disabled` e `bg-blue-500` | FALHA 2 (`botão apagado`, `paleta crua`) + REVISE 1 (`disabled nativo`), exit 1 |
| `doc_gate.py .` | `63 arquivos, FALHA 0` |

## Scorecard

### Axis 1: Trigger

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 1 | Invocation design | 2x | 84/100 | Model-invoked certo: a skill precisa disparar sozinha em toda tarefa de UI (SKILL.md:1-6). Custo de contexto: 1 description de 394 caracteres (SKILL.md:4), contido para 5 modos, mas 30 caracteres maior que a base. Desconto de portfólio (microcopy também é gatilho da skill de prosa, SKILL.md:23), fora de nota. |
| 2 | Description quality | 2x | 80/100 | Abre pelo domínio, 1 ramo por modo e gatilhos de fala real ("anti-slop", "Slop Index"). A lacuna da avaliação anterior fechou: "botão e estado de ação" entra na 1ª frase (SKILL.md:4) e alcança o núcleo crítico de SKILL.md:42-43. Sinônimos do 1º ramo (tela, componente, animação, botão) seguem listando exemplos do mesmo ramo; sem trigger eval, sem prova de disparo. |

### Axis 2: Structure

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 3 | Steps vs. reference clarity | 1x | 80/100 | fases.md e botoes.md são referência por seção numerada (fases.md:4-52) e fecham com passos e "Pronto quando" (fases.md:54-61, botoes.md:30): separação boa. Co-locação melhorou, porque interacao.md:5, visual.md:34-36 e dopamina.md:34 agora apontam a seção em vez de repetir; falta ainda ler SKILL.md, botoes.md e visual.md para ter a regra de botão inteira. |
| 4 | Branch-aware disclosure & pointers | 2x | 88/100 | Os 3 arquivos novos entram no mapa com condição (SKILL.md:57-59) e build.md:5 restringe a leitura a "com botão de ação"; edição pontual lê só o eixo tocado (build.md:6). Ponteiros cruzados com seção exata conferem (fases.md:2, botoes.md:19 e 28 -> "seção 4" e "seção 3" de fases.md; fases-armadilhas.md:2 define "Seção N"). Fraqueza pequena: as condições de SKILL.md:57 e :58 se sobrepõem em "botão de ação", e na prática todo botão abre os 2. |
| 5 | Conciseness | 2x | 70/100 | SKILL.md em 73 linhas (teto 100), mas 9,4 KB e 4 linhas acima de 280 caracteres (SKILL.md:4, 8, 12, 37); os arquivos novos são telegráficos e abaixo de 62 linhas. O custo está no caminho: tela nova em BUILD lê ~619 linhas (SKILL 73, build 45, visual 63, interacao 37, copy 23, dopamina 65, premium 90, fases 61, botoes 30, 2 catálogos de tells 132) contra ~517 na base; o "com botão de ação" quase nunca exclui uma tela. |
| 6 | Coherent scope | 1x | 70/100 | Com o escopo dado pelo dono (botão, fases e atrito obrigatórios em toda interface), as adições são UI do próprio BUILD e compõem por ponteiro (copy.md, interacao.md, visual.md), sem criar skill nova: coerente. Desconto: a skill segue com 5 modos (BUILD, CONVERSÃO, SYSTEM, VALIDATE, EVALUATE, SKILL.md:14-21) e a tese do painel de operador (SKILL.md:8 e 46) pesa sobre landing e checkout sem ramo próprio. |

### Axis 3: Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 90/100 | Vocabulário repetido igual em SKILL.md, build.md, dopamina.md, copy.md, fases.md e botoes.md: `espera`/`carga`/`feito`/`erro`/`assenta`/`nega`, "Botão vivo", "família de ação", "Nada em 1 quadro", aro, tinta, trilho, halo, fantasma. Trace-checkable: campos `families=` e `phases=` (build.md:11), `data-fase`, `__fase`, `FALHA 0`. Desconto: aro, tinta, trilho e pulso são termos cunhados sem prior de treino (definidos em fases.md:21-25); "vão" e "slot" nomeiam o mesmo conceito (botoes.md:21, dopamina.md:34). |
| 8 | Completion criteria & legwork | 2x | 86/100 | fases.md:61 e botoes.md:30 fecham com "todo botão de ação da tela tem linha/família no campo" e o probe com `FALHA 0` em 1 viewport estreito e 1 largo; build.md:12 e 35 repetem o gate e build.md:33 manda declarar "fases não verificadas" sem navegador. Lacuna: botoes.md:30 ("nenhum par de famílias divide cor") não tem prova por script nem por probe (só autodeclaração) e fases.md:4-52 não traz critério por seção. |
| 9 | Gotchas section | 2x | 94/100 | fases-armadilhas.md: 20 linhas sintoma, causa medida, conserto, com número (145 camadas contra 5 em :9; 14 a 16 px em :20; 3º Esc em :14; bandeja vazia por 0,7 s em :17). SKILL.md:71-73 e build.md:39-43 completam. Chave de busca por sintoma é o formato certo. |
| 10 | Grounded in expertise | 2x | 88/100 | Tabela de armadilhas e mínimos de cadência vêm de medida quadro a quadro numa tela real (fases-armadilhas.md:2); `fase_probe.js` tem teste próprio (`ok 45`). Desconto: gestos de hover de botoes.md:7-11 (`scale(1.1)`, 2 px, -12 graus) e a cor por família não trazem caso nem medida. |
| 11 | Avoids railroading | 1x | 62/100 | Dado o mandato do dono, a obrigatoriedade passa; pesa a prescrição fina que só a válvula única alcança: tempos exatos (fases.md:7-12), carga mínima até em ação instantânea (fases.md:14), gesto por família com graus (botoes.md:7-11), "até 3 botões por linha" (botoes.md:21), digitação em toda exclusão (botoes.md:26). Válvulas reais: `BRIEF:` (SKILL.md:10; fases.md:13), módulo de fases existente (fases.md:17), ritmo `curta`, default de atrito "nome do item" sem brief (botoes.md:26). Texto é declaração, não procedimento adaptável. |

### Axis 4: Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 78/100 | Tabelas e armadilhas passam no teste. Candidatas, frase inteira: fases.md:2 (1ª frase = SKILL.md:42 e fases.md:13); fases.md:26 ("sempre por token ou variável" = fases.md:16); fases.md:59 (lista do probe = cabeçalho de fase_probe.js:5, que o probe imprime sozinho); botoes.md:2 ("cheio, colorido e vivo" = SKILL.md:43); botoes.md:12 (4.5:1 já em SKILL.md:31; "meça os 3" fica); botoes.md:22 (`aria-label` de botão `⋯` é padrão do modelo). Resto passa: fases.md:14 e 15 mudam o padrão do modelo (carga zero; spinner trocado por check). ~6 frases em ~145 linhas novas. |
| 13 | Single source of truth | 1x | 62/100 | Melhorou onde os arquivos antigos passaram a apontar (interacao.md:5, visual.md:34-36, dopamina.md:34, botoes.md:19). Resta: (a) os mínimos de tempo em fases.md:7-12 e 52, `assets/fases/fases.js:5-7` e `scripts/fase_probe.js:15-17` (3 cópias do número; fases.md:16 nomeia o fases.js só como fonte do CSS); (b) SKILL.md:42-44 x fases.md:13 e 47 x botoes.md:2 e 18; (c) fases.md:10 x copy.md:9 (causa do erro na faixa de status); (d) fases.md:43 x fases-armadilhas.md:21; (e) fases.md:48 x dopamina.md:49 (navegação sem animação); (f) halo único por tela em botoes.md:20, build.md:35 e visual.md:34; (g) fases.md:59-60 x fase_probe.js:1-12. |
| 14 | Relevance & sediment | 1x | 74/100 | Material novo é atual e a sobreposição por camada dos papéis foi corrigida na fonte. Sedimento restante: dopamina.md:48 guarda o teto de 120 a 250 ms com a exceção remendada ("Fase de botão fica fora desse teto") em vez de reescrever a regra; NOTICE:10 carrega narrativa de decisão ("onde divergiam, as regras medidas venceram"), tolerável só como aviso de modificação da licença; interacao.md:33 ("1 clique com desfazer em vez de diálogo") convive com botoes.md:26 (card de atrito em toda exclusão) e depende de interacao.md:34 para fechar o conflito. |

### Conditional criteria

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 15 | Setup flow | 1x | N/A | Fora da categoria. Nada a instalar: design-md.md proíbe instalar a CLI e os scripts usam só a biblioteca padrão ou o navegador. |
| 16 | Memory mechanism | 1x | 78/100 | Override, fora das categorias listadas: CONVERSÃO guarda `rcd-log.md` na raiz do projeto, com leitura antes de agir (rcd.md:11 e 16). Os arquivos novos não acrescentam memória; nota herdada, reconferida. |
| 17 | Scripts & libraries | 1x | 92/100 | Executado: `ok 283`, `ok 45`, `ok 16`; `slop_scan.py` acusa `variant="ghost"` e acusa `disabled` como REVISE. Contratos e limites declarados no docstring (slop_scan.py:15-20: só `<button`/`<Button`, sem wrapper). Descontos: o gate não enxerga família, cor nem fase (por isso a sonda de navegador); `disabled` nativo é só REVISE enquanto botoes.md:18 e build.md:36 o banem; nada acusa "ação só no hover". |
| 18 | On-demand hooks | 1x | 86/100 | hooks.md (13 linhas) inalterado; o modo `--hook` já carrega as regras novas (slop_scan.py:13-14). Falta registrar que o hook cobre `<button`, não wrapper próprio, e que a prova de fases não tem hook. |

## Pontuação (saída literal do script)

```
$ python3 /home/rafael-stevanato/.claude/skills/stevanato-skill-ops/scripts/score.py --fail-below 80 1:84:2 2:80:2 3:80:1 4:88:2 5:70:2 6:70:1 7:90:2 8:86:2 9:94:2 10:88:2 11:62:1 12:78:2 13:62:1 14:74:1 15:NA:1 16:78:1 17:92:1 18:86:1
applicable criteria: 17  |  N/A: 15
sum(score x weight) = 2120
sum(weight) = 26
overall = 81.54  ->  grade A
exit=0
```

## Trigger Eval

trigger eval: skipped (no agent access)

### Observations

Conjunto de regressão (gerado, não executado):
1. "Cria o botão Salvar com estado de carregando e check no fim." (should-trigger)
2. "O botão Excluir da linha da tabela some atrás do hover. Corrige." (should-trigger)
3. "Minha landing converte 0,8%. Onde a venda quebra?" (should-trigger)
4. "Dá uma nota de slop a esse dashboard." (should-trigger)
5. "Valida meu DESIGN.md." (should-trigger)
6. "Escreve um post de LinkedIn sobre a rodada de investimento." (should-not-trigger)
7. "Refatora essa função Python de juros compostos." (should-not-trigger)
8. "Cria um endpoint FastAPI com paginação por cursor." (should-not-trigger)
9. "Roteiro de 30 s de Reels sobre o meu curso." (should-not-trigger)
10. "Explica OAuth 2.0 x OIDC." (should-not-trigger)
- O prompt 1 mede se a description alcança o núcleo novo agora que nomeia "botão e estado de ação" (SKILL.md:4).

## Failure Modes Detected

| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Duplication | references/fases.md:7-12 e 52 x assets/fases/fases.js:5-7 x scripts/fase_probe.js:15-17 (3 cópias dos tempos); SKILL.md:42-44 x fases.md:13 e 47 x botoes.md:2 e 18; fases.md:10 x copy.md:9; fases.md:43 x fases-armadilhas.md:21; fases.md:48 x dopamina.md:49; botoes.md:20 x build.md:35 x visual.md:34; fases.md:59-60 x fase_probe.js:1-12 | A regra nasceu em 1 arquivo e cada arquivo de apoio, de código e de doc, ganhou a própria cópia | Reduzir a fonte única: tempos nomeados em fases.js (e a sonda e o doc apontam para ele), regra em fases.md e só o sintoma em fases-armadilhas.md, SKILL.md só com leading word e ponteiro |
| No-ops | references/fases.md:2, 26, 59; references/botoes.md:2, 12, 22 | Frases que repetem SKILL.md, a seção vizinha, o cabeçalho do probe ou o padrão do modelo | Teste de deleção frase a frase; apagar a frase inteira |
| Weak steering | SKILL.md:44 ("Nada em 1 quadro": tudo que uma ação cria, abre ou troca entra e sai por `opacity`) sem o recorte de navegação e filtro, que mora em fases.md:48 e dopamina.md:49; references/botoes.md:30 (critério sem prova) | O resumo do SKILL.md tira a condição que a referência guarda; o critério de família depende de autodeclaração | Pôr o recorte "navegação e filtro trocam no mesmo frame" na própria linha de SKILL.md:44; acrescentar à sonda ou ao gate a checagem de duas famílias na mesma cor, ou assumir a autodeclaração em botoes.md:30 |
| Sediment | references/dopamina.md:48 (teto de 120 a 250 ms com exceção remendada); references/interacao.md:33 x :34 e botoes.md:26; NOTICE:10 (narrativa de decisão) | A regra nova entrou como exceção na regra velha em vez de reescrevê-la | Reescrever dopamina.md:48 com 2 tetos (superfície e fase de botão) e fechar interacao.md:33 com "exclusão: botoes.md, seção 3"; manter em NOTICE:10 só o que a licença exige |
| Sprawl (por caminho) | references/build.md:5 + 30-34: tela nova lê ~619 linhas (base ~517); SKILL.md:4, 8, 12, 37 acima de 280 caracteres | Cada eixo novo entrou como leitura de todo botão, e quase toda tela tem botão | Manter fases.md e botoes.md atrás da condição, mas cortar a duplicação acima antes de somar linha; encurtar SKILL.md:42-44 a leading word + ponteiro |
| Premature completion | Dispensado: fases.md:61 e botoes.md:30 fecham com critério conferível e exaustivo; build.md:12 e 35 exigem `families` e `phases`; probe com `FALHA 0` | n/a | n/a |
| Buried steps | Dispensado: o SELF-CHECK (build.md:28-38) segue no fim do arquivo curto e a referência pesada está atrás de ponteiros | n/a | n/a |

## Prioritized Actions

### 1. Nomear uma fonte única para os tempos das fases

**Evidence:** fases.md:7-12 e 52; assets/fases/fases.js:5-7; scripts/fase_probe.js:15-17.

**Fix:** Declarar em fases.md:16 que `fases.js` é a fonte dos tempos para CSS e sonda, pôr em `fase_probe.js` um comentário de origem e fazer o `fase_probe.test.html` comparar `MIN` com as constantes do molde. Efeito: mudar um tempo não deixa 2 cópias velhas; o ganho de SSoT (critério 13) é o
maior da lista.

### 2. Apagar os no-ops e as réplicas de cabeçalho do probe

**Evidence:** fases.md:2 (1ª frase), 26 (2º trecho), 59; botoes.md:2 (1ª oração), 12 (1ª frase), 22.

**Fix:** Apagar as frases inteiras. Em fases.md:59-60, trocar a lista do que o probe acusa por "o probe imprime cada achado com a regra": a lista mora em `fase_probe.js:1-12`.

### 3. Fechar o recorte de SKILL.md:44 e reescrever o teto de duração

**Evidence:** SKILL.md:44 x fases.md:48 e dopamina.md:49; dopamina.md:48; interacao.md:33 x :34 e botoes.md:26.

**Fix:** Acrescentar "navegação e filtro trocam no mesmo frame" a SKILL.md:44; reescrever dopamina.md:48 com 2 tetos (superfície 120 a 250 ms; fase de botão = mínimos de fases.md) em vez de exceção; terminar interacao.md:33 com o ponteiro de exclusão.

### 4. Dar prova ou assumir a autodeclaração da família

**Evidence:** botoes.md:30; slop_scan.py:15-20 (limite declarado); botoes.md:18 e build.md:36 banem `disabled` nativo, o gate só dá REVISE.

**Fix:** Ou estender `fase_probe.js` para acusar 2 famílias de botão com a mesma cor de fundo cheio, ou escrever em botoes.md:30 que a checagem é do revisor. Subir `disabled` nativo a FALHA fora de `BRIEF:` alinha o gate à regra.

### 5. Segurar o custo de leitura do BUILD

**Evidence:** build.md:5 e 34; ~619 linhas em tela nova contra ~517.

**Fix:** Depois das ações 1 a 3, medir de novo; se a leitura passar de ~600, mover para fases-armadilhas.md o que fases.md:41-43 repete como sintoma e levar o teste de alma de premium.md ao passo só de tela com assinatura nova. Não ligado à nota agora: o corte de A (80) está a 1,54 ponto.

## Bonus Patterns

| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | SELF-CHECK com gate `slop_scan.py`, prova `__ancora.confere()` e prova `__fase.confere()` até `FALHA 0` (build.md:28-38; fases.md:57-61); sem navegador, declara "fases não verificadas" (build.md:33). |
| Output templates | Present | Linha PRE-FLIGHT com `families=` e `phases=` (build.md:7-12), moldes `assets/slop-report*.md` e o molde de código `assets/fases/fases.css`, `fases.js`, `demo.html` (fases.md:55-56). |
| Procedures over declarations | Present | Passos de BUILD (build.md) e a sequência de prova (fases.md:57-61). As seções 1 a 5 de fases.md e a tabela de botoes.md:5-11 são declarativas. |
| Defaults over menus | Present | Ritmo longo como padrão e `curta` como alternativa breve (fases.md:8-9); `aria-disabled` no lugar de `disabled` (fases.md:39); menu `⋯` a partir da 4ª ação (botoes.md:21); atrito = nome do item sem brief (botoes.md:26). |
| Trace-checkable steering | Present | `families=`, `phases=`, `data-fase`, `__fase`, `FALHA 0`, `SELF-CHECK: pass`, `BRIEF:`: todos distintivos e fáceis de grep no raciocínio e na saída. |

## Grade Scale

|Grade|Range|Meaning|
|-------|-------|---------|
|A|80-100|Production-quality, reference skill|
|B|60-79|Good skill, minor improvements needed|
|C|40-59|Functional but significant gaps|
|D|20-39|Needs substantial rework|
|F|0-19|Skeleton only, not production-ready|

---

*Generated by stevanato-skill-ops AVALIAR (derived from [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0), merging the [Anthropic skill quality framework](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) with Matt Pocock's
[writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0) methodology.*
