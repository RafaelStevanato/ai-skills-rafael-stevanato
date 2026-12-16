---
name: stevanato-skill-prose-ptbr
description: >-
  Texto em PT-BR ou inglês para escrever, reescrever, simplificar ou revisar.
  Use em roteiro, copy, legenda, post, artigo, nome, conceito, e-mail, WhatsApp, Slack e conversa delicada.
  Inclui doc, README, commit, PR, comentário de código, relatório e pedidos como "tirar cara de IA", "humanizar",
  "cortar clichês", "linguagem simples", "make this sound human" e "rodar o turnitout".
  Exclua resposta comum de chat, tela, SEO, criação de skill, tradução literal bilíngue e reescrita normativa ou de segurança crítica.
license: Apache-2.0 na parte derivada de anti-ai-slop-escrita-ptbr (LICENSE-APACHE); turnitout-ptbr sem licença declarada; origens e mudanças em NOTICE
---
# Prosa PT-BR
Escreva na voz de quem assina. Reserve o estilo telegráfico destas regras para as instruções.
- Substitua `S` pelo caminho absoluto desta pasta, entre aspas duplas. Use Python 3.8+ com biblioteca padrão (`python` no Windows). Git é opcional.

## Roteador
Escolha 1 Modo pelo trabalho pedido. Leia o arquivo indicado antes de agir. O número entre parênteses limita as tentativas.
| Modo | Quando | Regime | Leia |
|---|---|---|---|
| FILTRO | Rodar o turnitout, usar `--check` ou higienizar arquivo sem reescrita editorial | sem tentativa | `references/filtro.md` |
| REESCRITA | Mudar ou auditar texto-fonte de qualquer gênero, inclusive técnico | `modo_completo` (3, padrão), `modo_direto` (1) ou `modo_revisão` (3) | `references/reescrita.md` |
| TÉCNICO | Criar doc, README, guia, commit, PR, comentário, mensagem de log ou de CLI, relatório de teste | `modo_criacao` (2) | `references/tecnico.md` |
| AUTORAL | Criar roteiro, copy, post, legenda, narrativa, nome, conceito, mensagem, microcopy avulsa ou outro texto autoral | `modo_criacao` (2) | `references/autoral.md` |
- Notas para criar uma peça nova -> criação. Pedido de revisar a redação das próprias notas -> REESCRITA.
- Opinião ou crítica criativa sem edição -> interação em AUTORAL. Auditoria de padrões -> REESCRITA.
- Texto curto = menos de 200 palavras. Aplique os atalhos do Modo e de `references/entrega.md` sem dispensar a revisão de clichês.
- Trecho em inglês -> leia também `references/modo-ingles.md`.
- **Fronteiras**
  - Forma da resposta de chat ou do retorno ao orquestrador (Caveman) e regra de código -> `stevanato-skill-code`. Reserve o perfil Enxuto ao texto para outro leitor.
  - Microcopy e direção visual em tarefa de tela -> `stevanato-skill-ui-dopamine`.
  - Título, slug e meta description de SEO, formatação de Substack e produção de motion-ad -> `stevanato-skill-growth-media`.
  - Criar, avaliar ou comprimir skill e `.md` de instrução -> `stevanato-skill-ops`.

## Trava factual
- Use como material o texto-fonte, os dados fornecidos ou verificados e as adições aprovadas. Mantenha o original intacto para comparar.
- Preserve nomes, números, datas, exemplos, fontes, responsáveis, compromissos, prazos, condições, exceções e avisos ao condensar ou reorganizar.
- Preserve intenção, argumento, autoria, causa, tempo e modalidade. Não transforme proposta em compromisso nem sequência em causa.
- Mantenha literais os termos aprovados, citações, código, fórmulas, notação e trechos normativos. Mude conteúdo protegido só com autorização explícita.
- Nunca invente experiência, fala, cliente, estatística, exemplo, emoção, dor, benefício, promessa ou desculpa. Sinalize a ficção quando pedida.
- Sem dado, mantenha só o que o material sustenta. Indique a lacuna fora da peça ou peça o dado se ele impede a entrega. Sem interlocutor, só indique a lacuna.
- Em arquivo, informe a lacuna na resposta final. Use `[DADO OU EXEMPLO REAL NECESSÁRIO]` só em rascunho de trabalho pedido.
- Simplifique a redação sem empobrecer o raciocínio. A amostra de voz orienta a forma, nunca fornece fatos novos.

## Clichês de IA
- Não escreva iscas de atenção. Corte até uma ocorrência isolada, inclusive no meio do texto ou entre cortes. Julgue a função da passagem inteira, mesmo que as palavras mudem.
- Corte a ordem de lembrar ("guarda essa informação", "guarda pra depois", "isso volta") e a promessa de revelação. Retome o detalhe quando ele tiver consequência.
- Corte a exclusividade inventada ("quase ninguém nota isso", "quase ninguém sabe disso", "quase ninguém parou pra olhar"). Mostre o que aconteceu.
- Leia `references/cliches.md` em AUTORAL e REESCRITA. Nos demais Modos, consulte ao encontrar apelo à atenção, reação presumida ou dúvida entre isca e uso legítimo.
- Preserve instrução útil, dado de alcance comprovado e citação literal. Se a alegação for a própria tese, aplique a trava factual.

## Marcas banidas
- Confira `strip_starters` (nenhuma em início de frase) e `lexical_replacements` de `scripts/rules_ptbr.json`. Em trecho do autor, aplique a guarda de `references/diagnostico.md`.
- Corte sem substituto e refaça a frase quando encontrar estes clichês, mesmo que o filtro ofereça termo neutro.
  - "uma rica tapeçaria de" | "holístico" | "sinergia" | "paradigma transformador" | "cenário em constante evolução"
  - "isso é sobre" | "no final do dia" | "a verdade é que" | "aqui está o ponto" | "jornada" (figurativo) | "virar a chave"
- Reescreva apartes com ponto, vírgula, parênteses, `:` ou ` - `. Elimine travessão (`U+2014`), meia-risca (`U+2013`) e ` -- `.
- Preserve diálogo no início da linha em ficção pedida, travessão da amostra do autor na mesma frequência, citação, título de obra e exemplo em discussão.
- Nunca emita `U+00AD`. Use `U+200D` só dentro de emoji composto.
- **Cadência** após a redação
  - Mire 4 a 8 palavras na urgência e 20 a 32 na reflexão. Divida acima de 32, salvo trecho protegido. Consulte isenções em `## Limites por perfil` de `references/escrita-limpa.md`.
  - Quebre séries uniformes de 15 a 22 palavras e trios de mesmo tamanho ou estrutura. Confira a sintaxe à mão.
  - Rode `python3 "S/scripts/cadencia.py" ARQUIVO...` (`--max N` troca o teto). O script só lê. Saída `0` sem alertas, `1` com frases para revisar, `2` em uso inválido.
  - Pronto quando cada alerta foi corrigido ou tem isenção aplicável.

## Fecho
- No Claude Code, confira o hook por `references/hook.md` antes de gravar. Em arquivo com texto antigo do usuário, escolha o alcance no passo 1 de `references/filtro.md`.
- Em texto para chat ou mensagem, use um `.txt` temporário fora das exclusões de `references/filtro.md`. Sem shell, confira o JSON e a cadência à mão e dispense os comandos.
- Para só conferir ou preservar marcas do autor, siga `references/filtro.md` sem gravar.
- Após a última edição autorizada, rode `python3 "S/scripts/turnitout_ptbr.py" [--all] ARQUIVO...`. Pule saída literal de comando. O filtro grava e imprime `higienizado: <caminho>` por arquivo alterado.
- Confira com `python3 "S/scripts/turnitout_ptbr.py" --check [--all] ARQUIVO...`. Em `1`, repita nos listados. Em `2`, corrija caminho, opção ou instalação (`erro:` no stderr).
- Releia cada linha alterada. Pronto quando `--check` sai `0` e a revisão editorial passou. Na conferência sem gravação, vale o critério de `references/filtro.md`.
- **Armadilha observada**. `O NPS caiu 12 pontos. Não obstante, a receita cresceu 8%.` saiu `O NPS caiu 12 pontos. A receita cresceu 8%.` O contraste sumiu.
  - Preserve a relação antes de gravar com PT3 ou PT10 de `references/padroes-ptbr.md`.

## Apoio sob demanda
| Quando | Leia ou rode |
|---|---|
| Pipeline ou saída estruturada | `assets/contrato-saida.md` |
| Mudança de regra | `assets/regressao.md` |
| Instalar, reapontar ou remover hook com aprovação | `references/hook.md` antes de `scripts/install_hooks.py` |
| Mudança em script ou JSON | Rode só o teste afetado. Use `python3 -B "S/scripts/test_turnitout_ptbr.py"`, `python3 -B "S/scripts/test_install_hooks.py"` ou `python3 -B "S/scripts/test_cadencia.py"`. Confira `ok N`. |
