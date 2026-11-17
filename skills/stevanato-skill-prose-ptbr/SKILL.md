---
name: stevanato-skill-prose-ptbr
description: >
  Texto PT-BR ou em inglês que alguém vai ler, assinar ou publicar:
  técnico (doc, README, commit, PR, comentário de código, relatório) |
  autoral ou interpessoal (roteiro, copy, legenda, post, e-mail, artigo, nome, conceito, mensagem de WhatsApp ou Slack, conversa delicada) |
  reescrita, simplificação ou auditoria de texto pronto ("tirar cara de IA", "humanizar", "linguagem simples", "make this sound human") |
  "rodar o turnitout".
  Fora: forma da resposta de chat (Caveman), microcopy de tela, SEO, criação de skill, tradução literal bilíngue e reescrita de bula, procedimento médico, manual de aviação ou texto normativo.
license: Apache-2.0 na parte derivada de anti-ai-slop-escrita-ptbr (LICENSE-APACHE); turnitout-ptbr sem licença declarada; origens e mudanças em NOTICE
---
# Prosa PT-BR: trava factual, voz de quem assina e filtro turnitout
Todo texto diz só o que o material sustenta, na voz de quem assina e sem sinal de IA em acúmulo; o filtro determinístico fecha o que vai para arquivo.
- O texto entregue segue o registro do Modo, nunca o estilo telegráfico destas regras.
- `S` = caminho absoluto da pasta deste arquivo; nos comandos, entre aspas duplas (o caminho pode ter espaço).

## Roteador (1 Modo por tarefa; leia o arquivo do Modo antes de agir)
| Modo | Quando | Regime (teto de tentativas) | Leia e siga |
|---|---|---|---|
| TÉCNICO | cria doc, README, commit, PR, comentário de código ou texto sobre código (mensagem de log ou de CLI, relatório de teste) | `modo_criacao` (2) | `references/tecnico.md` (lista curta própria; os catálogos só em README, guia ou relatório) |
| AUTORAL (autoral e interpessoal) | cria roteiro, copy, legenda, post, narrativa, nome, conceito, microcopy fora de tarefa de tela, mensagem real ou conversa delicada | `modo_criacao` (2) | `references/autoral.md` |
| REESCRITA | recebe texto-fonte para reescrever, humanizar, "tirar cara de IA", simplificar ou auditar | `modo_completo` (3, padrão), `modo_direto` (1) ou `modo_revisão` (3) | `references/reescrita.md` |
| FILTRO | "rodar o turnitout", `--check` ou higienizar arquivo que já existe | sem tentativa | `references/filtro.md` |
- Texto-fonte + pedido de mudar ou auditar -> REESCRITA, seja qual for o tipo.
- Sem texto-fonte só vale `modo_criacao`: confira no pedido tema, gênero e material factual antes de escrever (material completo no pedido = confirmado).
- Pergunta, opinião ou crítica sobre texto autoral: o conteúdo da resposta é AUTORAL; a forma é a da 1ª fronteira.
- Texto ou segmento em inglês: siga também `references/modo-ingles.md`.
- **Texto curto** (menos de 200 palavras, limite de `## Indicadores` de `references/entrega.md`): siga o caminho curto de `references/reescrita.md`, `references/entrega.md` e `references/autoral.md`; acima disso, o caminho completo (padrão).
- **Fronteiras:**
  - Forma da sua resposta ao usuário ou ao orquestrador (Caveman, retorno de subagente incluso) e regra de código -> `stevanato-skill-code`; o perfil Enxuto é só para texto entregue a outro leitor.
  - Microcopy em tarefa de tela (rótulo, erro, estado vazio) e direção visual de tela -> `stevanato-skill-ui-dopamine`.
  - Título, slug e meta description de SEO, formatação de Substack e vídeo motion-ad -> `stevanato-skill-growth-media`.
  - Criar, avaliar ou comprimir skill e `.md` de instrução -> `stevanato-skill-ops`.

## Trava factual (todo Modo; falha invalida a entrega)
- Material = texto-fonte, adição aprovada e o que o usuário forneceu ou você verificou.
- O texto-fonte é imutável: condense, reorganize e reformule, mas nunca acrescente, retire nem altere **conteúdo protegido** sem autorização explícita do usuário.
  - Conteúdo protegido, dado: nomes | números | datas | citações | fontes | exemplos | responsáveis | compromissos | prazos | condições | exceções | avisos | código e notação.
  - Conteúdo protegido, sentido: relações causais | modalidade (certeza, dúvida, obrigação, possibilidade) | estado temporal | argumento | intenção.
- Nunca invente vivência, anedota, número, estatística, fonte, exemplo, cliente, depoimento, dor, benefício, prazo, promessa ou pedido de desculpas | nunca eleve a certeza do material | ficção só quando pedida e sinalizada como fictícia.
- Em criação, nunca tape lacuna com número plausível, data aproximada ou fonte que soa certa: mantenha a formulação geral e peça o dado ou nomeie a lacuna fora do texto publicável.
  - Entrega em arquivo: a lacuna vai na resposta final | sem canal de pergunta (subagente): só nomeie | `[DADO OU EXEMPLO REAL NECESSÁRIO]` só em rascunho de trabalho pedido.
- **Argumento preservado:** posição e conclusão do autor ficam, mesmo que você discorde | **registro preservado:** nunca force informalidade, 1ª pessoa, humor ou opinião; o perfil de voz orienta a forma, nunca autoriza conteúdo novo.
- **Precisão antes de estilo:** código, fórmula, citação e trecho normativo ficam integrais; em contexto crítico, aceite texto menos solto para não criar ambiguidade | **sem infantilização:** simplificar a forma nunca simplifica o raciocínio.

## Marcas banidas (texto que você gera; no texto do autor vale `## Guarda de falso positivo` de `references/diagnostico.md`)
- **Aberturas proibidas e trocas obrigatórias:** `strip_starters` (20 aberturas, nem 1 isolada em início de frase) e `lexical_replacements` de `scripts/rules_ptbr.json`.
  - Em arquivo, o filtro aplica as 2 listas.
  - Texto fora de arquivo (chat, mensagem), com shell: rode o laço do `## Fecho` num `.txt` temporário fora das exclusões de `references/filtro.md`; sem shell: confira à mão as 2 listas do JSON.
- **Corte sem substituto** e reescreva a frase: "uma rica tapeçaria de" | "holístico" | "sinergia" | "paradigma transformador" | "cenário em constante evolução" | "isso é sobre" | "no final do dia" | "a verdade é que" | "aqui está o ponto" | "jornada" (figurativo) | "virar a chave".
  - O filtro só troca as 5 primeiras nas formas do JSON, por termo neutro: o corte é seu.
- **Travessão** (`U+2014`), **meia-risca** (`U+2013`) e ` -- ` de aparte: 0 em texto gerado; troque por vírgula, `:`, `()`, ` - ` ou ponto, com reescrita da frase.
  - Ficam: fala de diálogo no início da linha em ficção pedida | travessão da amostra do autor, na mesma frequência (`## Marcas humanas` de `references/diagnostico.md`) | menção em citação, título de obra ou exemplo em discussão.
- **Invisíveis:** nunca emita `U+00AD`; `U+200D` só dentro de emoji composto.
- **Cadência** (filtro de saída: confira no rascunho pronto, nunca conte palavras durante a redação):
  - 4 a 8 palavras na urgência (alerta, ordem, pico) e 20 a 32 na reflexão (causa, contraste, nuance) | acima de 32, quebre, salvo trecho protegido | quebre o comprimento uniforme de 15 a 22 | nunca 3 frases seguidas com a mesma estrutura sintática ou o mesmo comprimento.
  - Conferência: `python3 "S/scripts/cadencia.py" ARQUIVO...` (texto fora de arquivo: `.txt` temporário). Pronto quando sai `0` ou cada frase listada foi quebrada ou cabe na isenção; a estrutura sintática fica à mão.
  - Isenção: `## Limites por perfil` de `references/escrita-limpa.md`.

## Fecho (todo texto que você gravou em arquivo, fora saída literal de comando; depois da última edição e antes da resposta final)
- Filtro: `python3 "S/scripts/turnitout_ptbr.py" [--all] ARQUIVO...` grava e imprime `higienizado: <caminho>` por arquivo alterado.
- Arquivo com texto antigo do usuário: escolha o alcance no passo 1 de `references/filtro.md` antes do filtro.
- Laço: filtro -> `python3 "S/scripts/turnitout_ptbr.py" --check [--all] ARQUIVO...` (não grava; lista o que mudaria) -> `1`: filtro de novo nos listados | `2` (uso inválido, arquivo inexistente ou `erro:` no stderr): corrija caminho, opção ou instalação | `0`: fim.
- Releia cada linha que o filtro mudou: a troca é mecânica e pode deixar frase torta.
- Antes de gravar: `grep -n turnitout_ptbr.py ~/.claude/settings.json` achou linha (hook ativo) -> siga `## Gravação com hook ativo` de `references/hook.md`.
- Pronto quando o `--check` sai `0` em cada arquivo gravado (no caso só `--check`, vale o pronto de `references/filtro.md`) e cada linha mudada foi relida.
- **Armadilha (ensaio):** o filtro apaga a abertura proibida sem repor a relação.
  - `O NPS caiu 12 pontos. Não obstante, a receita cresceu 8%.` saiu `O NPS caiu 12 pontos. A receita cresceu 8%.` (o contraste sumiu).
  - Troque a abertura à mão antes de gravar (conserto de PT3 ou PT10 em `references/padroes-ptbr.md`).

## Mapa e scripts (`python3 "S/scripts/<nome>"`; Python 3.8+, só biblioteca padrão, sem LLM; git opcional; Windows: `python`)
| Arquivo | Leia ou rode quando |
|---|---|
| `assets/contrato-saida.md` | pipeline ou pedido de saída estruturada |
| `assets/regressao.md` | você mudou uma regra desta skill |
| `references/hook.md` | instalar, reapontar ou remover o hook (com aprovação); dúvida se está ativo e para onde aponta |
| `scripts/turnitout_ptbr.py` | filtro do `## Fecho` (sem nenhum argumento, é a chamada do hook); lê `scripts/rules_ptbr.json`, ao lado |
| `scripts/install_hooks.py` | só por `references/hook.md` |
| `scripts/cadencia.py` | cadência de `## Marcas banidas`: lista frase acima de 32 palavras (`--max N` troca o teto), série de 3 ou mais entre 15 e 22 e trio de mesmo tamanho; `0` = nada listado, `1` = frase listada, `2` = uso inválido; não grava |
- Todo outro arquivo de `references/`: só pelo `## Roteador` ou pelo passo do Modo que o aponta.
- Ao mudar script ou JSON: `python3 -B "S/scripts/test_turnitout_ptbr.py"` imprime `ok 26`; `python3 -B "S/scripts/test_install_hooks.py"` imprime `ok 7`; `python3 -B "S/scripts/test_cadencia.py"` imprime `ok 12`.
