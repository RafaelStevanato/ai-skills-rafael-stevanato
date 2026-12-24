# Primeira tela, landing page, painel ERP e lateral (leia pelo tipo de produto)
O padrão de `references/padrao.md` vale em todos. Aqui está o que muda.

| Produto | Primeira tela | Ação principal | O que muda à mão |
|---|---|---|---|
| Ferramenta ou utilitário | estado atual e o trabalho em curso | começar ou parar | duas ou três fichas do trabalho |
| Mídia ou acervo | o que ficou pela metade, com a arte | continuar | estante com filtro |
| ERP ou operação | o que exige atenção hoje | registrar ou concluir | período, filtro e linha |
| Estudo | etapa atual na trilha | retomar | ver `references/estudo.md` |
| Landing page | o produto em uso e a promessa | uma chamada, repetida igual na página | nada |
| Saúde, finanças pessoais, hábito | o dado de agora contra o de antes | registrar | faixa de tempo |
- Tire a primeira tela da tarefa real: o que a pessoa vem fazer na maioria das vezes. Nunca abra em boas-vindas, atalhos soltos ou painel de números sem decisão.
- Em cada número do palco, diga em relação a quê. Ganho leva seta ou palavra.
## Landing page
- Alto da página: marca com o nome, até três links de texto e uma entrada em cápsula. No celular ficam a marca e a entrada, sem barra inferior. O exemplo é `S/assets/kit/pagina.html`.
- Mostre o produto de verdade no palco: tela real cheia de dado plausível, objeto ou demonstração que responde. Texto à esquerda e imagem que sangra pela direita só passam com fato e ação reais (L1, L2).
- Título diz o que muda para a pessoa. Uma linha de fato sustenta. Uma ação em tinta cheia e, se preciso, uma translúcida.
- Dê a cada seção uma pergunta do visitante, com forma própria. Nunca repita grade de três cartões. Retire a seção que não muda a decisão.
- Leve a atmosfera do palco até o rodapé: mesma luz, mesmo fundo, mesma letra. A página termina na mesma ação do alto.
- Use a letra da marca no título. Reserve sons, Central, tamanho e dez cores a apps: site de marca tem uma cor e, no máximo, a troca de tema.
- Dê conteúdo e chamada sem JS. Reserve o lugar de cada imagem e carregue primeiro a do palco.
- Preço: valor à vista, o que inclui, para quantos e como devolver. O botão repete o valor ("Comprar por R$ 129"). Até três planos, com a diferença em uma linha e um só recomendado.
- Oferta grátis diz o limite e se pede cartão. Prova é resultado de pessoa real, com nome. Sem prova, mostre o produto. Vete número, cliente, prazo e estoque inventados.
- Abra `references/rcd.md` só se o pedido for diagnosticar ou aumentar conversão, ou se houver checkout.
## Painel ERP: Centro do dia e Gavetas Virtuais
Exemplo com números que filtram, tabela, folha e formulário: `S/assets/kit/painel.html`.
- **Centro do dia** é o palco da operação: data completa, total do recorte em destaque, os demais números em faixa única sem caixas e a lista do que vence.
- **Gavetas Virtuais** é a estante de documentos: gavetas por assunto, tipo cadastrado separado do formato do arquivo e campos do tipo preenchidos antes do anexo.

| Região | Pergunta do operador | Regra |
|---|---|---|
| Título | Onde estou e que período vale? | seção ativa e período, que muda no lugar |
| Resumo | O que exige atenção agora? | cada número filtra ou abre a lista correspondente |
| Comandos | Onde está o registro? | busca, criar, filtros com contagem e limpar o recorte |
| Lista | Em qual item vou agir? | mesma grade em toda linha, total filtrado junto |
| Detalhe | O que muda ao confirmar? | folha à direita, com o destino nomeado. A lista cede a largura, e a ação da linha continua à vista |
- Deixe em cada linha até duas ações em coluna fixa, sempre à vista, translúcidas e com nome. O resto vai ao "...". Vermelho só em remover.
- Mostre a tarefa principal e recue as filhas. Achou uma filha na busca, revele a principal. Ao abrir a origem de um anexo, destaque a linha.
- Separe modelo e ocorrência: ao registrar, copie as instruções e peça só o dado daquela vez.
- Ao selecionar vários, mostre na barra quantos e o que a ação fará. A seleção delimita a ação.
- Diga onde o dado fica e quando expira antes de ação que possa perdê-lo. Preserve os campos se a gravação falhar.
- Mantenha a densidade na lista (linha de 50 a 60, dado de 14 ou 15) e o respiro em volta dela. Denso é a lista, nunca a tela.
- Os totais conferem com as linhas em todo filtro. Tabela, número e formulário: `references/dados.md`.
## Lateral
- Use lateral só com mais de seis destinos ou painel denso em janela larga. O kit não traz essa peça: monte-a com estas medidas. Agrupe por assunto, com um nível de rótulo.
- Parta de 248 aberta e 84 recolhida. Recolhida, mostre só ícones centrados, com nome no foco e no ponteiro.
- Recolha por botão de 44 com `aria-expanded` e `aria-controls`, em 360 ms.
- Salve a escolha e leia-a antes da primeira pintura. Com armazenamento bloqueado, ela vale na sessão.
- Abaixo de 760, troque a lateral pela barra inferior com os quatro destinos mais usados e "Mais". Não sobrescreva a escolha do desktop.
- Mantenha ordem, URL e seleção ao redimensionar. Nunca mostre duas navegações globais ao mesmo tempo.
