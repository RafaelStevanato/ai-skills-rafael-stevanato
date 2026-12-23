---
name: stevanato-skill-prose-ptbr
description: >-
  Texto PT-BR ou inglês. Crie texto técnico (doc, commit, PR), autoral ou interpessoal.
  Reescreva, simplifique ou audite texto ("cortar clichês", "linguagem simples", "humanizar", "tirar cara de IA", "make this sound human"). Use para "rodar o turnitout".
  Exclua tom do chat, microcopy de tela, SEO, skills, tradução literal e reescrita normativa ou de segurança crítica.
license: Apache-2.0 na parte derivada de anti-ai-slop-escrita-ptbr (LICENSE-APACHE); turnitout-ptbr sem licença declarada; origens e mudanças em NOTICE
---
# Prosa PT-BR
Preserve o que o material sustenta na voz de quem assina. Nunca leve o estilo telegráfico destas regras ao texto.

## Roteador
Escolha a primeira linha aplicável. Leia só o modo indicado e as seções acionadas.
| Modo | Pedido | Leia |
|---|---|---|
| FILTRO | Só higienizar arquivo, turnitout ou `--check` | `references/filtro.md` |
| REESCRITA | Mudar ou auditar texto-fonte de qualquer gênero | `references/reescrita.md` |
| TÉCNICO | Criar doc, README, commit, PR, comentário, relatório, log ou mensagem de CLI | `references/tecnico.md` |
| AUTORAL | Criar roteiro, copy, legenda, post, narrativa, nome, conceito, microcopy fora de tela ou mensagem. Opinar ou responder sobre texto autoral | `references/autoral.md` |
- Notas para nova peça -> criação. Revisão das próprias notas ou auditoria de padrões -> REESCRITA. Opinião ou crítica sem editar -> interação em AUTORAL.
- Criação (`modo_criacao`, até 2 tentativas) exige tema, gênero e fatos. Pedido completo já confirma os três.
- Texto curto = menos de 200 palavras. Use o caminho curto só nas condições do modo. Na dúvida ou a partir de 200, use o completo.
- Segmento em inglês -> `references/modo-ingles.md`. Pipeline ou saída estruturada -> `assets/contrato-saida.md`.
- Tela -> `stevanato-skill-ui-dopamine`. SEO (título, slug, meta description), Substack e vídeo motion-ad -> `stevanato-skill-growth-media`.
- Skill ou `.md` de instrução -> `stevanato-skill-ops`. Código -> `stevanato-skill-code`. Caveman do kernel rege o chat e os subagentes. Enxuto só para outro leitor.
- Preserve autoria, falas, emoções e termos aprovados. Não transforme proposta em promessa nem sequência em causa. A amostra nunca fornece fatos novos.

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

## Clichês de IA
- Não escreva iscas de atenção. Corte até uma ocorrência isolada, inclusive no meio do texto ou entre cortes. Julgue a função da passagem inteira, mesmo que as palavras mudem.
- Vete o mistério fabricado. Se a frase só planta um objeto, nome ou detalhe para prometer importância, leve o detalhe à cena em que ele faz diferença. Preserve o suspense da ação.
- Corte a ordem de lembrar ("guarda essa informação", "guarda pra depois", "isso volta") e a promessa de revelação. Retome o detalhe quando ele tiver consequência.
- Corte a exclusividade inventada ("quase ninguém nota isso", "quase ninguém sabe disso", "quase ninguém parou pra olhar"). Mostre o que aconteceu.
- Revise a sequência inteira. Corte a fórmula que se repete entre blocos mesmo quando cada frase isolada soa natural. Preserve a prioridade do autor na abertura, no tempo dedicado e no fecho.
- Leia `references/cliches.md` em AUTORAL e REESCRITA. Nos demais Modos, consulte ao encontrar apelo à atenção, reação presumida ou dúvida entre isca e uso legítimo.
- Preserve instrução útil, dado de alcance comprovado e citação literal. Se a alegação for a própria tese, aplique a trava factual.

## Marcas banidas
- Frase nova sem itens de `references/palavras-banidas.md` (TÉCNICO segue seu alcance). Preserve uso literal ou técnico, citação, nome próprio, título de obra, termo aprovado, exemplo em discussão e conector jurídico exigido. No original use a guarda do caminho escolhido.
- Aplique `strip_starters` (20 aberturas, nem 1 isolada no início da frase) e `lexical_replacements` de `scripts/rules_ptbr.json`. Corte antes do filtro o que exige reescrita sem substituto.
- Revise à mão flexões, calques, tríade artificial, falsa faixa, pergunta autorrespondida ou retórica na abertura, negação encenada e gerúndio final. Retire generalidades com "mundo", "cenário" ou "era". Preserve "Era terça-feira".
- Troque adjetivo decorativo por dado real ou corte. Preserve a avaliação atribuída, a opinião, o sentido técnico, o contraste real, a pergunta útil e o pedido intencional.
- Zere travessão (`U+2014`), meia-risca (`U+2013`) e ` -- ` de aparte. Reescreva com vírgula, `:`, `()`, ` - ` ou ponto. Nunca emita `U+00AD`. Use `U+200D` só em emoji composto.
- Preserve fala em início de linha na ficção pedida, travessão da amostra na mesma frequência e menção em citação, título ou exemplo em discussão.
- Só no rascunho pronto, confira a cadência. Use 4 a 8 palavras na urgência e 20 a 32 na reflexão. Quebre acima de 32, salvo trecho protegido. Quebre sequência uniforme de 15 a 22. Nunca repita comprimento nem estrutura sintática 3 vezes seguidas.
- Em dúvida ou desvio de cadência consulte as isenções do perfil em `## Limites por perfil` de `references/escrita-limpa.md`.

## Fecho
- Só auditoria do filtro -> pare no resultado de `--check` pelo passo 2 de `references/filtro.md`. As correções abaixo só valem para redação ou edição autorizada.
- `S` = pasta absoluta desta skill entre aspas duplas. Python 3.8+ stdlib (Windows `python`), git opcional.
- Em 1 lote por candidata, rode `python3 "S/scripts/cadencia.py" --catalogo ARQUIVO...` antes de filtrar. `--max N` troca o teto. Leia só as linhas sinalizadas nas 11 seções e equivalentes. Os achados são pistas, nunca prova de autoria nem ordem de troca.
- Pule saída literal de comando.
- Antes de gravar, siga `references/filtro.md`. Sem arquivo, use `.txt` temporário UTF-8 até 2.000.000 bytes fora de git, skills e pastas `.claude`, `.codex`, `.gemini`, `.agents`. Verifique sem gravar com `python3 "S/scripts/turnitout_ptbr.py" --check [--all] ARQUIVO...`.
- `0` limpo, `1` achados, `2` erro de uso, arquivo ou instalação. Nunca aplique troca sem conferir sentido. Revalide só o alterado. Sem shell, em exclusão (`turnitout: off`) ou saída cortada, confira JSON, catálogo e cadência à mão. Nunca declare execução sem prova.
- Pronto quando cada achado foi corrigido ou tem isenção demonstrável e a candidata passou pela trava factual. Em falha, respeite o teto do regime.
- Instalar, reapontar ou remover hook (só com aprovação), ou conferir se está ativo -> `references/hook.md`.
- Manutenção (`python3 "S/scripts/<nome>"`). Mudou regra -> `assets/regressao.md`. Script ou JSON -> rode só o teste afetado, `python3 -B "S/scripts/test_turnitout_ptbr.py"`, `python3 -B "S/scripts/test_install_hooks.py"` ou `python3 -B "S/scripts/test_cadencia.py"`. Espere `ok N`.
