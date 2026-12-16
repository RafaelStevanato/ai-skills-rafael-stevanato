# Entrega: tentativas, auditoria nos 2 sentidos, verificação, nota e indicadores (leia no passo 9 da REESCRITA, em toda candidata; em criação, para `## Verificação` no fim da revisão e quando a candidata falha na trava factual ou as tentativas do regime acabam)
Relatório: nível por regime em `## Regimes` de `references/reescrita.md`. Pipeline ou pedido de saída estruturada -> `assets/contrato-saida.md`. Regra desta skill mudou -> rode `assets/regressao.md`.
## Tentativas
- Em REESCRITA, faça uma vez o inventário, a seleção de perfil e o diagnóstico (passos 2 a 4 de `references/reescrita.md`).
- Respeite o teto do regime (`## Roteador` do `SKILL.md`). Parta da melhor versão segura e aplique os passos 5 a 8 do Modo REESCRITA ou refaça o rascunho em criação.
- Audite nos dois sentidos. Descarte sem nota a versão que falhar. Aplique `## Verificação` e avalie o estilo contra o perfil de voz nas versões aprovadas.
- Exija aprovação dos itens 1, 2 e 13 de `## Verificação` antes de considerar a nota. Pare quando os demais itens aplicáveis passarem ou a nota ativa atingir o limiar. Conserve a melhor versão segura.
- Se todas as versões de REESCRITA falharem na trava factual, devolva o texto-fonte sem nota em `reprovada_trava_factual`.
- Com versão segura, devolva a melhor. Nota ativa abaixo do limiar -> `melhor_resultado` com a limitação. Nos outros casos -> `concluida`.
- `modo_direto`: exatamente 1 candidata, sem repetir; se ela falha na trava factual, devolva o texto-fonte com `reprovada_trava_factual`.
- Em `modo_criacao`, use o primeiro rascunho como `texto_atual` e audite contra o material. Descarte a tentativa que falhar.
- Se faltar dado ou acabarem as tentativas de criação sem versão segura, entregue só a parte sustentada e indique a lacuna fora da peça (`## Trava factual` do `SKILL.md`).
- Nova tentativa: escolha a abordagem pelo problema dominante da candidata anterior.

| Problema da candidata anterior | Próxima abordagem |
|---|---|
| Padrões mecânicos remanescentes | reforce a remoção dos padrões detectados |
| Voz excessiva ou artificial | reduza as intervenções e aproxime do registro do texto-fonte |
| Estrutura previsível | reordene só as proposições existentes |
| Texto longo inconsistente | trabalhe por blocos semânticos e valide o conjunto |
| Perfil de voz detectado inadequado | mude só se o usuário não o escolheu e há evidência no texto-fonte |
## Auditoria nos 2 sentidos
1. Texto-fonte -> candidata: toda proposição protegida segue com a mesma força, responsável, prazo, condição e escopo.
2. Candidata -> texto-fonte: cada afirmação, causa, benefício, experiência, sentimento e compromisso tem respaldo no texto-fonte ou em adição aprovada.
- Falha em qualquer sentido invalida a candidata antes da avaliação de estilo.
- Em criação, compare com o material aprovado: o 1º rascunho nunca prova as próprias afirmações.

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
## Verificação
Marque cada item ✓, ✗ ou N/A conforme o perfil de voz e o tamanho do trecho.
- Texto curto (`## Roteador` do `SKILL.md`) -> itens 1, 2, 10, 11 e 13. Marque os demais como N/A. Em texto longo, percorra os 20 itens.
1. Trava factual atendida por inteiro (`## Trava factual` do `SKILL.md`)?
2. Argumento, intenção, modalidade e trechos protegidos intactos?
3. Transições e padrões mecânicos do diagnóstico corrigidos?
4. Termo vago precisado só onde o texto-fonte dava material para isso?
5. Ritmo e comprimento de frase combinam com o perfil de voz?
6. Opinião, dúvida, sentimento e 1ª pessoa só onde já existiam ou foram pedidos?
7. Perfil de voz e registro consistentes em cada trecho?
8. Estrangeirismo natural do domínio preservado, sem tradução forçada?
9. Abertura, fechamento e formatação servem ao gênero, sem molde genérico desnecessário?
10. Varredura feita por travessão, meia-risca e ` -- ` de aparte, com as exceções de `## Marcas banidas` do `SKILL.md`?
11. Guarda de falso positivo aplicada e nenhuma marca humana padronizada (`references/diagnostico.md`)?
12. Cada achado recebeu correção, justificativa para preservar ou aviso de lacuna? Não apague um dado sem fonte para zerar o diagnóstico.
13. O conjunto passou por `## Clichês de IA` do `SKILL.md`, inclusive entre cortes, e pela lista de itens banidos? Use `references/palavras-banidas.md` ou, nos casos previstos em `references/tecnico.md`, a `## Lista curta`.
14. Cadência cumprida (`## Marcas banidas` do `SKILL.md`)?
15. Limite Parataxe cumprido?
16. Regra de três cumprida?
17. Limites Modalidade e gangorra e Posição cumpridos?
18. Limite Voz ativa cumprido?
19. Nem todo parágrafo termina em transição ou resumo?
20. Todo detalhe concreto vem do material e toda hipótese tem autorização e identificação?
- Item 1 ou 2 com ✗ invalida a candidata: descarte-a e registre a nota como `nula`. A naturalidade nunca compensa alteração factual ou semântica.
- Remova a isca residual antes de aprovar o item 13. Se só houver isca e não restar conteúdo, siga `references/cliches.md`. Em saída estruturada, use `entrada_invalida` com a lacuna no relatório.
- Corrija os demais itens enquanto houver tentativa. Preserve o gênero.
- Itens 5, 8 e 15 a 18 citam pelo nome limites de `references/escrita-limpa.md` (`## Estrutura`, `## Limites por perfil`, `## Estrangeirismos preservados`): o limite e a isenção por perfil moram lá, inclusive a isenção do item 14.
- Perfil Assertivo, Enxuto ou Resumo: rode também os itens A a F de `## Verificação de brevidade` de `references/perfis-consumo.md`. ✗ em A a F segue a regra dos itens 3 a 20; conteúdo protegido que sumiu ou mudou é também ✗ no item 1.
## Nota
- Nota ativa = o usuário pediu nota ou forneceu `limiar` (pediu nota sem limiar: 80). Sem nota ativa, avalie as 4 dimensões abaixo de forma qualitativa, sem número, e nunca itere por um número.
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
- Só quando o usuário pede métricas; sem ferramenta confiável para calcular, marque `não medido` e nunca estime número. Texto curto, fragmentado ou com menos de 200 palavras: marque `não medido`.
- Indicadores: TTR (razão entre tipos e ocorrências de palavras), com tokenização declarada | desvio-padrão do comprimento das frases | entropia lexical, com método declarado | palavras terminadas em `-mente` | formas em `-ando`, `-endo` e `-indo`, com `\w+(?:ando|endo|indo)\b`
- repetição de palavras genéricas e de estruturas sintáticas.
- O resultado é pista que depende de gênero e tamanho: não aprova nem reprova o texto, nunca altera a nota e não prova autoria humana ou artificial. Variedade lexical não precisa subir: repetição deliberada pode ser mais natural que ciclagem forçada de sinônimos.
- **Armadilha (reproduzida):** a regex também casa palavra que não é gerúndio ("quando", "comando", "lindo"; num arquivo real, 10 de 16 casamentos eram "quando"). Confira os casamentos antes de informar a contagem.
