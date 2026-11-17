# Diagnóstico: 26 sinais com peso e ação, guarda de falso positivo e marcas humanas (leia nos passos 4 e 8 da REESCRITA; em criação, quando o rascunho ainda acusa sinal depois da revisão)
## Sinais
Percorra as 26 linhas contra o texto e marque ✓ (achado) ou ✗ (ausente). Cada linha achada conta 1 sinal, seja qual for o número de repetições. Material: `## Trava factual` do `SKILL.md`.
| Categoria | Sinal | Peso (1 a 3) | Ação |
|---|---|---|---|
| Conteúdo | Atribuição vaga ("estudos mostram", "especialistas dizem") | 3 | Preserve a atribuição; especifique só se a fonte citada já está no material; senão, nomeie a lacuna no relatório |
| Conteúdo | Ênfase inflada sem base ("revolucionário", "sem precedentes") | 3 | Preserve a força e a autoria da avaliação; sugira a redução no relatório e só altere com autorização |
| Conteúdo | Dado possivelmente fabricado ou impreciso | 3 | Preserve no texto e marque para verificação; corrija só com fonte fornecida ou autorização do usuário |
| Conteúdo | Fonte específica cuja existência não se confirma (autor, ano, DOI, link, número de página) | 3 | Não corrija nem troque a referência: marque para verificação e avise que a afirmação que depende só dela sai se a fonte citada não se confirmar |
| Linguagem | Vocabulário genérico ("impacto", "contexto", "cenário") | 3 | Troque por termo preciso que o material já sustenta |
| Linguagem | Perífrase rebuscada para evitar "ser", "ter" ou "estar" | 2 | Restaure o verbo simples quando natural ao registro |
| Linguagem | Paralelismo perfeito em 3 ou mais itens | 2 | Quebre a simetria |
| Tom | Ressalva excessiva ("pode ser que talvez", "parece que") | 2 | Corte a redundância sem aumentar a certeza |
| Tom | Autorreferência de IA ("como modelo de linguagem...") | 3 | Remova o aviso padrão sem criar opinião |
| Tom | Inflação de gravidade ("questão crucial para a humanidade") | 2 | Reduza a escala sem criar comparação nova |
| Tom | Máxima de camiseta ("X é a linguagem de Y", "X não é ferramenta, é espelho") | 2 | Troque a frase de efeito pela afirmação específica que ela substitui |
| Composição | Molde introdutório ("Neste artigo, exploraremos...") | 3 | Corte e vá direto ao conteúdo existente |
| Composição | Conclusão em molde ("em resumo", "conclui-se que") | 3 | Enxugue ou reorganize a conclusão existente |
| Composição | Transições artificiais ("primeiramente", "em segundo lugar") | 2 | Use conectivos naturais |
| Composição | Primeira frase repete o título | 1 | Corte a frase repetida e comece pelo conteúdo |
| Composição | Alternativa falsa levantada e descartada em meia frase | 2 | Remova a opção descartada e mantenha só a restrição real |
| Composição | Documentação que descreve a versão anterior em vez do comportamento atual | 2 | Descreva o estado atual (padrão e exceções em `references/tecnico.md`) |
| Estilo | Travessão (`U+2014`) ou meia-risca (`U+2013`) de aparte no meio da frase | 2 | Troque ou reescreva a frase: troca e exceções em `## Marcas banidas` do `SKILL.md` |
| Estilo | Negrito ou formatação excessiva | 1 | Modere conforme o gênero |
| Estilo | Emoji em cada item (padrão ChatGPT) | 1 | Remova os que não têm função |
| Estilo | Markdown não solicitado (títulos e listas automáticas em prosa) | 2 | Remova quando não serve ao gênero |
| PT-BR | Oficialês ("cumpre salientar", "no âmbito de") | 2 | Troque por construção direta |
| PT-BR | Gerundismo ("vamos estar analisando") | 2 | Converta para forma verbal direta |
| PT-BR | ENEM-ismo (frase de efeito genérica no final) | 2 | Troque por reflexão específica |
| Estrangeirismos | Tradução forçada de termo de tecnologia | 2 | Restaure o termo consagrado no domínio |
| Estrangeirismos | Anglicismo artificial fora de contexto técnico | 1 | Remova |
- Catálogo de cada categoria com ✓: Conteúdo -> `references/padroes-conteudo.md` | Tom -> `references/padroes-tom.md` | Linguagem -> `references/padroes-linguagem.md` | PT-BR e Estrangeirismos -> `references/padroes-ptbr.md` | Composição -> `references/padroes-composicao.md` | Estilo -> `references/padroes-estilo.md`.
- Antes de marcar as 2 linhas de Estrangeirismos, confira o termo em `## Estrangeirismos preservados` de `references/escrita-limpa.md`.
- Perfil Jurídico: o oficialês pode ser deliberado. Marque repetição mecânica e falta de função, nunca a mera presença da expressão.
- Em criação o texto diagnosticado é o seu rascunho: corrija nele o que a linha acusa; "preserve" protege só o que veio do material.
- Métricas (TTR, entropia, `-mente`, `-ando/-endo/-indo`): condição e método em `## Indicadores` de `references/entrega.md`.
## Guarda de falso positivo
- Rode antes da verificação final: percorra os sinais com ✓, desmarque os que esta seção explica e registre cada decisão no relatório.
- Padrão isolado nunca prova origem artificial: o sinal está no acúmulo.
- Na dúvida, procure vários padrões no mesmo parágrafo: 1 travessão sozinho não é nada.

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
| Texto anterior a 30/11/2022 | lançamento público do ChatGPT: o que é mais antigo quase nunca é de IA |
- Perfil Assertivo, Enxuto ou Resumo ativo: antes de marcar sinal de forma (negrito, seta, frase curta, emoji, lista longa), leia `## Limites por perfil` de `references/escrita-limpa.md`: a notação do perfil não é sinal. Parágrafo de 1 linha no Assertivo: linha Preserve de `## Assertivo` em `references/perfis-consumo.md`.
- **Detectores automáticos:** nunca use o resultado de ferramenta de detecção como prova nem como critério do que reescrever: elas erram muito e erram torto, e penalizam mais quem é neurodivergente e quem não é falante nativo.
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
| Variação no tamanho das frases | alternância entre curto e longo; texto de IA tende a um comprimento médio constante |
| Escolha consciente em 1ª pessoa | o corte ou a palavra que o autor sabe justificar |
- **O próprio texto como amostra:** texto que já traz marca forte de autoria (regionalismo, opinião assumida, 1ª pessoa, humor, autocorreção, detalhe concreto que só quem viveu conhece) é escrita de alguém que pede revisão, nunca saída de chatbot: use-o como a amostra do autor.
- Nesse caso o sinal de travessão e o de abertura teatral deixam de valer como regra: aponte no relatório o que achar e deixe a escolha com o autor.
- Pronto quando cada linha de `## Sinais` tem ✓ ou ✗ e cada sinal desmarcado pela guarda tem motivo no relatório.
