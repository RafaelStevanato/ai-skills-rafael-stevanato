# Palavras banidas (consulte por linha, ID ou sinal)
## Como usar
- Consulte o grupo pelo número de linha de `cadencia.py --catalogo`. Sem shell, varra cada ID de 1 a 11 e os equivalentes. Em TÉCNICO com lista curta, só itens em negrito, cortes sem substituto e regras do JSON.
- Use fato, número, nome ou verbo simples. Sem troca real, corte. Nunca troque por item do mesmo grupo. Aplique a trava factual antes de toda troca.
- Autor: preserve a voz. Revise o que estiver sem função. Repetição ou grupo de 3 ou mais é pista. `## Sinais` de `references/diagnostico.md` e `## Trocas lexicais` de `references/portugues-simplificado.md` no perfil correspondente prevalecem.
- Grupos `item -> troca`, com sinais entre aspas. Aplique `## Clichês de IA` do `SKILL.md`. Julgue contexto, flexões e moldes à mão. Só `scripts/rules_ptbr.json` altera texto via filtro.
- Preserve o número real de itens. No ID 9, preserve agradecimento, oferta, pergunta e pedido de permissão quando forem o propósito real da mensagem.
| ID | Sinal | Ação |
|---|---|---|
| 1 | **"crucial"**, **"fundamental"**, **"essencial"**, "primordial", "vital" | diga a consequência concreta ou corte |
| 1 | **"robusto"**, "abrangente", "multifacetado" | diga o que cobre ("cobre 3 casos") |
| 1 | "holístico", "holística", "holísticos", "holísticas" | corte sem substituto |
| 1 | **"inovador"**, "transformador", "disruptivo", "revolucionário", **"poderoso"**, "dinâmico" | mostre o que muda, com número |
| 1 | "fascinante", "cativante", "envolvente", "deslumbrante", "vibrante", "majestoso" | corte; mostre o detalhe |
| 1 | "meticuloso", "intrincado", "nuances", "complexidades" | o detalhe real |
| 1 | "insights", "insights valiosos" | "conclusão", "dado", "descoberta" |
| 1 | "em constante evolução", "em constante transformação" | dado de mudança ou corte |
| 1 | "mais do que nunca", "marco", "sem precedentes" | Preserve comparação atribuída e sustentada. Corte ênfase sem base. |
| 1 | "uma miríade de", "uma ampla gama de", "um leque de", "inúmeros", "diversos" | o número exato ou "vários" |
| 2 | **"extremamente"**, **"altamente"**, **"significativamente"**, "notavelmente", "profundamente", "genuinamente" | corte ou dê o número |
| 2 | "inegável", "indubitavelmente", "sem sombra de dúvida", "não há como negar" | afirme e mostre a prova |
| 2 | "exponencialmente", "de forma exponencial", "de forma expressiva" | dê a taxa real |
| 3 | "mergulhar" (em), "mergulho profundo", "vamos mergulhar" | "ver", "ver de perto", "analisar", "entrar em" |
| 3 | "aprofundar-se", "adentrar", "destrinchar" | "analisar", "explicar" |
| 3 | "desbloquear potencial", "desbloquear o potencial", "liberar o potencial", "desbloquear todo o potencial", "liberar todo o potencial" | o ganho concreto, "aproveitar", "usar melhor" |
| 3 | **"alavancar"** | "usar" |
| 3 | **"potencializar"**, **"impulsionar"**, "turbinar" | "usar", "aumentar", "ajudar" |
| 3 | "fomentar", **"viabilizar"**, "proporcionar", "aprimorar", **"otimizar"** | "estimular", "permitir", "dar", "melhorar" |
| 3 | "navegar" (pelas complexidades, pelo cenário, pelos desafios) | "lidar com", "resolver" |
| 3 | "desvendar" (insights, segredos) | "descobrir", "achar", "perceber", "mostrar" |
| 3 | "desempenha um papel crucial", "desempenha um papel fundamental", "desempenha um papel vital" | "é central" |
| 3 | "ressaltar", "sublinhar", "evidenciar" (a importância de) | "mostrar", "provar"; ou corte |
| 3 | **"configura-se como"**, **"constitui"**, **"representa"**, "figura como", **"serve como"**, **"atua como"** | "é", "são", "tem" |
| 3 | **"endereçar"** (um problema) | "tratar", "resolver", "atacar" |
| 3 | "performar" (intransitivo) | "render", "funcionar", "rodar", "se sair" |
| 3 | "impactar" (sem objeto) | "afetar" |
| 4 | "uma sensação de", "uma mistura de" | Nomeie o que a fonte descreve. Preserve incerteza e sentimentos mistos do relato. |
| 4 | "cenário", "panorama", "paisagem" (abstratos) | o nome do mercado, setor ou área |
| 4 | "ecossistema" (abstrato) | o conjunto real ("lojas, apps e parceiros") |
| 4 | "jornada" (figurativo), "tapeçaria", "rica tapeçaria", "sinergia", "virada de chave", "uma rica tapeçaria de", "virar a chave" | corte sem substituto |
| 4 | "paradigma", "catalisador", "divisor de águas", "game-changer" | o efeito concreto, o que mudou e quanto |
| 4 | "um testemunho de", "um testemunho da", "um testemunho do", "um testemunho das", "um testemunho dos" | "uma prova de" com a mesma contração |
| 4 | "prova viva de" | "mostra que" |
| 4 | "águas turbulentas", "abraçar a mudança", "trilhar novos caminhos" | o fato |
| 4 | "três pilares", "diferencial competitivo", "oportunidade de mercado" | o diferencial nomeado |
| 5 | "Em um mundo cada vez mais...", "No mundo de hoje...", "Na era digital...", "No cenário atual...", "Nos dias de hoje..." | comece pelo fato principal |
| 5 | "Você já se perguntou", "Você já reparou", "Você já notou que" | afirme |
| 5 | "Imagine um mundo onde...", "Imagine se...", "Pense num cenário em que...", "E se eu te dissesse que...", "Visualize um futuro onde...", "Feche os olhos e imagine..." | "Suponha que", só para hipótese real |
| 5 | "Neste artigo, vamos explorar...", "abordaremos" | "abordaremos X, Y e Z" -> corte o anúncio; entregue |
| 5 | "Para responder à sua pergunta sobre", "Espero que esta mensagem o encontre bem" | "Para responder à sua pergunta sobre X, é importante considerar..." -> responda direto |
| 6 | "no meio dessa história", "no meio desta história", "nessa história toda", "a culpa disso tudo é", "já chego lá", "você já vai entender" | confira a função em `cliches.md` |
| 6 | "aí, meu amigo", "agora imagina", "agora faz o contrário", "pode ir em paz", "é justamente essa combinação" | confira a função em `cliches.md` |
| 6 | "Vale ressaltar que", "Vale destacar que", "Cabe destacar que", "É importante destacar que", "É importante notar que", "É importante observar que", "É importante considerar que" | corte; diga a coisa |
| 6 | "Além disso", "Ademais", "Adicionalmente" | frase nova ou o conectivo da relação real; "E" ou "Também" só quando a relação é soma |
| 6 | "Nesse sentido", "Dessa forma", "Desse modo", "Diante disso" | "Por isso" ou corte |
| 6 | "De fato", "Em outras palavras" (diluição) | corte |
| 6 | "Por um lado" | "Por um lado... por outro lado" (equilíbrio forçado) -> linha Posição de `## Estrutura` em `references/escrita-limpa.md` |
| 6 | "no âmbito de", "no bojo de", "nesse diapasão" | "em", "sobre" |
| 6 | "no que tange a" | "quanto a" |
| 6 | "destarte", "outrossim" | o conectivo de mesmo valor lógico ("Por isso", "Também"); corte só sem relação a preservar |
| 6 | "mister se faz", "cumpre salientar", "é cediço que" | corte |
| 7 | "Em suma", "Em resumo", "Em conclusão", "Em síntese", "Concluindo", "Em última análise", "No fim das contas", "No fundo, tudo se resume a" | termine no último fato |
| 7 | "Por fim, mas não menos importante" | "Por último" ou corte |
| 7 | "Qual a sua opinião? Comente abaixo!" | pergunta específica ou nada |
| 8 | **"Não é"**, "Não é sobre" | "Não é X, é Y.", "Não é sobre X, é sobre Y." -> afirme Y se a negação for de fachada. Preserve contraste que corrige um erro real. |
| 8 | "Não apenas", "Mais do que" | `"não apenas X, mas Y"`, "Não apenas X, mas também Y", "Mais do que X, é Y" -> "X e Y" só quando ambos têm o mesmo peso |
| 8 | "O resultado?", "A resposta?", "O segredo?" (pergunta autorrespondida) | frase direta. Preserve pergunta de exercício, entrevista e FAQ. |
| 8 | "E isso muda tudo.", "Isso é ouro.", frase-moral de efeito ("No fundo, é simples.") | corte |
| 8 | "Curto. Simples. Direto.", "O problema nunca foi", "Sempre foi" | "Sem X. Sem Y. Só Z." -> reúna os atributos e preserve restrições reais. "O problema nunca foi X. Sempre foi Y.", "Menos X. Mais Y." -> explicite decisão e critério se constarem do material. |
| 8 | "passando por" | "De X a Y, passando por Z" (faixa falsa) -> liste os itens reais |
| 8 | "Embora pareça simples" | "Embora pareça simples, na verdade é [superlativo]" -> diga o que é |
| 8 | "mostrando", "reforçando", "destacando", **"garantindo"**, **"contribuindo para"** | "..., destacando / garantindo / contribuindo para", ", mostrando/reforçando" (gerúndio final, técnico `..., garantindo / contribuindo para`) -> frase nova com sujeito |
| 9 | "Ótima pergunta!", "Excelente pergunta!", "Boa pergunta!", "Excelente ponto!", "Excelente observação!", "Claro!", "Com certeza!", "Certamente!", "Absolutamente!" | corte |
| 9 | **"Espero ter ajudado"** ("Espero ter ajudado!" no catálogo completo), "Espero que isso ajude!", "Fico feliz em ajudar", "Fico feliz em contribuir!", "Obrigado por compartilhar!" | corte |
| 9 | **"Fique à vontade"**, "Não hesite em perguntar!", **"Se quiser, posso..."**, "Quer que eu...?", "Posso te ajudar com...", "Como modelo de linguagem..." | corte ("Fique à vontade para..." no catálogo completo) |
| 9 | "Até minha última atualização...", "Confesso que...", "Sendo honesto...", "Não vou mentir..." | corte |
| 9 | "Você tem toda a razão", "Você está absolutamente certo" | corte ou concorde com o fato |
| 9 | **"Aqui está..."**, **"Segue abaixo..."**, "Vou te mostrar como..." | entregue direto |
| 10 | "no final do dia", "isso é sobre", "a verdade é que", "aqui está o ponto", "paradigma transformador", "cenário em constante evolução" | corte sem substituto |
| 10 | "fazer sentido" (em excesso) | "ter lógica", "convencer" |
| 10 | "correr um experimento" | "fazer um teste", "rodar", "fazer", "executar" |
| 10 | "em termos de" | "em", "quanto a", "sobre", "de" (em geral dá para cortar) |
| 10 | "eventualmente" (= finalmente), "assistir" (= dar suporte) | "por fim", "apoiar", respectivamente |
| 10 | "atualmente" (= na verdade) | "na verdade" |
| 10 | "levantar uma questão" | "perguntar", "questionar" (dúvida) ou "trazer uma questão", "trazer um ponto" (só assunto), conforme o texto-fonte |
| 11 | **"solução"** (para qualquer produto), **"de ponta"**, "estado da arte", "última geração", "próximo nível" | o nome do produto ou do recurso |
| 11 | "sem costura", **"sem fricção"**, "de forma fluida", "seamless" | o fato ("em 3 cliques") |
| 11 | "Descubra como...", "Transforme seu...", "Eleve seu...", "Potencialize seu..." | verbo simples + resultado concreto |
| 11 | "pesquisas mostram", "estudos mostram", "estudos apontam", "especialistas afirmam" (sem fonte) | cite a fonte ou corte |
## Equivalentes da lista inglesa (calque PT-BR banido)
| ID | Sinal | Ação |
|---|---|---|
| EN | `Unleash` / `Unlock` = "liberar", "desbloquear" (o potencial). `Supercharge` = "turbinar", **"potencializar"**, "supercarregar". `Elevate` = "elevar" (sua experiência, seu negócio). `Seamless` / `Seamlessly` = "sem costura", **"sem fricção"**, "de forma fluida" | Evite o calque |
| EN | `Leverage` = **"alavancar"**. `Dive In` = "mergulhar", "vamos mergulhar". `Tapestry` = "tapeçaria". `Next-generation` / `Next-level` = "de próxima geração", "de outro nível". `delve` / `delve into` = "mergulhar em", "aprofundar-se em", "adentrar" | Evite o calque |
| EN | `a testament to` = "um testemunho de". `landscape` / `ever-evolving landscape` = "cenário", "panorama" / "cenário em constante evolução". `navigate` = "navegar" (por). `realm` = "universo", "esfera". `foster` = "fomentar" | Evite o calque |
| EN | `underscore` = "sublinhar", "ressaltar". `showcase` = "evidenciar", "destacar". `pivotal` / `crucial` = **"crucial"**, **"fundamental"**, "decisivo". `intricate` = "intrincado". `meticulous` = "meticuloso". `robust` = **"robusto"** | Evite o calque |
| EN | `embark` / `journey` = "embarcar" / "jornada". `game-changer` = "divisor de águas". `spearhead` = "ponta de lança". `uncover insights` = "desvendar insights". `serves as a reminder` = "serve como um lembrete" | Evite o calque |
## Falsos positivos
- Uso literal ou técnico, como "virar a chave" na fechadura, "robusto" em estatística, "navegar" em navegador, "cenário" de teste ou teatro e "estado fundamental" em física. Aplique as demais isenções de `## Marcas banidas` do `SKILL.md`.
