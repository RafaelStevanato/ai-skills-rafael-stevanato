# Entrega
## Tentativas
- Inventarie, fixe perfil e diagnostique 1 vez. Tetos de reescrita -> `## Regimes` de `references/reescrita.md`. Criação -> `## Roteador` do `SKILL.md`.
- Gere pelos passos 5 a 8 de REESCRITA ou pelo modo de criação. Audite antes de dar nota. Descarte toda candidata insegura. Use a melhor segura como base da tentativa seguinte.
- Exija aprovação de 1, 2 e 13 antes da nota. Só então pare quando os demais itens aplicáveis passarem ou a nota ativa atingir o limiar. Nunca persiga nota não pedida.
- Troque só a abordagem que falhou. Voz artificial -> aproxime do registro original. Estrutura previsível -> reordene só proposições existentes. Inconsistência -> blocos semânticos e validação do conjunto.
- Mude perfil só sem escolha explícita e com evidência do texto-fonte.
- Sem candidata segura -> `reprovada_trava_factual`. Devolva a fonte sem nota. Em `modo_direto`, nunca faça segunda tentativa.
- Em `modo_criacao`, o 1º rascunho é `texto_atual`. Refaça a candidata insegura, nunca a entregue com ressalva. Sem dado ou sem candidata segura ao final, entregue só o que o material sustenta na forma mais simples e nomeie a lacuna.
- Nota ativa abaixo do limiar -> `melhor_resultado`, com a limitação. Senão -> `concluida`. Entregue sempre a melhor segura, com `## Fecho` do `SKILL.md`.

## Auditoria nos 2 sentidos
1. Fonte -> candidata. Confirme cada proposição protegida com a mesma força, responsável, prazo, condição e escopo.
2. Candidata -> fonte. Confira cada afirmação, causa, benefício, experiência, sentimento e compromisso contra fonte imutável ou adição aprovada.
- Na criação, compare com o material aprovado. O 1º rascunho nunca prova as próprias afirmações.
- Em dúvida, compare o caso com `## Exemplos` no fim do arquivo.

## Verificação
- Marque ✓, ✗ ou N/A. Curto -> só 1, 2, 10, 11 e 13. Demais itens N/A. Longo -> confira os 20, sem pontuar itens alheios ao gênero ou perfil.
1. Trava factual integral?
2. Argumento, intenção, modalidade e trechos protegidos intactos?
3. Transições e padrões mecânicos corrigidos?
4. Precisão só com dado do material?
5. Ritmo e comprimento de frase adequados ao perfil?
6. Opinião, dúvida, sentimento e 1ª pessoa só se originais ou pedidos?
7. Registro consistente em cada trecho?
8. Estrangeirismos do domínio preservados?
9. Abertura, fecho e formatação adequados ao gênero?
10. Apartes tratados pelas exceções de `## Marcas banidas` do `SKILL.md`?
11. Guarda aplicada sem padronizar marca humana?
12. Cada achado recebeu correção, justificativa para preservar ou aviso de lacuna? Não apague um dado sem fonte para zerar o diagnóstico.
13. O conjunto passou por `## Clichês de IA` do `SKILL.md`, inclusive entre cortes, e pela lista de itens banidos? Use `references/palavras-banidas.md` ou, nos casos previstos em `references/tecnico.md`, a `## Lista curta`.
14. Cadência cumprida? Só para medir cadência sem o catálogo, use `python3 "S/scripts/cadencia.py" ARQUIVO...`.
15. Parataxe dentro do limite?
16. Regra de três aplicada?
17. Modalidade e gangorra e Posição dentro dos limites?
18. Voz ativa com as isenções do perfil?
19. Nem todo parágrafo termina em transição ou resumo?
20. Todo detalhe concreto vem do material e toda hipótese tem autorização e identificação?
- Limites e isenções de 5, 8, 14 a 18 -> `references/escrita-limpa.md`, seções Estrutura, Limites por perfil e Estrangeirismos preservados.
- Assertivo, Enxuto ou Resumo -> acrescente A a F de `## Verificação de brevidade` de `references/perfis-consumo.md`. Perda ou mudança de conteúdo protegido reprova também 1.
- Remova a isca residual antes de aprovar o item 13. Se só houver isca e não restar conteúdo, siga `references/cliches.md`. Em saída estruturada, use `entrada_invalida` com a lacuna no relatório.
- ✗ em 1 ou 2 invalida a candidata, nota `nula`. Demais ✗ -> ajuste só com tentativa disponível, sem distorcer o gênero.
- Avalie qualitativamente remoção dos padrões, naturalidade, consistência de voz e legibilidade. Leia `## Nota` só com pedido de nota ou `limiar`, `## Indicadores` só a pedido.

## Nota
- Nota ativa = o usuário pediu nota ou forneceu `limiar` (pediu nota sem limiar: 80). Sem nota ativa, não calcule número.
- A nota é julgamento editorial subjetivo, não medição nem probabilidade calibrada.
- Só com a trava factual validada: avalie cada dimensão de 0 a 100, sempre em relação ao perfil de voz ativo. Nota = Σ (dimensão × peso).

| Dimensão | Peso | Critério |
|---|---|---|
| Remoção de padrões IA | 35% | quantos sinais do diagnóstico saíram? sobrou algum? |
| Naturalidade | 30% | o ritmo combina com o gênero? a voz aparece só na medida permitida? |
| Consistência de voz | 20% | o perfil se manteve do início ao fim, respeitando trecho de outro registro? |
| Legibilidade | 15% | as frases fluem? os conectivos são naturais? a lógica é clara? |
- Nota abaixo do limiar, com tentativa disponível: atue nas dimensões mais baixas. Abaixo de 60: mude a abordagem, sem trocar perfil explícito.
## Indicadores
- Só quando o usuário pede métricas; sem ferramenta confiável para calcular, marque `não medido` e nunca estime número. Texto curto ou fragmentado: marque `não medido`.
- Indicadores: TTR (razão entre tipos e ocorrências de palavras), com tokenização declarada | desvio-padrão do comprimento das frases | entropia lexical, com método declarado
  - palavras terminadas em `-mente` | formas em `-ando`, `-endo` e `-indo`, com `\w+(?:ando|endo|indo)\b` | repetição de palavras genéricas e de estruturas sintáticas.
- O resultado é pista que depende de gênero e tamanho: não aprova nem reprova o texto, nunca altera a nota e não prova autoria humana ou artificial. Variedade lexical não precisa subir: repetição deliberada pode ser mais natural que ciclagem forçada de sinônimos.
- **Armadilha (reproduzida):** a regex também casa palavra que não é gerúndio ("quando", "comando", "lindo"; num arquivo real, 10 de 16 casamentos eram "quando"). Confira os casamentos antes de informar a contagem.

## Exemplos
| Confira | Texto-fonte | Mudança inválida |
|---|---|---|
| possibilidade x promessa | "Pode ajudar a reduzir atrasos" | "Vai reduzir atrasos" |
| proposta x compromisso | "Propomos lançar na sexta" | "Vamos lançar na sexta" |
| reconhecimento x desculpa | "Reconhecemos o transtorno" | "Pedimos desculpas pelo nosso erro" |
| condição de oferta | "O reembolso está disponível" | "O reembolso está disponível se cancelar hoje" |
| responsável | "O time vai revisar" | "Eu vou revisar" |
| força da causa | "As visitas de vocês ajudaram" | "Sem vocês teria sido impossível" |
- Simplifique a fórmula de agradecimento se quiser; nunca apague a intenção nem crie relação causal mais forte.
- "Já vi isso acontecer" inventa experiência quando o texto-fonte não traz essa informação.
