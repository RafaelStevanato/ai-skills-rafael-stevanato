# Palavras banidas: 11 seções de item banido, equivalentes do inglês e falsos positivos (leia antes de redigir, em todo Modo que escreve; no TÉCNICO, só em README, guia ou relatório)

## Como usar
- Texto que você gera (`modo_criacao` e toda frase nova): 0 ocorrência de item das seções 1 a 11, fora dos 3 primeiros casos de `## Falsos positivos`.
- Texto do autor: acuse o item só quando ele aparece sem função, em repetição ou em grupo de 3 ou mais; palavra formal isolada não é sinal (`## Guarda de falso positivo` de `references/diagnostico.md`).
- Troque cada item por fato concreto, número, nome próprio ou verbo simples; sem substituto real, corte. Nunca troque um item por outro do mesmo grupo (os itens antes do mesmo `->`).
- Item acusado no texto do autor: o conserto do catálogo que `## Sinais` de `references/diagnostico.md` aponta e, no perfil Português simplificado, `## Trocas lexicais` de `references/portugues-simplificado.md` vencem a troca desta lista, porque preservam a relação lógica, a modalidade e o dado do texto-fonte.
- O filtro só aplica as aberturas e as trocas de `scripts/rules_ptbr.json`: todo o resto desta lista depende da sua conferência.
- Esta lista é a tabela de troca canônica: `references/padroes-ptbr.md` e `references/portugues-simplificado.md` apontam para cá nas trocas repetidas.

## Itens banidos (`item -> troca`; ` | ` separa os grupos)
- **1. Vocabulário inflado**
  - "crucial", "fundamental", "essencial", "primordial", "vital" -> diga a consequência concreta ou corte | "robusto", "abrangente", "multifacetado" -> diga o que cobre ("cobre 3 casos") | "holístico" -> corte (`## Marcas banidas` do `SKILL.md`)
  - "inovador", "transformador", "disruptivo", "revolucionário", "poderoso", "dinâmico" -> mostre o que muda, com número | "fascinante", "cativante", "envolvente", "deslumbrante", "vibrante", "majestoso" -> corte; mostre o detalhe
  - "meticuloso", "intrincado", "nuances", "complexidades" -> o detalhe real | "insights", "insights valiosos" -> "conclusão", "dado", "descoberta" | "em constante evolução", "em constante transformação" -> dado de mudança ou corte
  - "uma miríade de", "uma ampla gama de", "um leque de", "inúmeros", "diversos" -> o número exato ou "vários"
- **2. Advérbios e intensificadores**
  - "extremamente", "altamente", "significativamente", "notavelmente", "profundamente", "genuinamente" -> corte ou dê o número | "inegável", "indubitavelmente", "sem sombra de dúvida", "não há como negar" -> afirme e mostre a prova | "exponencialmente", "de forma exponencial", "de forma expressiva" -> dê a taxa real
- **3. Verbos-clichê**
  - "mergulhar" (em), "mergulho profundo", "vamos mergulhar" -> "ver", "ver de perto", "analisar", "entrar em" | "aprofundar-se", "adentrar", "destrinchar" -> "analisar", "explicar" | "desbloquear / liberar (todo) o potencial" -> o ganho concreto, "aproveitar", "usar melhor"
  - "alavancar" -> "usar" | "potencializar", "impulsionar", "turbinar" -> "usar", "aumentar", "ajudar" | "fomentar", "viabilizar", "proporcionar", "aprimorar", "otimizar" -> "estimular", "permitir", "dar", "melhorar"
  - "navegar" (pelas complexidades, pelo cenário, pelos desafios) -> "lidar com", "resolver" | "desvendar" (insights, segredos) -> "descobrir", "achar", "perceber", "mostrar" | "desempenha um papel crucial / fundamental / vital" -> "é central"
  - "ressaltar", "sublinhar", "evidenciar" (a importância de) -> "mostrar", "provar"; ou corte | "configura-se como", "constitui", "representa", "figura como", "serve como", "atua como" -> "é", "são", "tem"
  - "endereçar" (um problema) -> "tratar", "resolver", "atacar" | "performar" (intransitivo) -> "render", "funcionar", "rodar", "se sair" | "impactar" (sem objeto) -> "afetar"
- **4. Substantivos abstratos e metáforas gastas**
  - "jornada" (figurativo) -> corte (`## Marcas banidas` do `SKILL.md`) | "cenário", "panorama", "paisagem" (abstratos) -> o nome do mercado, setor ou área | "ecossistema" (abstrato) -> o conjunto real ("lojas, apps e parceiros")
  - "tapeçaria", "rica tapeçaria", "sinergia", "virada de chave" -> corte (`## Marcas banidas` do `SKILL.md`) | "paradigma", "catalisador" -> o efeito concreto | "divisor de águas", "game-changer" -> o que mudou e quanto | "um testemunho de" -> "uma prova de" | "prova viva de" -> "mostra que"
  - "águas turbulentas", "abraçar a mudança", "trilhar novos caminhos" -> o fato | "três pilares", "diferencial competitivo", "oportunidade de mercado" -> o diferencial nomeado
- **5. Aberturas** (1ª frase do texto: nenhuma com "mundo", "cenário", "era" ou pergunta retórica)
  - "Em um mundo cada vez mais...", "No mundo de hoje...", "Na era digital...", "No cenário atual...", "Nos dias de hoje..." -> comece pelo fato principal | "Você já se perguntou / reparou / notou que...?" -> afirme
  - "Imagine um mundo onde...", "Imagine se...", "Pense num cenário em que...", "E se eu te dissesse que...", "Visualize um futuro onde...", "Feche os olhos e imagine..." -> "Suponha que", só para hipótese real | "Neste artigo, vamos explorar...", "abordaremos X, Y e Z" -> corte o anúncio; entregue
  - "Para responder à sua pergunta sobre X, é importante considerar..." -> responda direto | "Espero que esta mensagem o encontre bem" -> vá ao assunto
- **6. Conectores e muletas**
  - "Vale ressaltar que", "Vale destacar que", "Cabe destacar que", "É importante destacar / notar / observar / considerar que" -> corte; diga a coisa | "Além disso", "Ademais", "Adicionalmente" -> frase nova ou o conectivo da relação real; "E" ou "Também" só quando a relação é soma
  - "Nesse sentido", "Dessa forma", "Desse modo", "Diante disso" -> "Por isso" ou corte | "De fato", "Em outras palavras" (diluição) -> corte | "Por um lado... por outro lado" (equilíbrio forçado) -> linha Posição de `## Estrutura` em `references/escrita-limpa.md`
  - "no âmbito de", "no bojo de", "nesse diapasão" -> "em", "sobre" | "no que tange a" -> "quanto a" | "destarte", "outrossim" -> o conectivo de mesmo valor lógico ("Por isso", "Também"); corte só sem relação a preservar | "mister se faz", "cumpre salientar", "é cediço que" -> corte
- **7. Fechamentos**
  - "Em suma", "Em resumo", "Em conclusão", "Em síntese", "Concluindo", "Em última análise", "No fim das contas", "No fundo, tudo se resume a" -> termine no último fato | "Por fim, mas não menos importante" -> "Por último" ou corte
  - "Qual a sua opinião? Comente abaixo!" -> pergunta específica ou nada | frase-moral de efeito ("No fundo, é simples.") -> corte
- **8. Fórmulas estruturais**
  - "Não é X, é Y.", "Não é sobre X, é sobre Y." -> afirme Y | "Não apenas X, mas também Y", "Mais do que X, é Y" -> "X e Y" | "O resultado?", "A resposta?", "O segredo?" (pergunta autorrespondida) -> frase direta
  - "E isso muda tudo.", "Isso é ouro." -> corte | tríade automática (3 adjetivos, 3 itens) -> 2, 4 ou o número real | "De X a Y, passando por Z" (faixa falsa) -> liste os itens reais
  - "Embora pareça simples, na verdade é [superlativo]" -> diga o que é | "..., destacando / garantindo / contribuindo para" (gerúndio final) -> frase nova com sujeito
- **9. Servilismo de chatbot**
  - "Ótima pergunta!", "Excelente pergunta!", "Boa pergunta!", "Excelente ponto!", "Excelente observação!", "Claro!", "Com certeza!", "Certamente!", "Absolutamente!", "Espero ter ajudado!", "Espero que isso ajude!", "Fico feliz em ajudar", "Fico feliz em contribuir!", "Obrigado por compartilhar!" -> corte
  - "Fique à vontade para...", "Não hesite em perguntar!", "Se quiser, posso...", "Quer que eu...?", "Posso te ajudar com...", "Como modelo de linguagem...", "Até minha última atualização...", "Confesso que...", "Sendo honesto...", "Não vou mentir..." -> corte
  - "Você tem toda a razão", "Você está absolutamente certo" -> corte ou concorde com o fato | "Aqui está...", "Segue abaixo...", "Vou te mostrar como..." -> entregue direto
- **10. Calques do inglês**
  - "no final do dia" -> corte (`## Marcas banidas` do `SKILL.md`) | "fazer sentido" (em excesso) -> "ter lógica", "convencer" | "correr um experimento" -> "fazer um teste", "rodar", "fazer", "executar" | "em termos de" -> "em", "quanto a", "sobre", "de" (em geral dá para cortar)
  - "eventualmente" (= finalmente) -> "por fim" | "assistir" (= dar suporte) -> "apoiar" | "atualmente" (= na verdade) -> "na verdade" | "levantar uma questão" -> "perguntar", "questionar" (dúvida) ou "trazer uma questão", "trazer um ponto" (só assunto), conforme o texto-fonte
- **11. Corporativês e marketing**
  - "solução" (para qualquer produto), "de ponta", "estado da arte", "última geração", "próximo nível" -> o nome do produto ou do recurso | "sem costura", "sem fricção", "de forma fluida", "seamless" -> o fato ("em 3 cliques")
  - "Descubra como...", "Transforme seu...", "Eleve seu...", "Potencialize seu..." -> verbo simples + resultado concreto | "pesquisas mostram", "estudos mostram", "estudos apontam", "especialistas afirmam" (sem fonte) -> cite a fonte ou corte

## Equivalentes da lista inglesa (o calque PT-BR de termo inglês banido também é item banido)
- `Unleash` / `Unlock` = "liberar", "desbloquear" (o potencial) | `Supercharge` = "turbinar", "potencializar", "supercarregar" | `Elevate` = "elevar" (sua experiência, seu negócio) | `Seamless` / `Seamlessly` = "sem costura", "sem fricção", "de forma fluida"
- `Leverage` = "alavancar" | `Dive In` = "mergulhar", "vamos mergulhar" | `Tapestry` = "tapeçaria" | `Next-generation` / `Next-level` = "de próxima geração", "de outro nível" | `delve` / `delve into` = "mergulhar em", "aprofundar-se em", "adentrar"
- `a testament to` = "um testemunho de" | `landscape` / `ever-evolving landscape` = "cenário", "panorama" / "cenário em constante evolução" | `navigate` = "navegar" (por) | `realm` = "universo", "esfera" | `foster` = "fomentar"
- `underscore` = "sublinhar", "ressaltar" | `showcase` = "evidenciar", "destacar" | `pivotal` / `crucial` = "crucial", "fundamental", "decisivo" | `intricate` = "intrincado" | `meticulous` = "meticuloso" | `robust` = "robusto"
- `embark` / `journey` = "embarcar" / "jornada" | `game-changer` = "divisor de águas" | `spearhead` = "ponta de lança" | `uncover insights` = "desvendar insights" | `serves as a reminder` = "serve como um lembrete"

## Falsos positivos (não acuse; os 3 primeiros valem também para texto que você gera)
- Sentido técnico literal: "robusto" em estatística | "navegar" em navegador | "cenário" de teste ou teatro | "estado fundamental" em física.
- Citação direta, nome próprio ou título de obra.
- Conector formal em texto jurídico ou normativo que exige o termo (perfil Jurídico).
- Item que faz parte da voz do autor: conta como função na regra do texto do autor de `## Como usar`.

## Pronto quando (item 13 da `## Verificação` de `references/entrega.md`, mais os 2 itens daqui)
- Cada seção de 1 a 11 e a lista de equivalentes foi conferida contra o texto, 1 por vez.
- Em frase que você gerou, cada adjetivo de valor, mesmo fora da lista, virou fato, número ou nome, ou saiu.
