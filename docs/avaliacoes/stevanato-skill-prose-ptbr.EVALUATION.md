# Revisão de prose-ptbr (18/12/2026)

Revisão independente das regras, com a categoria histórica code-quality-and-review para comparar os mesmos critérios. A escala oficial termina em A.
As notas refletem leitura técnica. Não houve medição de disparo automático em uma instalação nova. O script calcula a média ponderada.

| Critério | Anterior | Atual | Evidência na pasta da skill |
|---|---|---|---|
| 1 | 85 | 91 | SKILL.md e a Trava factual invocada por growth exigem roteamento automático. |
| 2 | 80 | 89 | SKILL.md distingue quatro ramos e limites. A descrição ainda traz variantes de humanizar. |
| 3 | 86 | 94 | autoral.md separa os cinco passos dos formatos. |
| 4 | 85 | 93 | Ação 1. reescrita.md delimita o caminho curto. diagnostico.md encaminha por ID. |
| 5 | 58 | 89 | Ação 1. SKILL.md preserva o fecho comum. Hooks e manutenção ainda aparecem no mapa. |
| 6 | 68 | 92 | SKILL.md separa chat, escrita entregue, microcopy e SEO. |
| 7 | 85 | 95 | Trava factual, Guarda e Tentativas mantêm o vocabulário de reescrita.md e entrega.md. |
| 8 | 92 | 92 | Ação 5. entrega.md exige auditoria nos dois sentidos e descarte inseguro. filtro.md distingue checagem de escrita. |
| 9 | 85 | 97 | filtro.md e hook.md documentam perda de contraste, falsa limpeza e alterações fora do alvo. |
| 10 | 92 | 94 | entrega.md registra 10/16 falsos gerúndios. assets/regressao.md exercita modalidade e autoria. |
| 11 | 58 | 87 | Ação 5. perfis-voz.md prioriza amostra e gênero. A estimativa de originalidade de autoral.md continua subjetiva. |
| 12 | 62 | 90 | Ação 3. entrega.md corta a tabela de tentativas. Ainda há lembretes de fecho no fim dos modos. |
| 13 | 68 | 89 | Ação 2. cadencia.py lê palavras-banidas.md. O caminho curto preserva a guarda local. |
| 14 | 76 | 90 | Ação 4. Contagens saíram do roteador e o histórico editorial foi a docs/decisoes. A heurística de data em diagnostico.md não prova autoria. |
| 15 | N/A | N/A | Sem serviço obrigatório. Python e biblioteca padrão bastam. |
| 16 | N/A | N/A | Mesma categoria e exclusão da avaliação anterior. Não há memória obrigatória entre sessões. |
| 17 | 90 | 94 | cadencia.py e test_cadencia.py cobrem catálogo, contexto protegido e modalidade. Flexões ainda exigem julgamento. |
| 18 | 78 | 95 | hook.md exige autorização, backup, reversão e prova por releitura. |

`python3 skills/stevanato-skill-ops/scripts/score.py --fail-below 80 1:91:2 2:89:2 3:94:1 4:93:2 5:89:2 6:92:1 7:95:2 8:92:2 9:97:2 10:94:2 11:87:1 12:90:2 13:89:1 14:90:1 15:NA:1 16:NA:1 17:94:1 18:95:1`

`overall = 92.04  ->  grade A`

---

# Avaliação de skill - stevanato-skill-prose-ptbr

> Avaliada em: 2026-11-17
> Fonte: /home/rafael-stevanato/Área de trabalho/Global/Nova versão/Stevanato AI Agents Skills/Claude/stevanato-skill-prose-ptbr/
> Avaliador: skill-evaluation v2.1.0 (avaliação 5, final)
> Referencial: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0), de Matt Pocock

## Resumo

| Métrica | Valor |
|--------|-------|
| Nota geral | 78.88/100 |
| Grade | B |
| Categoria | code-quality-and-review |
| Invocação | model-invoked (sem `disable-model-invocation`) |
| Arquivos | 33 (SKILL.md, NOTICE, LICENSE-APACHE, 3 em assets/, 20 em references/, 6 scripts Python e 1 JSON em scripts/) |
| Critérios pontuados / N/A | 16 pontuados, 2 N/A (#15 e #16) |

Conferência: `python3 -B scripts/score.py` com as 18 notas desta página (pesos do molde; #15 e #16 como `NA`) devolveu `sum(score x weight) = 1972`, `sum(weight) = 25`, `overall = 78.88  ->  grade B`.

Leitura feita: SKILL.md (81 linhas, 9.964 bytes) e todos os arquivos da pasta (187 KB no total). Os 3 testes de `scripts/` rodaram e imprimiram `ok 26`, `ok 7` e `ok 12`; `turnitout_ptbr.py --check references/entrega.md` saiu `0`.

Classificação: a skill aplica regras de qualidade a texto já escrito (26 sinais, filtro determinístico, `--check`, hook opcional), com o filtro como motor. Pela árvore de decisão, a pergunta 6 (revisar e impor qualidade) é a mais próxima, ainda que o objeto seja prosa e não código. Isso liga
#17 e #18 e deixa #15 e #16 como N/A.

## Quadro de notas

### Eixo 1 - Gatilho

| # | Critério | Peso | Nota | Observações |
|---|-----------|--------|-------|-------|
| 1 | Desenho da invocação | 2x | 85/100 | O agente precisa alcançar a skill sozinho em qualquer tarefa de escrita (commit, PR, post, reescrita), então model-invoked é a escolha certa; uma skill só manual deixaria o usuário como índice. Custo de contexto: a descrição ocupa cerca de 640 caracteres por turno (SKILL.md:3-9). Fronteiras explícitas com 4 irmãs em SKILL.md:29-33 evitam disputa dentro da família nova. Desconto: as 11 skills legadas seguem instaladas e disputam o mesmo gatilho (contexto informado; o eval de gatilho está pulado por isso). |
| 2 | Qualidade da descrição | 2x | 80/100 | Abre pela palavra-guia "Texto PT-BR ou em inglês que alguém vai ler, assinar ou publicar" e traz 1 gatilho por ramo: técnico, autoral/interpessoal, reescrita e "rodar o turnitout" (SKILL.md:4-8). A cláusula "Fora:" (SKILL.md:9) corta 8 vizinhos, inclusive 4 que o corpo roteia para irmãs. Gaps: a cláusula "Fora:" é longa para uma descrição que carrega a cada turno; "microcopy de tela" excluído aqui e "microcopy fora de tarefa de tela" incluído em AUTORAL (SKILL.md:21) exige que o agente leia o corpo para decidir; sinônimos dentro do ramo de reescrita ("tirar cara de IA", "humanizar", "linguagem simples") são ramos distintos, não duplicação. |

### Eixo 2 - Estrutura

| # | Critério | Peso | Nota | Observações |
|---|-----------|--------|-------|-------|
| 3 | Clareza entre passos e referência | 1x | 86/100 | Roteador em tabela escolhe 1 Modo por tarefa (SKILL.md:17-23); cada Modo traz passos numerados com "Pronto quando" (reescrita.md:12-59, autoral.md:5-47, filtro.md:5-21). As regras transversais (Trava factual, Marcas banidas) ficam em seções de referência separadas dos passos (SKILL.md:35-58), e o Fecho é um procedimento com laço próprio (SKILL.md:60-69). Co-localização boa: definição, conserto e armadilha de cada padrão moram na mesma entrada (padroes-ptbr.md, diagnostico.md:42-60). |
| 4 | Divulgação por ramo e ponteiros | 2x | 85/100 | O disparo de cada arquivo traz condição no cabeçalho ("leia quando...", ex. filtro.md:1, entrega.md:1, hook.md:1) e o Mapa fecha com "Todo outro arquivo de `references/`: só pelo `## Roteador` ou pelo passo do Modo" (SKILL.md:80). Divulgação por ramo real: TÉCNICO lê só `## Lista curta` em commit, PR e comentário e deixa 18 mil caracteres de catálogo atrás de ponteiro (tecnico.md:22-24). Falhas: autoral.md:22 manda ler `escrita-limpa.md` e `palavras-banidas.md` em todo texto autoral, sem versão curta, apesar de SKILL.md:28 prometer um "caminho curto" para AUTORAL; o ramo curto só existe nos itens 1, 2, 10 e 13 de entrega.md:37. |
| 5 | Concisão | 2x | 58/100 | SKILL.md está abaixo do teto de 500 linhas (81), mas cada linha é densa: 9.964 bytes, 3 frases acima de 32 palavras segundo o próprio `cadencia.py` (SKILL.md:43, 50, 56). O conjunto soma 187 KB (24 arquivos `.md` fora a licença, mais 7 em scripts/); o caminho completo de REESCRITA lê reescrita.md, escrita-limpa.md, palavras-banidas.md, diagnostico.md, entrega.md e pelo menos 1 catálogo de padrões (padroes-ptbr.md sozinho tem 17.926 bytes). A poda da avaliação 4 ajudou o ramo TÉCNICO, mas AUTORAL e REESCRITA ainda carregam entre 25 e 60 KB por tarefa. |
| 6 | Escopo coerente | 1x | 68/100 | Um propósito (prosa honesta, sem sinal de IA, com filtro determinístico) e 4 Modos que compartilham a trava factual. Alarga o escopo: contrato de saída YAML para pipeline (assets/contrato-saida.md), instalação de hook no `settings.json` do usuário (hook.md, install_hooks.py), modo inglês, nota ponderada e métricas TTR (entrega.md:62-78). O contexto informa que a skill funde 2 legadas mais regras do kernel; a fusão é legítima, mas pipeline e hook são tarefas de outro tipo (infraestrutura) dentro de uma skill de escrita. |

### Eixo 3 - Direção

| # | Critério | Peso | Nota | Observações |
|---|-----------|--------|-------|-------|
| 7 | Palavras-guia | 2x | 85/100 | Termos curtos e repetidos que ancoram o comportamento: "trava factual", "conteúdo protegido", "texto-fonte imutável", "acúmulo", "cadência", "Armadilha (ensaio)", "Pronto quando", "melhor candidata segura". "Trava factual" aparece em SKILL.md:35, tecnico.md:7, autoral.md:45, entrega.md:38 e diagnostico.md:3 com o mesmo sentido. "Acúmulo" ancora o diagnóstico (diagnostico.md:39) em vez de caça a frase isolada. Fraqueza: "textura real" (tecnico.md:20) e "Aplicação silenciosa" (escrita-limpa.md:52) são rótulos, não palavras com prior forte. |
| 8 | Critério de conclusão e esforço | 2x | 92/100 | Quase todo passo termina em "Pronto quando" checável e exaustivo: "as 26 linhas estão marcadas" (reescrita.md:29), "cada proposição protegida está no inventário" (reescrita.md:20), "o `--check` sai `0` em cada arquivo gravado e cada linha mudada foi relida" (SKILL.md:66), "cada seção de 1 a 11 foi conferida, 1 por vez" (palavras-banidas.md:69). Estados finais fechados (`concluida`, `melhor_resultado`, `reprovada_trava_factual`, entrega.md:7). Lacuna menor: "a frase torta, reescrita" (filtro.md:19) não diz quando a frase está torta. |
| 9 | Seção de armadilhas | 2x | 85/100 | Armadilhas medidas em ensaio, cada uma no ponto de uso: o filtro apaga a abertura e some o contraste (SKILL.md:67-69), paráfrase que ganhou "de cabeça" (tecnico.md:8), fala citada vira promessa (autoral.md:60), o filtro reescreve a frase do autor e troca o travessão mantido (reescrita.md:55-58), hook legado grava `examinar` e `UsAR` (hook.md:9), regex de gerúndio casa "quando" (entrega.md:78), arquivo sujo em `.claude/msg.txt` passou em `0` (tecnico.md:42). Desconto: espalhadas em 6 arquivos, sem índice; quem lê só SKILL.md vê 1 de 7. |
| 10 | Ancorada em experiência | 2x | 92/100 | O conteúdo vem de falha reproduzida e de fato do projeto: os 7 ensaios acima, 26 sinais herdados de skill publicada com atribuição (NOTICE), 8 casos de regressão com saída esperada (assets/regressao.md:5-12), 45 testes automatizados que passam, conflitos com o kernel do usuário resolvidos e registrados (NOTICE). Pouco conselho genérico. |
| 11 | Evita railroading | 1x | 58/100 | Há bons padrões: regime padrão `modo_completo` (reescrita.md:5), "o teto é máximo, não meta" (entrega.md:6), voz neutra quando não há sinal (autoral.md:23), prevalência da trava factual sobre qualquer limite (escrita-limpa.md:2). Mas o miolo é declarativo e fechado: 26 sinais com peso e ação fixos (diagnostico.md:6-30), 20 itens de Verificação (entrega.md:38-57), nota 35/30/20/15 (entrega.md:67-72), faixa de cadência com 4 números (SKILL.md:56), 8 passos por texto reescrito. Em texto curto o caminho curto ameniza, mas só cobre 4 itens. |

### Eixo 4 - Poda

| # | Critério | Peso | Nota | Observações |
|---|-----------|--------|-------|-------|
| 12 | Sem frases inócuas (teste de remoção) | 2x | 62/100 | Candidatas a remoção por não mudar o comportamento do modelo: tabela de nova tentativa que repete o problema como ação (entrega.md:12-18: "Padrões mecânicos remanescentes -> reforce a remoção dos padrões detectados"); linhas de formato que o modelo já faz ("Direcione copy a 1 leitor e 1 desejo", "Valide nome em voz alta", autoral.md:51, 53); "Ponto e vírgula: use para ligar orações relacionadas" (escrita-limpa.md:30); "Mostre em vez de descrever" (escrita-limpa.md:40); "Vírgula usada corretamente" como falso positivo (diagnostico.md:51); "Porquês típicos" de comentário (tecnico.md:12); entrega.md:33-34. A maior parte do corpo muda comportamento (a lista de aberturas, a trava factual, as armadilhas), por isso a nota não cai mais. |
| 13 | Fonte única de verdade | 1x | 68/100 | Houve consolidação: "Troca por item" mora só em palavras-banidas.md (:9) e padroes-ptbr.md aponta para lá. Resta duplicação: lista de gatilhos LI1 repete itens das seções 1 a 4 e dos equivalentes de palavras-banidas.md (padroes-linguagem.md:3-10); CO1 repete "testemunho de" e "cenário em constante evolução" (padroes-conteudo.md:4-5); os "cortes sem substituto" aparecem em SKILL.md:50, palavras-banidas.md:13, 26-27, 49 e filtro.md:42; a lista curta de TÉCNICO redigita 6 grupos de palavras-banidas.md (tecnico.md:30-35); "texto curto, menos de 200 palavras" é definido em SKILL.md:28 e de novo em entrega.md:75; os "Pronto quando" repetem os itens de entrega.md:38-57. |
| 14 | Relevância e sedimento | 1x | 76/100 | Sem linha obsoleta evidente; a poda pós-avaliação 4 removeu o que sobrava (registro em NOTICE). Sedimento leve: contagens de teste cravadas em SKILL.md:81 (`ok 26`, `ok 7`, `ok 12`) quebram a cada teste novo; o NOTICE (7 KB) acumula o histórico de poda ao lado do aviso legal; regressao.md:15 carrega nota de T3 que explica mudança de regra, não regressão. Assets e scripts de teste seguem em uso. |

### Critérios condicionais

| # | Critério | Peso | Nota | Observações |
|---|-----------|--------|-------|-------|
| 15 | Fluxo de instalação | 1x | N/A | Fora da categoria code-quality-and-review. Sem dependência a instalar: Python 3.8+ e biblioteca padrão (SKILL.md:71). O único passo de instalação (hook) é opcional e vira condicional #18. |
| 16 | Mecanismo de memória | 1x | N/A | Fora da categoria. A skill não guarda estado entre execuções, por projeto: cada tarefa nasce do texto-fonte e do pedido. |
| 17 | Scripts e bibliotecas | 1x | 90/100 | 3 scripts úteis e determinísticos: `turnitout_ptbr.py` (filtro e hook, `--check` com códigos de saída 0/1/2 documentados em SKILL.md:63), `cadencia.py` (cadência e ASL; SKILL.md:79) e `install_hooks.py`. Só stdlib, ajuda em português, 3 suítes que rodaram e passaram (`ok 26`, `ok 7`, `ok 12`), regras de dados em `rules_ptbr.json` separadas do código, tratamento de stdin aberto e de arquivo grande. Desconto: as 3 suítes de teste moram na pasta da skill e fazem o agente ler uma ficha de mapa a mais; contagens cravadas em SKILL.md:81. |
| 18 | Hooks sob demanda | 1x | 78/100 | hook.md define quando instalar, reapontar e remover, exige aprovação (hook.md:2), diz como saber se está ativo (hook.md:3) e trata a gravação com hook ativo como armadilha (hook.md:5-9). `install_hooks.py` faz backup com sufixo anti-colisão e tem teste. Desconto: o hook entra no `settings.json` global e filtra todo `Write`, não só quando a skill está em uso, e o filtro não distingue frase do autor de frase gerada (reescrita.md:55); a skill documenta o risco, não o elimina. |

## Eval de gatilho

Pulado ("skipped"): o kernel global vivo ainda roteia para as 11 skills legadas, que seguem instaladas e disputam o gatilho; o eval só mede algo depois do deploy do kernel novo.

### Prompts testados (conjunto de regressão, não executados)

| # | Prompt | Esperado | Disparou | Outras skills |
|---|--------|----------|-----------|--------------|
| 1 | Escreve a mensagem de commit desse diff, o porquê da mudança no corpo. | should-trigger | não executado | não executado |
| 2 | Esse texto aqui tá com cara de ChatGPT, dá uma humanizada sem mexer nos números. | should-trigger | não executado | não executado |
| 3 | Preciso de uma legenda pro post do lançamento, aqui estão as falas do cliente. | should-trigger | não executado | não executado |
| 4 | Roda o turnitout nesse README e me diz o que mudou. | should-trigger | não executado | não executado |
| 5 | Redige o e-mail pro fornecedor cobrando o prazo que ele deixou passar, tom firme e sem rodeio. | should-trigger | não executado | não executado |
| 6 | Cria um componente de tabela com ordenação em React. | should-not-trigger | não executado | não executado |
| 7 | Escolhe título, slug e meta description desse artigo para SEO. | should-not-trigger | não executado | não executado |
| 8 | Avalia a skill que escrevi e dá uma nota. | should-not-trigger | não executado | não executado |
| 9 | Escreve o texto do botão e a mensagem de erro dessa tela de checkout. | should-not-trigger | não executado | não executado |
| 10 | Traduz esta cláusula de contrato ao pé da letra para o inglês. | should-not-trigger | não executado | não executado |

### Resultados

| Métrica | Valor |
|--------|-------|
| Taxa de acerto em should-trigger | não medido |
| Taxa de vazamento em should-not-trigger | não medido |
| Outras skills observadas | não medido |

### Observações

Os prompts 7, 9 e 10 cobrem 3 exclusões literais da descrição (SEO, microcopy de tela, tradução literal); o 6 cobre território de `stevanato-skill-code`; o 8, de `stevanato-skill-ops`. Rode os 10 prompts depois do deploy do kernel novo e das 11 legadas removidas, em sessões independentes, e
compare `SKILLS_USED` contra os dois lados da lista.

## Modos de falha detectados

| Modo | Evidência | Causa raiz | Defesa |
|------|----------|------------|---------|
| Sprawl | autoral.md:22 (leitura obrigatória de 2 catálogos mesmo em texto curto); padroes-ptbr.md (17.926 bytes), padroes-composicao.md (14.444), palavras-banidas.md (11.204); SKILL.md:43, 50, 56 (3 frases acima de 32 palavras) | O ramo curto só existe para TÉCNICO; AUTORAL e REESCRITA carregam o corpo inteiro | Divulgar o catálogo atrás de ponteiro por sinal e dar caminho curto real a AUTORAL |
| Duplicação | padroes-linguagem.md:3-10 e padroes-conteudo.md:4-5 repetem itens de palavras-banidas.md:13-27; SKILL.md:28 e entrega.md:75 definem "texto curto" 2 vezes; tecnico.md:30-35 repete 6 grupos | Fusão de 3 origens deixou cada catálogo com a sua lista | Fonte única em palavras-banidas.md; os outros apontam |
| Sem efeito (no-ops) | entrega.md:12-18, 33-34; autoral.md:51, 53; escrita-limpa.md:30, 40; diagnostico.md:51; tecnico.md:12 | Linhas que o modelo já cumpre sem instrução | Teste de remoção frase a frase; apagar a frase inteira |
| Sedimento | SKILL.md:81 (contagens `ok 26`, `ok 7`, `ok 12`); NOTICE (histórico de poda ao lado do aviso legal) | Contagem manual de teste e changelog no arquivo errado | Pedir "imprime `ok`" sem número; mover o histórico para fora da pasta |
| Direção fraca (menor) | autoral.md:3, 19, 41 prometem caminho curto, mas só tecnico e entrega o definem | Ponteiro de SKILL.md:28 chega a arquivo que não tem a versão curta | Escrever a versão curta dentro de autoral.md |
| Conclusão prematura | Dispensado: quase todo passo tem "Pronto quando" checável (reescrita.md:16, 20, 24, 29, 35) | n/a | n/a |
| Passos soterrados | Dispensado: o miolo de SKILL.md (Marcas banidas) vem antes do Fecho, mas o Roteador e o Fecho são curtos e o catálogo pesado fica atrás de ponteiro | n/a | n/a |

## Ações priorizadas

### 1. Dar a AUTORAL e a REESCRITA um caminho curto de leitura

**Evidência:** autoral.md:22 (leitura de `escrita-limpa.md` e `palavras-banidas.md` em todo texto); reescrita.md:3 (mesma leitura antes do passo 5); SKILL.md:28 promete "caminho curto".

**Fix:** em texto abaixo de 200 palavras, ler só a lista curta de TÉCNICO (tecnico.md:30-38) e os 4 itens de entrega.md:37; carregar palavras-banidas.md e escrita-limpa.md só em texto longo ou quando a verificação acusar sinal.

### 2. Fundir as listas repetidas de gatilho em palavras-banidas.md

**Evidência:** padroes-linguagem.md:3-10 (LI1), padroes-conteudo.md:4-5 (CO1), tecnico.md:30-35, SKILL.md:50.

**Fix:** manter item e troca só em palavras-banidas.md; os catálogos guardam apenas o que a lista não traz (gatilhos de fórmula, conserto) e apontam para ela.

### 3. Cortar as frases que não mudam comportamento

**Evidência:** entrega.md:12-18 e 33-34; autoral.md:51 e 53; escrita-limpa.md:30 e 40; diagnostico.md:51; tecnico.md:12.

**Fix:** aplicar o teste de remoção frase a frase e apagar a tabela de nova tentativa, as 2 linhas de formato que o modelo já cumpre e as 4 linhas de uso comum de pontuação.

### 4. Tirar a contagem manual de SKILL.md e o histórico de poda de NOTICE

**Evidência:** SKILL.md:81 (`ok 26`, `ok 7`, `ok 12`); NOTICE, seção "Mudanças nesta obra".

**Fix:** pedir só que o teste imprima `ok` sem número; mover o histórico de mudanças para fora da pasta da skill e deixar no NOTICE as atribuições e licenças.

### 5. Deixar o rigor da verificação proporcional ao tamanho do texto

**Evidência:** entrega.md:38-57 (20 itens) e 67-72 (nota ponderada) exigidos no caminho completo; diagnostico.md:6-30 (26 sinais com peso e ação fixos).

**Fix:** dar ao caminho completo a mesma regra do curto: marcar os itens que o texto pode violar, e deixar a nota ponderada só com nota ativa (já é a regra; tirar do corpo o que repete).

## Padrões de bônus

| Padrão | Situação | Observações |
|---------|--------|-------|
| Ciclos de validação | Presente | Laço do Fecho (SKILL.md:63), auditoria nos 2 sentidos (entrega.md:19-23), 20 itens de verificação e `--check` obrigatório antes de entregar. |
| Moldes de saída | Presente | assets/contrato-saida.md (YAML de resultado e `proxima_entrada`) e assets/perfil-resumo.md (quadro de status). |
| Procedimentos em vez de declarações | Presente | Os 4 Modos ensinam o método (inventariar, diagnosticar, remover, restaurar, conferir), não um texto pronto; o excesso de números fixos pesa em #11. |
| Padrão em vez de menu | Presente | `modo_completo` como regime padrão (reescrita.md:5), voz neutra sem sinal (autoral.md:23), 1 Modo por tarefa (SKILL.md:17). |
| Direção verificável em traço | Presente | "trava factual", "conteúdo protegido" e "melhor candidata segura" são distintos o bastante para buscar nos traços do raciocínio. |

## Escala de notas

| Grade | Faixa | Significado |
|-------|-------|---------|
| A | 80-100 | Skill de qualidade de produção, referência |
| B | 60-79 | Boa skill, melhorias pequenas pendentes |
| C | 40-59 | Funcional, com lacunas significativas |
| D | 20-39 | Precisa de retrabalho substancial |
| F | 0-19 | Só esqueleto, longe de produção |

---

*Gerado pela skill [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0, que une o [referencial de qualidade de skill da Anthropic](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) à metodologia
[writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0), de Matt Pocock.*

## Histórico

| Avaliação | Nota | Grade |
|---|---|---|
| 1 | 76.64 | B |
| 2 | 76.56 | B |
| 3 | 75.52 | B |
| 4 | 77.92 | B |
| 5 (final) | 78.88 | B |
