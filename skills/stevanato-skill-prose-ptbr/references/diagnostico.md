# Diagnóstico (leia nos passos 4 e 8 da REESCRITA ou se ainda houver sinal na criação)
## Sinais
Marque ✓ em cada sinal encontrado e ✗ nos ausentes. Conte cada linha uma vez, mesmo se o sinal se repetir. Em texto curto, registre só os achados. Avalie a função antes de mexer na frase.
| Categoria | Sinal | Peso (1 a 3) | Ação |
|---|---|---|---|
| Isca | Ordem de lembrar, anúncio de retorno ou revelação adiada, inclusive entre cortes | 2 | Apresente a pista em uso e retome pelo que muda |
| Isca | Suposição sobre atenção, conhecimento ou reação do público, apelo à exclusividade ou ao engajamento | 2 | Retire o apelo. Proteja a afirmação que tem valor próprio |
| Conteúdo CO5 | Atribuição vaga ("estudos mostram", "especialistas dizem") | 3 | Preserve a atribuição; especifique só se a fonte citada já está no material; senão, nomeie a lacuna no relatório |
| Conteúdo CO1 | Ênfase inflada sem base ("revolucionário", "sem precedentes") | 3 | Preserve a força e a autoria da avaliação; sugira a redução no relatório e só altere com autorização |
| Conteúdo | Dado possivelmente fabricado ou impreciso | 3 | Preserve no texto e marque para verificação; corrija só com fonte fornecida ou autorização do usuário |
| Conteúdo CO7 | Fonte específica cuja existência não se confirma (autor, ano, DOI, link, número de página) | 3 | Não corrija nem troque a referência: marque para verificação e avise que a afirmação que depende só dela sai se a fonte citada não se confirmar |
| Linguagem LI1 | Vocabulário genérico ("impacto", "contexto", "cenário") | 3 | Troque por termo preciso que o material já sustenta |
| Linguagem LI2 | Perífrase rebuscada para evitar "ser", "ter" ou "estar" | 2 | Restaure o verbo simples quando natural ao registro |
| Linguagem LI4 | Paralelismo mecânico em 3 ou mais itens | 2 | Desfaça a simetria que acrescenta enchimento. Preserve itens reais e comparáveis |
| Tom TO4 | Ressalva excessiva ("pode ser que talvez", "parece que") | 2 | Corte a redundância sem aumentar a certeza |
| Tom TO2 | Autorreferência de IA ("como modelo de linguagem...") | 3 | Remova o aviso padrão sem criar opinião |
| Tom TO10 | Inflação de gravidade ("questão crucial para a humanidade") | 2 | Reduza a escala sem criar comparação nova |
| Tom TO14 | Máxima de camiseta ("X é a linguagem de Y", "X não é ferramenta, é espelho") | 2 | Troque a frase de efeito pela afirmação específica que ela substitui |
| Composição CP1 | Molde introdutório ("Neste artigo, exploraremos...") | 3 | Corte e vá direto ao conteúdo existente |
| Composição CP5 | Conclusão em molde ("em resumo", "conclui-se que") | 3 | Enxugue ou reorganize a conclusão existente |
| Composição CP7 | Transições artificiais ("primeiramente", "em segundo lugar") | 2 | Use conectivos naturais |
| Composição CP8 | Primeira frase repete o título | 1 | Corte a frase repetida e comece pelo conteúdo |
| Composição CP9 | Alternativa falsa levantada e descartada em meia frase | 2 | Remova a opção descartada e mantenha só a restrição real |
| Composição técnico | Documentação que descreve a versão anterior em vez do comportamento atual | 2 | Descreva o estado atual (padrão e exceções em `references/tecnico.md`) |
| Estilo ES1 | Travessão (`U+2014`) ou meia-risca (`U+2013`) de aparte no meio da frase | 2 | Troque ou reescreva a frase: troca e exceções em `## Marcas banidas` do `SKILL.md` |
| Estilo ES5 | Negrito ou formatação excessiva | 1 | Modere conforme o gênero |
| Estilo ES8 | Emoji em cada item (padrão ChatGPT) | 1 | Remova os que não têm função |
| Estilo ES10 ou ES6 | Markdown não solicitado (títulos e listas automáticas em prosa) | 2 | Remova quando não serve ao gênero |
| PT-BR PT7, PT5 ou PT9 | Oficialês ("cumpre salientar", "no âmbito de") | 2 | Troque por construção direta |
| PT-BR PT1 | Gerundismo ("vamos estar analisando") | 2 | Converta para forma verbal direta |
| PT-BR PT4 ou CP5 | ENEM-ismo (introdução ampla ou moral genérica) | 2 | Comece ou termine pelo argumento que a fonte sustenta |
| Estrangeirismos PT11 | Tradução forçada de termo de tecnologia | 2 | Restaure o termo consagrado no domínio |
| Estrangeirismos PT11 | Anglicismo artificial fora de contexto técnico | 1 | Remova |
- Para cada ✓, leia só o ID pertinente, o preâmbulo e o fecho. Localize por `rg -n "^## "`. Em `modo_revisão`, siga a leitura integral do passo 5 de `references/reescrita.md`. Iscas -> `references/cliches.md`.
- CO -> `references/padroes-conteudo.md`. TO -> `references/padroes-tom.md`. LI -> `references/padroes-linguagem.md`. PT -> `references/padroes-ptbr.md`. CP -> `references/padroes-composicao.md`. ES -> `references/padroes-estilo.md`.
- Antes de marcar as 2 linhas de Estrangeirismos, confira o termo em `## Estrangeirismos preservados` de `references/escrita-limpa.md`.
- Perfil Jurídico: o oficialês pode ser deliberado. Marque repetição mecânica e falta de função, nunca a mera presença da expressão.
- Em criação o texto diagnosticado é o seu rascunho: corrija nele o que a linha acusa; "preserve" protege só o que veio do material.
- Métricas (TTR, entropia, `-mente`, `-ando/-endo/-indo`): condição e método em `## Indicadores` de `references/entrega.md`.
## Guarda de falso positivo
- Desmarque o que tiver função comprovada no trecho. Justifique a decisão no relatório quando houver.
- Use o acúmulo para priorizar a revisão. Uma isca vazia já pede corte sozinha. Nenhuma contagem identifica quem escreveu.
- Antes de cortar uma isca, consulte `## Quando preservar` de `references/cliches.md`. Proteja o conteúdo, mesmo quando a forma precise mudar.

| Não é sinal | Por quê |
|---|---|
| Gramática impecável e estilo constante | muita gente escreve bem ou passou por edição: texto polido não é texto de máquina |
| Texto seco ou "sem graça" | escrita de IA tem sinais específicos: secura sem eles é só prosa econômica |
| Palavra formal ou acadêmica isolada | em texto do autor, `references/palavras-banidas.md` aponta excesso, não proíbe o termo: não simplifique toda palavra difícil |
| Registro jurídico, acadêmico ou normativo | impessoalidade e voz passiva são exigência do gênero: não converta petição, laudo ou ata em post de blog |
| Travessão de diálogo em ficção ou da amostra do autor | é norma da língua ou marca do autor: exceções em `## Marcas banidas` do `SKILL.md` |
| Conectivo isolado no texto do autor ("no entanto", "portanto", 1 abertura proibida como "Além disso") | só denuncia empilhado no início de vários parágrafos seguidos: não acuse nem reescreva o trecho por causa dele; em frase gerada vale `## Marcas banidas` do `SKILL.md` |
| Aspas curvas sozinhas | Word, Google Docs e a maioria dos editores curvam por padrão: só contam junto com outros sinais |
| Vírgula usada corretamente | vírgula de vocativo ("Oi, João") é norma: pontuação correta não indica nada |
| 1 frase curta para dar ênfase | fragmento dramático só é sinal quando vêm vários seguidos |
| Repetição proposital de abertura | "Cheguei. Vi. Venci." é ritmo: só mexa quando a repetição não acrescenta nada |
| "Olha" ou "sinceramente" dentro da frase | normais na fala e no registro informal: o sinal é a abertura teatral solta |
| Ressalva com função | mantenha delimitação de escopo, aviso legal ou de segurança, correção real, objeção com autor nomeado e item de FAQ |
| Alternativa real | em documento de arquitetura, tutorial ou argumentação, mantenha as opções que o leitor consideraria: corte só a opção improvável levantada e nunca mais usada |
| Ausência de citação | boa parte do texto publicado não cita fonte: falta de citação não prova nada |
| Formatação complexa e correta | editor visual e template produzem saída limpa sem IA nenhuma |
| Expressão de alerta em segunda mão | não reescreva expressão dentro de citação, título, nome próprio ou exemplo em que ela é discutida, não usada |
- Confira a notação de Assertivo, Enxuto e Resumo em `## Limites por perfil` de `references/escrita-limpa.md`. Preserve o parágrafo funcional de 1 linha no Assertivo conforme `references/perfis-consumo.md`.
- **Detectores automáticos**. Não use a classificação como prova de autoria nem como critério de edição.
## Marcas humanas
Preserve estas marcas de voz e nunca as "conserte" por padronização. Exceção: a marca atrapalha o sentido.
| Marca | Como reconhecer |
|---|---|
| Contração e fala escrita | "pra", "tá", "cê", "né", "tô", "pro": em registro informal não expanda para "para", "está", "você" (a forma contraída é escolha do autor); em texto formal vale a forma plena |
| Regionalismo | "uai", "oxe", "tchê", "massa", "mano": não padronize para um português neutro de manual |
| Detalhe específico e estranho | endereço real, citação torta, "o advogado que trabalhava em cima do meu dentista" |
| Sentimento misto e tensão sem resolução | "No geral é bom, mas me incomoda, e não sei explicar direito por quê" |
| Gíria e referência datada | meme e piada interna presos a um ano e a um grupo |
| Aparte, parêntese e autocorreção | "(Fico querendo escrever 'quase' aqui, mas foi certeza mesmo.)" |
| Variação no tamanho das frases | mudança de ritmo ligada a urgência, pausa ou reflexão |
| Escolha consciente em 1ª pessoa | o corte ou a palavra que o autor sabe justificar |
- Use o texto como amostra quando regionalismo, opinião, humor ou detalhe pessoal orientarem a voz. Uma abertura teatral deliberada e o travessão autoral entram no relatório para decisão de quem assina.
- Pronto quando cada sinal aplicável tem decisão e cada marca de voz retirada prejudicava o sentido ou tinha corte pedido.
