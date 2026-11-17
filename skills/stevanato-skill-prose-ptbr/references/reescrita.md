# Modo REESCRITA: procedimento para reescrever, humanizar, simplificar ou auditar um texto-fonte (leia quando o Modo é REESCRITA)
- O alvo é texto melhor, não resultado de detector: nunca tente enganar detector, nunca garanta que uma ferramenta de detecção vai classificar o resultado como humano e nunca prometa resultado em benchmark (nenhuma avaliação publicada comprova o desempenho em PT-BR).
- Leia antes do passo 5: `references/palavras-banidas.md` (item que frase gerada nunca usa) e, fora de texto curto (`## Roteador` do `SKILL.md`), `references/escrita-limpa.md` (limites de toda frase reescrita).
## Regimes
- `modo_completo` (padrão): pedido comum de humanização -> texto final + resumo das mudanças (padrões corrigidos e ressalvas).
- `modo_direto`: fluxo automatizado ou pedido de rapidez -> texto final + relatório sintético com o estado final.
- `modo_revisão`: auditoria de texto produzido por outro agente -> texto final + diagnóstico + relatório detalhado, com ressalvas.
- Nos 3, em conversa: o texto primeiro, o relatório depois; nota e indicadores só nas condições de `## Nota` e `## Indicadores` de `references/entrega.md`.
- O regime define só o nível do relatório e o teto de tentativas (números no `## Roteador` do `SKILL.md`); nunca altera o que `## Trava factual` do `SKILL.md` protege.
- Fixe o regime na triagem: o que o usuário escolheu, senão o que o pedido indica (linhas acima), senão `modo_completo`; o passo 4 só escala para `modo_revisão` quando não houve escolha e há 5 ou mais sinais de peso 3.
- Texto-fonte com mais de 500 palavras: trabalhe por blocos semânticos e faça 1 verificação global depois de recompor o texto.
## 1. Triagem
- Confirme que há texto-fonte: texto, notas ou transcrição a reescrever. Sem ele o Modo não é REESCRITA: volte ao `## Roteador` do `SKILL.md`.
- **Fora de escopo** (não reescreva): bula, procedimento médico, manual de aviação e outro texto de segurança crítica | texto normativo (contrato, lei ou cláusula que é a própria referência; o perfil Jurídico só serve a comentário, resumo e peça autoral) | tradução literal bilíngue e conteúdo avaliado por correspondência exata. Explique o risco; revisão superficial só se segura e autorizada pelo usuário.
- Texto técnico: marque antes de tudo os trechos que entram literais (lista do passo 1 de `references/tecnico.md`).
- Pronto quando há texto-fonte, a tarefa está no escopo, cada trecho protegido está marcado e o regime está fixado.
## 2. Inventário e perguntas
- Inventarie as proposições do texto-fonte antes de editar; em texto curto (`## Roteador` do `SKILL.md`), de cabeça.
- Mais de 1 texto-fonte, compromisso complexo, notas, transcrição, rascunho de IA ou lacuna essencial -> leia `references/inventario.md` (campos, base de notas, perguntas de lacuna). Pergunte ao usuário só como `## Perguntas de lacuna` desse arquivo manda.
- Pronto quando cada proposição protegida está no inventário e nenhuma lacuna essencial está sem destino: pergunta respondida | lacuna nomeada no relatório.
## 3. Perfil
- Escolha o perfil de voz por `## Seleção` de `references/perfis-voz.md`.
- Perfil com arquivo próprio -> leia-o antes do passo 5: Português simplificado (pedido de "simplificar" ou "linguagem simples") -> `references/portugues-simplificado.md` | Assertivo, Enxuto ou Resumo -> `references/perfis-consumo.md`.
- Pronto quando 1 perfil de voz (ou a voz neutra) está fixado e o arquivo próprio dele, se existe, foi lido.
## 4. Diagnóstico
- Percorra `## Sinais` de `references/diagnostico.md` contra o texto-fonte.
- Conte os sinais de peso 3 e aplique a regra de `## Regimes`.
- Texto curto (`## Roteador` do `SKILL.md`): diagnostique só por acúmulo: marque os sinais que você acha, sem percorrer as 26 linhas, e conte esses.
- Pronto quando as 26 linhas estão marcadas (texto curto: os sinais achados, contados) e a escala para `modo_revisão` foi conferida.
## 5. Remoção
- Para cada categoria com ✓, leia o catálogo que `## Sinais` de `references/diagnostico.md` aponta e aplique o conserto do padrão. Nunca leia todos os catálogos de antemão.
- Abra outro catálogo só com sinal novo, dúvida de classificação ou sobreposição entre categorias.
- `modo_revisão`: leia sempre `references/padroes-linguagem.md` e `references/padroes-ptbr.md`.
- Catálogo nunca vence a trava factual: descarte o conserto ou a troca que exige informação ausente do texto-fonte.
- Pronto quando cada sinal com ✓ recebeu a ação da sua linha (conserto no texto ou registro no relatório) e nenhuma proposição nova entrou.
## 6. Restauração de especificidade
- Restaure precisão e ritmo onde o texto os perdeu:
  - Metáfora morta -> corte ou recupere imagem já presente no texto-fonte: "Ponto de inflexão" -> a mudança concreta que o texto-fonte já informa.
  - Termo genérico -> recupere o vocabulário de domínio disponível: "Impacto positivo" -> "queda no churn", só se o texto-fonte diz que o churn caiu.
  - Molde previsível -> reorganize o fluxo: exemplo -> contexto -> tese, sem mudar a relação entre eles.
  - Abstração excessiva -> concretize só com informação disponível: "Muitas pessoas sofrem" -> "Muita gente passa por isso".
  - Ritmo monótono -> cadência de `## Marcas banidas` do `SKILL.md`.
- Concretude que o texto-fonte não traz -> mantenha a formulação honesta e anote no relatório: `⚠️ Falta um dado ou exemplo real para tornar este trecho mais concreto.`
- Pronto quando cada troca deste passo aponta o trecho do texto-fonte que a sustenta ou virou a anotação acima.
## 7. Voz
- Aplique só os recursos que o perfil de voz ativo permite: `## Perfis` de `references/perfis-voz.md` ou o arquivo próprio do perfil. Com amostra do autor: `## Calibração por amostra` de `references/perfis-voz.md`.
- Texto-fonte que é roteiro, copy, legenda, post, nome ou mensagem real: siga a linha do formato em `## Formatos` de `references/autoral.md`, sem conteúdo novo.
- Pronto quando nenhum recurso de voz da candidata está fora do que o perfil permite.
## 8. Guarda
- Rode `## Guarda de falso positivo` e `## Marcas humanas` de `references/diagnostico.md` sobre os sinais com ✓ e sobre a candidata.
- Marca humana que a candidata padronizou -> volte à forma do texto-fonte.
- Pronto quando a guarda passou por cada sinal com ✓ e a candidata não padronizou nenhuma marca humana.
## 9. Verificação e entrega
- Siga `references/entrega.md` em toda candidata.
- **Armadilha (reproduzida em ensaio):** gravada em arquivo, a reescrita passa pelo filtro, que não distingue frase do autor de frase gerada: ele apagou o "Além disso, " isolado do autor e trocou o travessão que a guarda mandou manter.
  - Releia cada linha que o filtro mudou contra `## Marcas humanas` de `references/diagnostico.md`.
  - Marca a manter no arquivo: chamada só `--check` (passo 1 de `references/filtro.md`) e conserto à mão só nas frases geradas.
  - Hook ativo (o `Write` já troca a marca): entregue a reescrita fora de arquivo ou peça ao usuário aprovação para `turnitout: off`.
- Pronto quando `references/entrega.md` fecha em `concluida`, `melhor_resultado` ou `reprovada_trava_factual` e o relatório está no nível do regime.
