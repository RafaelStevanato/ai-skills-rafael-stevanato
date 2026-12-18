# REESCRITA
Revise o efeito da frase. Nunca infira autoria, tente enganar detector nem prometa classificação humana ou resultado de benchmark.

## Regimes
- Fixe a escolha do usuário ou infira do pedido. Padrão `modo_completo` (até 3) com resumo das mudanças, padrões e ressalvas.
- Rapidez ou automação -> `modo_direto` (1) com relatório sintético e estado final.
- Auditoria de outro agente -> `modo_revisão` (até 3) com diagnóstico, relatório detalhado e ressalvas.
- Só sem escolha explícita, escale para `modo_revisão` ao achar 5 ou mais sinais de peso 3.
- Entregue primeiro o texto, depois o relatório. Pedido de só o texto -> omita perfil e relatório da resposta. Nunca oculte alerta factual obrigatório.
- Em auditoria sem edição, informe achados, motivo e correção sugerida sem alterar o original. Pare no passo 5.
- Nota só a pedido ou com `limiar`. Indicadores só a pedido. Consulte `## Nota` ou `## Indicadores` de `references/entrega.md` conforme o caso.

## 1. Triagem
- Sem original, notas ou transcrição -> volte ao `## Roteador` do `SKILL.md`.
- Nunca reescreva bula, procedimento médico, manual de aviação ou outro texto de segurança crítica.
- Barre texto normativo (contrato, lei ou cláusula de referência), tradução literal bilíngue e avaliação por correspondência exata. Jurídico só para comentário, resumo ou peça autoral.
- Explique o risco. Faça revisão superficial só se segura e autorizada. Em pipeline bloqueado, use `entrada_invalida`.
- Pronto quando há texto elegível e o regime está definido.

## 2. Inventário
- Antes de editar, marque cada proposição protegida. Em texto curto, de cabeça. Em texto técnico, marque os literais do passo 1 de `references/tecnico.md`.
- Mais de 1 fonte, compromisso complexo, notas, transcrição, rascunho de IA ou lacuna essencial -> `references/inventario.md`. Pergunte só por `## Perguntas de lacuna`.
- Acima de 500 palavras, trabalhe por blocos semânticos e confira o conjunto após recompor.
- Pronto quando toda lacuna essencial tem resposta ou lugar no relatório.

## Caminho curto
- Só mensagem pessoal curta em PT-BR, 1 fonte completa, WhatsApp inequívoco (até 100 palavras com gíria, fragmento ou abreviação, ou perfil explícito).
- Auditoria, dúvida, conflito, fonte duvidosa, nota, métricas, `limiar`, compromisso complexo, `modo_revisão` ou perfil distinto -> passo 3. Preserve a trava nos dois caminhos.
- Tome o original como amostra. Preserve gíria, abreviação, regionalismo, contração, fragmento, humor, hesitação, ritmo, autocorreção, detalhe estranho e tensão. Não force norma culta, desculpa, promessa ou pedido novo.
- Calibre o pedido pela relação de poder. Preserve certeza, destinatário, prazo e condição. Nomeie o problema exato e peça cedo só o autorizado. Preserve cortesia, conectivo isolado, travessão da amostra e repetição deliberada. Correção, formalidade ou secura não provam IA.
- Aplique `references/cliches.md` até em frase isolada. Isca, outro sinal, dúvida de voz ou fonte a verificar -> passo 3, sem repetir o inventário. Sem sinais, corrija só o que dificulta o sentido ou foi pedido.
- Confira os itens 1, 2, 10, 11 e 13 (proposições nos 2 sentidos, apartes, guarda, clichês e termos banidos). Execute o `## Fecho` do `SKILL.md`. Falha, incerteza ou nova tentativa -> `## Tentativas` de `references/entrega.md` com o mesmo teto.
- Confira remoção, naturalidade, voz e legibilidade sem número. Sem falha nem melhoria útil, pare em `concluida`. Só no relatório permitido, registre `🎯 Tipo detectado: [tipo] → Perfil: [perfil]` e o resumo do regime, sem nota nem indicadores.

## 3. Perfil
- Leia `## Seleção` de `references/perfis-voz.md` e só o perfil ativo. Com amostra, aplique `## Calibração por amostra`. Siga o arquivo próprio indicado para Português simplificado, Assertivo, Enxuto ou Resumo.
- Pronto quando 1 perfil (ou voz neutra) e o registro de cada trecho estão definidos.

## 4. Diagnóstico
- Marque as 28 linhas de `## Sinais` de `references/diagnostico.md`. Em texto curto, registre só os achados. Confira fontes e iscas isoladas sempre.
- Leia `references/cliches.md` e separe pedido de atenção de alegação substantiva. Julgue cada sinal pela guarda antes de contar e preserve a redação que funciona.
- Pronto quando cada sinal tem trecho, função e destino e a contagem de peso 3 definiu o regime. Só isca sem conteúdo -> item 13 de `references/entrega.md`.

## 5. Remoção
- Fora de texto curto, aplique `references/escrita-limpa.md`. Leia em lote só as entradas pertinentes nas categorias com ✓. Outra entrada só com sinal novo, dúvida ou sobreposição.
- Em `modo_revisão`, leia sempre `references/padroes-linguagem.md` e `references/padroes-ptbr.md` inteiros.
- Em auditoria, encerre com os achados. Em edição, corte a menor unidade da isca. Releia as duas frases vizinhas e reconecte pergunta e resposta com o material.
- Pronto quando todo ✓ tem conserto ou registro no relatório. Descarte trocas que dependam de fato ausente.

## 6. Especificidade
- Corte metáfora morta ou restaure a imagem do original. Recupere a mudança concreta de "Ponto de inflexão". Troque "Impacto positivo" por "queda no churn" só se o texto-fonte informa essa queda.
- Abra pelo conflito, resultado ou pedido só se preservar ênfase e momento da descoberta. Em "Muitas pessoas sofrem", preserve alcance e intensidade, sem inventar vítima. Corrija ritmo pela cadência do `SKILL.md`.
- Pronto quando toda troca tem respaldo ou a formulação geral fica e o relatório traz `⚠️ Falta um dado ou exemplo real para tornar este trecho mais concreto.`

## 7. Voz
- Texto-fonte de roteiro, copy, legenda, post, nome ou mensagem real -> leia só a linha de `## Formatos` de `references/autoral.md`.
- Pronto quando todo recurso usado é permitido pelo perfil.

## 8. Guarda
- Aplique `## Guarda de falso positivo` e `## Marcas humanas` de `references/diagnostico.md` nos ✓ e na candidata. Restaure a voz do original onde houve padronização. Reveja iscas que voltam por sinônimo, pergunta ou quebra de linha.
- Pronto quando todo ✓ passou pela guarda e nenhuma marca humana se perdeu.

## 9. Entrega
- Siga Tentativas, Auditoria nos 2 sentidos e Verificação de `references/entrega.md` em toda candidata.
- Pronto quando há estado final e a entrega respeita o formato pedido e `## Regimes`.
