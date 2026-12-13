# Interação: ações, densidade, navegação, entrada e fluxo (leia quando a tela tiver ação, tabela, formulário, navegação ou fluxo)
Posição de controle, carga e feedback vivem em `references/dopamina.md`. `goal` e `top20` são campos do PRE-FLIGHT.

## Ações e densidade (a linha mostra dado; cada ação da linha mora em vão fixo)
- Ações da linha: vãos de coluna fixa, na cor da família; quantas ficam visíveis, o menu `⋯` e os itens dele: `references/botoes.md`, seção 2. Espelhe o menu no menu de contexto do botão direito quando a stack tem um.
- Nunca ícones cinza iguais soltos por linha: botão de linha tem cor e ícone da família. Faça do valor o controle: clique no badge do ID para copiar; revele segredo mascarado pelo menu da linha.
- Tabela com as 3 a 4 colunas que `goal` exige; o resto vai para o detalhe da linha (sheet, drawer ou página).
- Exponha só os campos que `goal` exige. Tire coluna de métrica e tile de número que não mudam decisão nesta página.
- Hick: no máximo 3 ações na toolbar; o resto em menu de overflow; opções avançadas atrás de 1 disclosure.
- Posição serial: item mais usado primeiro e o próximo mais importante por último em menu, lista e nav; item destrutivo por último, depois de um separador, na cor da família excluir; ele abre o card de atrito (`references/botoes.md`, seção 3).
- Pareto: as ações `top20` ganham a área nobre (início do conteúdo, botão primário, atalho de teclado) e polimento completo de estado; os outros 80% vão para menus e settings.
- Miller: fatie valor longo: telefone `(11) 98765-4321`, CEP `01310-100`, cartão `4242 4242 4242 4242`, CPF `123.456.789-09`, chave `sk_live_••••4f2a`. Agrupe item de menu e de nav em blocos de 5 a 7 sob rótulo apagado.

## Navegação
- Aplique `references/produto.md` em app. Para site, use barra superior. Leve o logo ao início e mantenha conta e ajustes no menu da pessoa.
- Reserve a parte superior da lateral à troca de projeto. Ofereça busca em `Ctrl+K`/`⌘K` quando houver comandos. Use breadcrumb além de dois níveis.
- Guarde origem, chave do item, filtros e rolagem antes de abrir o detalhe. Preserve a pilha no retorno do navegador. Ao fechar uma ficha, devolva o foco ao controle de origem.
- Navegação de rota usa link (`<a>`/`<Link>` com `aria-current="page"`), não `role="tablist"`; cada aba tem URL. Componente de tabs quebra o botão voltar, o deep link e o clique do meio.
- Nunca tab inset ou em pílula (padrão do shadcn `TabsList`: `bg-muted p-[3px]`) para navegação de página ou de rota.
- Tab sublinhada para subpáginas de 1 entidade: shadcn `<TabsList variant="line">` ou um `<nav>` de links com sublinhado ativo.
- Tab inset ou segmentada só para estado local de visão dentro de 1 componente: Preview/Code, Monthly/Yearly, List/Grid.

## Entrada
- Postel: aceite entrada solta: tire espaço, traço, ponto, parêntese e símbolo de moeda no parse; aceite colagem; apare; compare e-mail sem diferenciar caixa.
- Postel: guarde o valor canônico e mostre o formatado; formate no blur. Nunca bloqueie digitação, colagem, autofill ou o cursor com máscara rígida.
- Postel: `type`, `inputMode` e `autoComplete` em todo campo (`inputMode="numeric"` em CEP e CPF, `autoComplete="email"`).
- Tesler: absorva a complexidade no código: endereço pelo CEP, moeda e formato de data pelo locale, slug pelo título, opção mais comum pré-selecionada, última escolha lembrada. Nunca peça dado que o sistema consegue derivar.

## Modo foco e fidelidade ao original
- Abra a tarefa em uma rota própria. Recolha barra global, resumo lateral, ilustrações e recompensas. Mantenha saída, progresso útil e ferramentas da tarefa em posições previsíveis.
- Compare a fonte e a versão anterior lado a lado com a nova. Reutilize o renderizador fiel da questão, do documento e da folha de respostas. Adapte os controles ao redor.
- Preserve ordem, numeração, recuos, agrupamentos, enunciado, textos de apoio, tabelas, imagens, fórmulas, tipografia, letras e disposição das alternativas.
- Restrinja estilos globais de botões, cards e hover à interface do aplicativo. Isole caderno, bolhas de resposta e impressão para evitar herdar relevo, ícone ou fonte do menu.
- No celular, ajuste margens, permita zoom e reserve rolagem local a conteúdo largo. Preserve a relação entre figura, legenda, enunciado e opções.
- Sem original acessível, preserve a versão existente e informe qual comparação ficou pendente. Nunca prometa equivalência sem conferir.
- Pronto quando a mesma questão é reconhecível na prova, na resposta e na revisão, com texto e ordem intactos nos dois tamanhos.

## Alternativas de questões, provas e simulados
- Dê às alternativas disponíveis contraste de controle clicável já em repouso. Marque a escolha na hora. Combine fundo ou contorno de alto contraste com um indicador que dispense cor.
- Nas questões de resposta única, mantenha uma só alternativa marcada. Exponha a seleção a leitores de tela e preserve-a ao navegar ou reabrir a questão.
- Separe seleção de correção. Em prova e simulado, mostre o gabarito só após a entrega. Na prática, mostre após o evento que confirma a resposta.
- Na correção, marque a resposta certa com verde e visto ou rótulo explícito. Marque a resposta errada escolhida com vermelho e xis ou rótulo explícito. Identifique a escolha do aluno e o gabarito mesmo quando coincidem. Diferencie questão em branco de alternativa errada marcada.
- Reserve o espaço dos indicadores ou desenhe-os sobre o controle. Preserve tamanho, alinhamento e foco quando o estado mudar. Mantenha o significado dos estados na lista, na grade e na revisão. Respeite o desenho original de cada suporte.
- Pronto quando selecionar, trocar de alternativa, navegar, acertar, errar e deixar em branco distinguem os estados sem cor e passam no contraste definido em `SKILL.md`, nos temas claro e escuro disponíveis.

## Alvo e foco
- Fitts: alvo de toque >= 44x44 px (`min-h-11 min-w-11` em ponteiro grosso) e alvo de ponteiro >= 24x24 px (WCAG 2.5.8). Aumente a área de clique com padding ou `before:absolute before:-inset-2`, não o tamanho visual.
- Fitts: ação primária no fim do caminho de leitura: última no formulário, mais à direita no rodapé do dialog, em barra inferior fixa no mobile.
- Anel `focus-visible` em todo elemento interativo (`focus-visible:ring-2 focus-visible:ring-ring`). Nunca tire um outline sem substituto.

## Fluxo
- Parkinson: comprima o fluxo: edição inline em vez de página de edição; ação de 1 clique com desfazer em vez de diálogo de confirmação (o desfazer nasce no lugar da ação ou na faixa de status, `references/dopamina.md`).
- Parkinson: diálogo de confirmação só em ação destrutiva; exclusão: `references/botoes.md`, seção 3.
- Parkinson: wizard de vários passos só quando o passo seguinte depende da resposta anterior; senão 1 página.
- Conexão uniforme: una os passos de 1 fluxo com trilho visível no stepper; cole controles que agem como 1 unidade (input + botão com `rounded-r-none`, controle segmentado); agrupe com fundo comum, não com card.
- Similaridade: mesmo visual, mesmo comportamento: badge estático sem hover, sem `cursor-pointer`, sem sombra; badge clicável é `<button>` com estados de hover e foco; 1 ícone por ação em todas as telas.
