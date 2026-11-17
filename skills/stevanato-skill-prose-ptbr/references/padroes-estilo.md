# Padrões de estilo: catálogo ES1 a ES12 de pontuação e formatação (leia com a categoria Estilo marcada no diagnóstico ou em dúvida de pontuação ou formatação)
- O conserto altera só apresentação, pontuação e organização: nunca compense a retirada de um recurso visual com dado, opinião, humor ou certeza que o texto não traz.
- Limite e isenção por perfil: `references/escrita-limpa.md`, em `## Pontuação e formatação` (ES2, ES3, ES4, ES7) e `## Limites por perfil` (ES5, ES6, ES8 a ES11) | trecho em inglês: `references/modo-ingles.md`.

## Pontuação
- **ES1 Travessão e meia-risca de aparte** (peso 2 no diagnóstico: travessão ou meia-risca de aparte): gatilhos: `U+2014`, `U+2013` ou ` -- ` como aparte no meio da frase | travessão onde vírgula resolve | apartes encadeados em série.
  - sinal: travessão para tudo (aparte, conclusão, reformulação, exemplo) | travessão duplo como parênteses em toda ocorrência | travessão em mais de 10% dos sinais de pontuação do texto | estimativa da origem, sem fonte citada (só pista de diagnóstico, nunca dado de relatório): texto médio de IA traz 15 a 25 travessões; humano brasileiro, 2 a 3.
  - conserto: parênteses para comentário lateral | vírgula para aparte leve | dois-pontos, ponto ou vírgula para contraste forte | preserve a relação entre oração principal, ressalva, causa e contraste.
  - regra, troca e exceções: `## Marcas banidas` do `SKILL.md`.
- **ES2 Vírgula de Oxford:** gatilhos: `"A, B, e C"` -> `"A, B e C"` | `"X, Y, ou Z"` -> `"X, Y ou Z"` (hábito de modelo treinado em inglês).
  - sinal: vírgula antes de "e" em lista de 3 ou mais itens ou antes de "ou" em alternativas | texto com e sem essa vírgula no mesmo documento.
  - conserto: tire a vírgula de lista.
- **ES3 Ponto final e aspas:** gatilho: ponto dentro das aspas em citação que é parte da frase (convenção americana).
  - sinal: ponto ora dentro, ora fora, no mesmo texto | citação de 1 palavra com ponto dentro (`"impacto."`).
  - conserto: padronize o documento inteiro pela regra de ponto e aspas de `## Pontuação e formatação` de `references/escrita-limpa.md` (na dúvida, fora) | teste da citação: se a citação termina com "que", o ponto vai fora.
- **ES4 Aspas curvas:** gatilhos: aspas curvas (`U+201C`, `U+201D`) ou apóstrofo curvo (`U+2018`, `U+2019`) em texto informal ou técnico -> aspas retas (`U+0022`) e apóstrofo reto (`U+0027`) | curvas e retas misturadas no mesmo texto.
  - sinal: aspas curvas em texto que veio de teclado brasileiro (o padrão é a reta) | em mensagem de WhatsApp ou Slack (impossível no celular).
  - conserto: escolha 1 padrão e mantenha; texto de teclado brasileiro usa retas.

## Formatação
- **ES5 Negrito excessivo:** gatilhos: negrito em substantivo comum (plataforma, equipe, resultado) sem razão editorial | negrito no lugar da hierarquia que a estrutura devia dar | marcação repetida sem hierarquia, com vários trechos disputando a mesma atenção.
  - sinal por gênero: prosa corrida, e-mail, artigo e texto autoral só aceitam negrito de contraste editorial deliberado ou a ênfase que o texto-fonte já traz | documentação, material didático, interface e lista de consulta aceitam rótulo e hierarquia que melhoram a navegação | nunca aplique cota por parágrafo e por seção ao mesmo tempo.
  - conserto: remova o decorativo sem mudar as palavras nem a ênfase semântica do trecho | preserve o funcional do gênero | reestruture a frase em que o negrito compensa falta de clareza.
- **ES6 Lista com rótulo em negrito:** gatilhos: `**Termo:** frase explicativa` em 3 ou mais itens seguidos, sem hierarquia real | lista de 3 ou mais itens em gênero que não pede consulta rápida e em que a prosa preserva melhor as relações | categoria artificial criada para formar item.
  - sinal: itens que são minitópicos de documentação, não pontos de argumento | a lista caberia numa tabela 2xN | exceção: documentação e material de consulta aceitam o formato.
  - conserto: informação factual e tabular -> tabela, com os mesmos rótulos, valores e correspondências | informação argumentativa -> prosa corrida, sem criar relação causal nem conclusão | lista inevitável -> marcador simples, sem rótulo em negrito | rótulo funcional do gênero fica (ES5).
- **ES7 `Title Case`:** gatilhos: preposição ou artigo com maiúscula em título (De, Para, Com, Em) | substantivo comum com maiúscula (Empresas, Estratégias, Resultados) | título com cara de capa de livro americano: `"Estratégias De Marketing Para Pequenas Empresas"` (hábito de modelo treinado em inglês).
  - sinal: `Title Case` e frase em minúscula misturados no mesmo documento.
  - conserto: caixa de frase (regra em `## Pontuação e formatação` de `references/escrita-limpa.md`).
- **ES8 Emoji decorativo:** gatilhos: emoji em título de seção ou de artigo, em tópico técnico ou como marcador de item | lista em que toda linha começa com ✅ ou 🔥 | 🚀💡✅🎯📊 como decoração de estrutura | emoji sem função comunicativa ou incompatível com o perfil de voz.
  - sinal: emoji em texto que não é mensagem pessoal nem post de rede social.
  - conserto: texto formal ou técnico -> remova o decorativo e preserve o ícone que comunica estado, alerta ou categoria funcional | WhatsApp e rede social -> mantenha os compatíveis com o perfil de voz e tire só a repetição mecânica; post de rede social: 1 a 2 emojis | ao remover, não acrescente humor, ironia, surpresa nem ênfase nova.
- **ES9 Decoração Unicode:** gatilhos: seta (→, ←, ↗), marcador especial (•, ▸, ▪), marca de verificação (✓, ✗) ou separador (│, ─) como decoração; use só o que o teclado brasileiro produz: `-`, `*`, `>` e ponto final.
  - sinal: emoji como marcador em texto formal | texto com cara de cópia de Notion com modelo de produtividade.
  - conserto: `→` de item -> `-` ou `*` | `React │ Node.js │ PostgreSQL` -> `React, Node.js, PostgreSQL` (vírgula, barra ou ponto) | ✓ e ✗ sem função saem; com função viram o estado em texto (aprovado, reprovado, sim, não ou pendente), só com equivalente explícito e sem inferir o estado.
- **ES10 Formatação por canal:** gatilhos: markdown em texto simples (e-mail, DM, SMS): asterisco que aparece como símbolo é sinal imediato de IA | cabeçalho markdown ou negrito de ênfase em rede social, e-mail e texto casual | abertura `"🧵"`, `"Fio:"` ou `"Thread:"` | pilha de hashtags.
  - conserto: tire a marcação e deixe as palavras darem a ênfase | comece pelo conteúdo, que prende o leitor por si | hashtags: 0 a 2, integradas ao texto.
- **ES11 Fragmento dramático:** gatilhos: palavra isolada como parágrafo, sem função no perfil de voz (`"Radicalmente."`, `"Literalmente."`, `"Ponto."`) | sequência de fragmentos | fragmento + ponto final para criar "peso" artificial.
  - sinal: palavra ou frase de 1 a 3 palavras isolada como parágrafo inteiro.
  - conserto: em prosa neutra, integre ao período sem perder o intensificador: `"Mudou. Radicalmente."` -> `"Mudou radicalmente."` | fragmento de pura ênfase: ajuste só a pontuação, sem acrescentar urgência, conclusão nem avaliação.
- **ES12 Ressalva com preâmbulo** (minimiza e infla): gatilhos: `"Embora pareça simples, na verdade é [superlativo]"` | `"À primeira vista... mas na verdade constitui..."` | `"Pode parecer óbvio, porém [inflação]"` | `"Apesar de ser um conceito básico, representa um dos mais [superlativo]"`.
  - sinal: preâmbulo genérico (`"parece simples"`, `"à primeira vista"`) + inflação superlativa na mesma frase | `"na verdade"` como ponte entre os 2 | marque só quando a moldura se repete mecanicamente ou os 2 lados não têm apoio no texto-fonte.
  - conserto: contraste que o autor afirma fica com os 2 lados: tire só a moldura repetida, sem escolher posição nova | mostre a tensão com dado só se o texto-fonte o traz; senão, mantenha a formulação qualitativa.

- Pronto quando cada ES achado no texto tem destino: consertado | mantido, com a isenção ou a exceção que o explica.
- **Armadilha (ensaio do filtro):** `--check` em `0` não prova este catálogo: do ES o filtro só alcança parte de ES1 (o que escapa: `## O que o filtro não alcança` de `references/filtro.md`); no ensaio passaram intactos aspas curvas, ponto dentro das aspas, vírgula antes do "e" final, `Title Case`, seta, separador `│` e fragmento. ES2 a ES12 são conserto manual.
- **Armadilha (aspas):** aspa curva e aspa reta se confundem a olho, e ferramenta de gravação normaliza uma na outra (um par de exemplo saiu byte a byte igual): ache a curva pelo code point, `grep -nP '[\x{201C}\x{201D}\x{2018}\x{2019}]' ARQUIVO`.
