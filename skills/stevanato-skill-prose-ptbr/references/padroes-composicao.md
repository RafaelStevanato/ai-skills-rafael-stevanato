# Padrões de composição: catálogo CP1 a CP12 (leia quando a categoria Composição tem ✓ no diagnóstico ou quando surge sinal de composição durante a reescrita)
- Mude a composição (como o texto é montado), nunca o conteúdo: aqui a trava factual (`SKILL.md`) barra também analogia, opinião e detalhe ausentes do material.
- **Perda de especificidade (CP10 a CP12)**. Confira o que desapareceu ao trocar uma passagem particular por uma fórmula genérica.
- Além de remover padrão, preserve o que ainda existe no texto. Restaure conteúdo apagado só a partir de versão anterior fornecida pelo usuário: sem ela, nunca reconstrua por inferência.
- Lacuna que impede concretizar -> mantenha a formulação geral e nomeie a lacuna no relatório.
## CP1 Resumos fractais
- gatilhos: "Nesta seção, veremos..." | "Como vimos anteriormente..." | "A seguir, abordaremos..." | "Conforme mencionado na seção anterior..." | "Para resumir o que foi discutido..." | "como discutido" | "retomando"
  - "para recapitular" | "em resumo desta seção" | "No tópico anterior vimos..."
  - sinal: o texto anuncia, diz e resume o que disse em cada seção, subseção e parágrafo (introdução -> desenvolvimento -> mini-conclusão) | transição entre subseções cita o próprio texto | seções com a mesma estrutura interna e o mesmo comprimento (CP12)
  - conserto: 1 conclusão, no final, sem mini-conclusão por subseção | meta-comentário vira afirmação direta: "Como vimos nesta seção, a IA transforma o setor" -> "A IA transforma o setor" | 3 ou mais subseções com mini-conclusão -> funda em 1 bloco de fluxo contínuo
## CP2 Metáfora morta
- gatilhos: "ecossistema" | "jornada" | "cenário" | "panorama" | "paisagem" | coerência metafórica forçada ("nessa jornada... o próximo passo da jornada... ao longo da jornada...")
  - sinal: a metáfora do início se repete até virar ruído: mesma palavra-metáfora mais de 2 vezes no texto ou mais de 1 por parágrafo | mesma metáfora-base em mais de 3 parágrafos seguidos | metáfora vazia no contexto ("ecossistema" para qualquer coisa com mais de 2 partes)
  - metáfora sem raciocínio ("jornada" sem nenhuma etapa desenvolvida)
  - conserto: mapa metafórico: liste as metáforas usadas -> com sobreposição semântica ("ecossistema", "cenário", "paisagem"), escolha 1 e elimine as demais | troque metáfora genérica por formulação direta baseada nas proposições existentes
  - imagem concreta só se já está no material ou entra, com autorização, como hipótese explícita | metáfora que não serve a argumento real: corte e vá direto ao ponto
## CP3 Empilhamento de analogias históricas
- gatilhos: "Assim como [empresa/revolução 1], como [empresa/revolução 2], como [empresa/revolução 3]..." | "Da mesma forma que a revolução industrial..."
  - "Se olharmos para a história" seguido de série ("do rádio à TV, da TV à internet, da internet ao mobile")
  - sinal: lista de 5 empresas ou revoluções históricas dá "peso" ao argumento e nenhuma é desenvolvida (preenchimento, não erudição): mais de 2 analogias históricas sem desenvolvimento
  - sinal na forma: 3 ou mais analogias com a mesma estrutura sintática (coordenação com "como" ou "assim como") | todas terminam na mesma conclusão genérica ("...está transformando fundamentalmente o modo como trabalhamos")
  - nenhuma especificidade temporal (quando aconteceu, quanto durou, qual setor)
  - conserto: condense as analogias repetitivas sem apagar proposição distinta | descarte só a analogia decorativa, que não acrescenta conteúdo | desenvolva especificidade temporal ou causal só com dado do material
  - sem sustentação: qualifique a analogia como comparação do autor ou nomeie a lacuna; nunca ancore analogia em dado externo inventado
## CP4 Diluição de ponto único
- gatilhos: "De fato," seguido da mesma ideia | "Nesse sentido," reintroduzindo a mesma ideia | "Em outras palavras," | "Isso significa que..." | "ou seja" | "dito de outro modo"
  - sinal: 1 argumento reformulado 10 vezes com conectivos diferentes (4000 palavras para o que caberia em 400): mais de 3 parágrafos que a mesma frase resume | parágrafos com a mesma informação em palavras diferentes (sinonímia redundante)
  - TTR artificialmente baixo: muita repetição lexical com sinônimos
  - conserto: algoritmo de compressão: identifique o núcleo proposicional de cada parágrafo -> 2 parágrafos com o mesmo núcleo viram 1 -> elimine os conectivos de reformulação
  - Compare o alcance de cada reformulação antes de fundir. Preserve uma definição que o leitor precise para acompanhar o raciocínio.
## CP5 Conclusão sinalizada
- gatilhos: "Em conclusão," | "Em suma," | "Para finalizar," | "Concluindo," | "Portanto, podemos afirmar que..." | "Diante do exposto," | "À luz do que foi apresentado,"
  - sinal: marcador explícito de encerramento, às vezes em sequência ("Em conclusão... Para finalizar..."), telegrafa "aqui acaba" e quebra o impacto do final | conclusão que só repete o já dito, sem ideia nova
  - parágrafo final de otimismo genérico ("o futuro é promissor"; tom de torcida: TO5 de `references/padroes-tom.md`)
  - conserto: feche só com o que já está no texto, em 1 de 4 tipos: virada reflexiva (dúvida já existente vira pergunta) | detalhe concreto (dado já fornecido) | contradição (limite ou tensão que o autor já expressou) | silêncio (retire o marcador e encerre, mesmo de modo abrupto)
  - escolha do tipo: sem dúvida, dado ou tensão no material -> silêncio: nem todo parágrafo precisa de resumo ou transição
  - teste: corte o marcador que abre a conclusão e confira se o resto sobrevive
## CP6 Apesar dos desafios
- gatilhos: "Apesar dos desafios, [coisa positiva]" | "Embora existam preocupações legítimas, as oportunidades superam..." | "Mesmo com as limitações, o potencial é..." | "Não obstante os obstáculos, o caminho é promissor"
  - "Reconhecendo os riscos, mas focando nas possibilidades..." | "desafios legítimos" | "limitações atuais" | "obstáculos naturais"
  - sinal: o problema é reconhecido e descartado de imediato com otimismo vazio (reconhece -> descarta em 1 ou 2 frases) | adjetivo que neutraliza o problema | "desafio" abstrato, que nunca ameaça a tese nem tem consequência concreta
  - conserto: explicite custo, risco ou consequência só quando já estão no material | tensão que o texto já expressa fica: preserve o dado, a dúvida sobre a fonte citada e a decisão em aberto, sem criar nenhum deles
  - teste de consequência: desafio sem custo, risco ou contrapartida explícita no material -> não invente um; mantenha a formulação geral e nomeie a lacuna
## CP7 Listicle disfarçado de prosa
- gatilhos: "O primeiro aspecto..." | "O segundo ponto..." | "O terceiro elemento..." | "O quarto fator..." | "Por fim, o quinto..." | "Primeiro... Depois... Em seguida... Por fim..."
  - qualquer sequência ordinal disfarçada de argumentação
  - sinal: lista numerada finge ser parágrafo corrido, sem fluxo (enumeração com pontuação de prosa) | frases de estrutura sintática idêntica (mesmo comprimento, mesma ordem de constituintes) | o texto vira lista numerada sem perder sentido
  - conserto: conteúdo que merece lista -> formate como lista real | senão -> reorganize como raciocínio causal: causa -> efeito -> consequência | quebre a simetria sintática sem mudar o registro nem acrescentar fragmento que não está no texto
  - reordene os itens só quando a nova ordem preserva as relações lógicas e a ênfase do texto-fonte
  - exceção: perfil Resumo ativo, em que a lista é o formato declarado (`## Limites por perfil` de `references/escrita-limpa.md`)
## CP8 Eco do título
- gatilhos: parágrafo de 1 linha logo após o título, que só reformula o título | "A segurança é fundamental." sob o título "## Segurança" | "Vamos falar sobre X." sob o título "## X"
  - sinal: frase curta isolada repete o título, antes do conteúdo | substantivo do título como sujeito da 1ª frase | o padrão se repete em todas as seções do documento
  - conserto: corte a frase de eco e comece pela informação | frase que carrega algo além do título -> funda com o parágrafo seguinte | nunca troque o eco por outra frase de abertura
  - teste: a seção sobrevive sem perda quando a frase sai
## CP9 Alternativa falsa rejeitada
- gatilhos: "uma opção tentadora seria" | "poderíamos pensar em" | "uma abordagem óbvia seria" | "você pode achar que... mas" | "seria fácil apenas" | "alguns sugeririam" | "à primeira vista pode parecer que"
  - sinal: o texto levanta opção que ninguém consideraria, descarta em meia frase e nunca volta a ela (resto de rascunho: encena deliberação que não houve) | alternativa que aparece 1 única vez, só para ser descartada | rejeição menor do que a opção mereceria se fosse real
  - sequência de rejeições curtas e desconexas no mesmo parágrafo
  - sinal em frase: "Uma opção tentadora seria X, mas..." seguido de silêncio sobre X | "Seria fácil apenas fazer Y, porém..." quando Y nunca esteve em jogo
  - conserto: remova a opção falsa e mantenha só a restrição real que ela escondia | várias rejeições acumuladas -> reescreva o parágrafo em volta do ponto principal
  - exceção: mantenha a alternativa que o texto atribui a alguém, a que é retomada depois e a que o gênero exige (linha Alternativa real de `## Guarda de falso positivo`, em `references/diagnostico.md`)
  - teste: pergunte de cada frase que informação nova ela traz; a resposta "registra uma edição antiga" identifica este padrão
## CP10 Limpeza metafórica
- gatilhos: "ponto de inflexão" | "navegar as complexidades" | "transformação profunda" | "novo capítulo"
  - sinal: metáfora original, imagem visceral e comparação inesperada foram tratadas como "ruído" e trocadas por fórmula corporativa segura | perda de especificidade sensorial: o texto tinha cor, luz, cheiro e agora tem só conceito | metáfora que serve a qualquer assunto
  - conserto: restaure só o que está no material ou na versão anterior: metáfora sensorial (visual, tátil, sonora) | comparação concreta | imagem e reação, sem criar desconforto ou surpresa por conta própria
  - especificidade: no lugar de "cenário", só o que o material informa; sem detalhe, formulação direta
  - conserto da fórmula corporativa: troque por formulação direta | referência cultural brasileira só se já está no material ou é autorizada como hipótese explícita
  - Compare as imagens do original com a revisão. Se um detalhe concreto sumiu sem motivo, recupere-o da fonte.
## CP11 Achatamento lexical
- gatilhos: "ORM" -> "ferramenta de mapeamento objeto-relacional" -> "solução de banco de dados" | "SaaS" -> "software como serviço" -> "plataforma digital"
  - sinal: jargão preciso e terminologia de domínio viram termo genérico "acessível": o texto diz menos com mais palavras | sigla de domínio some | soa como tradução de material introdutório para leigo, mesmo com público técnico
  - conserto: mapeamento de domínio: identifique o campo (dev, marketing, jurídico) e preserve o vocabulário técnico existente; nunca infira ferramenta, métrica ou sigla ausente
  - conserto por restauração, só do que está no material ou na versão anterior: nome próprio de ferramenta, framework e metodologia | métrica e sigla de domínio | verbo técnico preciso (sem essa base, mantenha a ação genérica)
  - número, porcentagem e intervalo temporal (ausentes: não crie). Generalizou demais e não há versão anterior -> aponte a perda de precisão no relatório
## CP12 Colapso estrutural
- sinal: raciocínio complexo, não linear e cheio de voltas forçado no molde previsível de baixa perplexidade (introdução -> 3 pontos -> conclusão): digressão some, contradição é "resolvida" e nuance vira item de lista
  - sinal na forma: estrutura perfeitamente simétrica, com parágrafos de 3 a 4 frases, todos na ordem tópico -> desenvolvimento -> conclusão | nenhuma digressão, parêntese ou tangente | texto que parece sair de esquema rígido, sem desvio
  - parágrafos em série com a mesma forma: tópico -> explicação -> exemplo -> transição | seções com estrutura paralela e comprimento parecido
  - conserto por restauração, só do que está no material ou na versão anterior: digressão produtiva | contradição interna que o autor expressou | qualificação, exceção e dúvida | pergunta sem resposta, só quando preserva dúvida já existente
  - estrutura que surpreende (começar por contra-argumento ou detalhe já existente), sem alterar a ênfase do autor
  - conserto na forma: reposicione tangente já existente sem criar comentário ou argumento novo | parênteses só para material lateral já presente | quebre a simetria dividindo ou combinando frases existentes, no mesmo registro
  - varie a estrutura só quando isso não altera ênfase, modalidade ou voz do texto-fonte
  - forma dos parágrafos: varie o espaço de cada ideia conforme sua função. Use pergunta quando houver dúvida ou interação real. Mantenha a modalidade do texto-fonte.
  - forma das seções: preserve o paralelismo útil para comparação, consulta e procedimentos. Corte a simetria imposta ao argumento. Para transições mecânicas, consulte PT10 de `references/padroes-ptbr.md`.
## Fecho
- Pronto quando cada sinal de composição com ✓ recebeu o conserto do seu padrão ou virou lacuna nomeada no relatório.
