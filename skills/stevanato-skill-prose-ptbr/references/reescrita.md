# Modo REESCRITA: procedimento para reescrever, humanizar, simplificar ou auditar um texto-fonte (leia quando o Modo é REESCRITA)
- Revise o texto pelo efeito da frase, sem inferir autoria, tentar enganar detector ou prometer resultado em benchmark.
- Leia antes do passo 5: `references/palavras-banidas.md` (item que frase gerada nunca usa) e, fora de texto curto (`## Roteador` do `SKILL.md`), `references/escrita-limpa.md` (limites de toda frase reescrita).
## Regimes
- `modo_completo` (padrão): pedido comum de humanização -> texto final + resumo das mudanças (padrões corrigidos e ressalvas).
- `modo_direto`: fluxo automatizado ou pedido de rapidez -> texto final + relatório sintético com o estado final.
- `modo_revisão`: auditoria de texto produzido por outro agente -> texto final + diagnóstico + relatório detalhado, com ressalvas.
- Respeite o formato pedido. Pedido de só texto dispensa relatório. Em auditoria sem reescrita, entregue achados, motivo e correção sugerida sem alterar o original.
- Em conversa, separe o relatório do texto e mostre o texto primeiro. Nota e indicadores seguem `references/entrega.md`.
- O regime define só o nível do relatório e o teto de tentativas (números no `## Roteador` do `SKILL.md`); nunca altera o que `## Trava factual` do `SKILL.md` protege.
- Fixe o regime na triagem: o que o usuário escolheu, senão o que o pedido indica (linhas acima), senão `modo_completo`; o passo 4 só escala para `modo_revisão` quando não houve escolha e há 5 ou mais sinais de peso 3.
- Texto-fonte com mais de 500 palavras: trabalhe por blocos semânticos e faça 1 verificação global depois de recompor o texto.
## 1. Triagem
- Confirme que há texto-fonte: texto, notas ou transcrição a reescrever. Sem ele o Modo não é REESCRITA: volte ao `## Roteador` do `SKILL.md`.
- Recuse reescrita de bula, procedimento médico, manual de aviação, texto de segurança crítica, tradução literal bilíngue e conteúdo avaliado por correspondência exata.
- Preserve norma, contrato, lei ou cláusula que seja a própria referência. Reserve o perfil Jurídico para comentário, resumo e peça autoral. Explique o risco e limite a revisão superficial ao que for seguro e autorizado.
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
- Leia `references/cliches.md` e marque a isca mesmo isolada. Diferencie o pedido de atenção de uma afirmação sobre quem viu, sabia ou fez algo.
- Aplique `## Sinais` de `references/diagnostico.md` pelo tamanho do texto.
- Julgue cada sinal pela guarda de falso positivo antes de contar. Preserve a redação que já funciona.
- Pronto quando cada sinal tem trecho, função e destino e a contagem de peso 3 definiu se cabe escalar o regime. Se só houver isca sem conteúdo, siga o item 13 de `references/entrega.md`.
## 5. Remoção
- Leia só o catálogo indicado para cada categoria com ✓. Em auditoria sem edição, registre a ação recomendada e encerre com os achados.
- Corte a isca na menor unidade possível. Releia as duas frases vizinhas. Se o corte deixou uma pergunta sem resposta ou uma resposta sem pergunta, refaça a ligação com o material.
- Abra outro catálogo só com sinal novo, dúvida de classificação ou sobreposição entre categorias.
- `modo_revisão`: leia sempre `references/padroes-linguagem.md` e `references/padroes-ptbr.md`.
- Catálogo nunca vence a trava factual: descarte o conserto ou a troca que exige informação ausente do texto-fonte.
- Pronto quando cada sinal com ✓ recebeu a ação da sua linha (conserto no texto ou registro no relatório) e nenhuma proposição nova entrou.
## 6. Restauração de especificidade
- Restaure precisão e ritmo onde o texto os perdeu:
  - Metáfora morta -> corte ou recupere imagem já presente no texto-fonte: "Ponto de inflexão" -> a mudança concreta que o texto-fonte já informa.
  - Termo genérico -> recupere o vocabulário de domínio disponível: "Impacto positivo" -> "queda no churn", só se o texto-fonte diz que o churn caiu.
  - Molde previsível -> comece pelo trecho que já traz o conflito, o resultado ou o pedido, se a ordem preservar a ênfase e o momento da descoberta.
  - Abstração excessiva -> recupere o que a fonte especifica. Se ela só diz "Muitas pessoas sofrem", preserve o alcance e a intensidade. Não invente uma vítima.
  - Ritmo monótono -> cadência de `## Marcas banidas` do `SKILL.md`.
- Concretude que o texto-fonte não traz -> mantenha a formulação honesta e anote no relatório: `⚠️ Falta um dado ou exemplo real para tornar este trecho mais concreto.`
- Pronto quando cada troca deste passo aponta o trecho do texto-fonte que a sustenta ou virou a anotação acima.
## 7. Voz
- Aplique só os recursos que o perfil de voz ativo permite: `## Perfis` de `references/perfis-voz.md` ou o arquivo próprio do perfil. Com amostra do autor: `## Calibração por amostra` de `references/perfis-voz.md`.
- Texto-fonte que é roteiro, copy, legenda, post, nome ou mensagem real: siga a linha do formato em `## Formatos` de `references/autoral.md`, sem conteúdo novo.
- Pronto quando nenhum recurso de voz da candidata está fora do que o perfil permite.
## 8. Guarda
- Rode `## Guarda de falso positivo` e `## Marcas humanas` de `references/diagnostico.md` sobre os sinais com ✓ e sobre a candidata.
- Restaure a marca humana que a edição apagou. Verifique se a nova redação reintroduziu a mesma isca por sinônimo, pergunta ou quebra de linha.
- Pronto quando a guarda passou por cada sinal com ✓ e a candidata não padronizou nenhuma marca humana.
## 9. Verificação e entrega
- Siga `references/entrega.md` em toda candidata.
- **Armadilha (reproduzida em ensaio):** gravada em arquivo, a reescrita passa pelo filtro, que não distingue frase do autor de frase gerada: ele apagou o "Além disso, " isolado do autor e trocou o travessão que a guarda mandou manter.
  - Releia cada linha que o filtro mudou contra `## Marcas humanas` de `references/diagnostico.md`.
  - Marca a manter no arquivo: chamada só `--check` (passo 1 de `references/filtro.md`) e conserto à mão só nas frases geradas.
  - Hook ativo (o `Write` já troca a marca): entregue a reescrita fora de arquivo ou peça ao usuário aprovação para `turnitout: off`.
- Pronto quando `references/entrega.md` define o estado e a resposta segue o formato pedido ou o nível do regime.
