# Interação: ações, densidade, navegação, entrada e fluxo (leia quando a tela tiver ação, tabela, formulário, navegação ou fluxo)
Posição de controle, carga e feedback vivem em `references/dopamina.md`. `goal` e `top20` são campos do PRE-FLIGHT.

## Ações e densidade (quiet rows: a linha mostra dado; as ações da linha moram em 1 menu)
- No máximo 1 ação visível por linha; o resto em 1 menu `⋯` por linha, espelhado no menu de contexto do botão direito quando a stack tem um.
- Nunca botões de ícone soltos por linha (olho + copiar + editar + lixeira). Faça do valor o controle: clique no badge do ID para copiar; revele segredo mascarado pelo menu da linha.
- Revele ação de hover também em `focus-within` e mantenha o gatilho `⋯` sempre visível em ponteiro grosso: ação só de hover é invisível para toque e teclado.
- Tabela com as 3 a 4 colunas que `goal` exige; o resto vai para o detalhe da linha (sheet, drawer ou página).
- Exponha só os campos que `goal` exige. Tire coluna de métrica e tile de número que não mudam decisão nesta página.
- Hick: no máximo 3 ações na toolbar; o resto em menu de overflow; opções avançadas atrás de 1 disclosure.
- Posição serial: item mais usado primeiro e o próximo mais importante por último em menu, lista e nav; item destrutivo por último, depois de um separador, em `text-destructive`.
- Pareto: as ações `top20` ganham a área nobre (início do conteúdo, botão primário, atalho de teclado) e polimento completo de estado; os outros 80% vão para menus e settings.
- Miller: fatie valor longo: telefone `(11) 98765-4321`, CEP `01310-100`, cartão `4242 4242 4242 4242`, CPF `123.456.789-09`, chave `sk_live_••••4f2a`. Agrupe item de menu e de nav em blocos de 5 a 7 sob rótulo apagado.

## Navegação
- Jakob: siga a convenção: nav global em sidebar esquerda (app) ou barra superior (site) | logo no canto superior esquerdo leva à home | troca de workspace ou projeto no topo da sidebar | conta e settings no menu do usuário | busca e comandos em `Ctrl+K`/`⌘K` | breadcrumb acima de 2 níveis de profundidade.
- Navegação de rota usa link (`<a>`/`<Link>` com `aria-current="page"`), não `role="tablist"`; cada aba tem URL. Componente de tabs quebra o botão voltar, o deep link e o clique do meio.
- Nunca tab inset ou em pílula (padrão do shadcn `TabsList`: `bg-muted p-[3px]`) para navegação de página ou de rota.
- Tab sublinhada para subpáginas de 1 entidade: shadcn `<TabsList variant="line">` ou um `<nav>` de links com sublinhado ativo.
- Tab inset ou segmentada só para estado local de visão dentro de 1 componente: Preview/Code, Monthly/Yearly, List/Grid.

## Entrada
- Postel: aceite entrada solta: tire espaço, traço, ponto, parêntese e símbolo de moeda no parse; aceite colagem; apare; compare e-mail sem diferenciar caixa.
- Postel: guarde o valor canônico e mostre o formatado; formate no blur. Nunca bloqueie digitação, colagem, autofill ou o cursor com máscara rígida.
- Postel: `type`, `inputMode` e `autoComplete` em todo campo (`inputMode="numeric"` em CEP e CPF, `autoComplete="email"`).
- Tesler: absorva a complexidade no código: endereço pelo CEP, moeda e formato de data pelo locale, slug pelo título, opção mais comum pré-selecionada, última escolha lembrada. Nunca peça dado que o sistema consegue derivar.

## Alvo e foco
- Fitts: alvo de toque >= 44x44 px (`min-h-11 min-w-11` em ponteiro grosso) e alvo de ponteiro >= 24x24 px (WCAG 2.5.8). Aumente a área de clique com padding ou `before:absolute before:-inset-2`, não o tamanho visual.
- Fitts: ação primária no fim do caminho de leitura: última no formulário, mais à direita no rodapé do dialog, em barra inferior fixa no mobile.
- Anel `focus-visible` em todo elemento interativo (`focus-visible:ring-2 focus-visible:ring-ring`). Nunca tire um outline sem substituto.

## Fluxo
- Parkinson: comprima o fluxo: edição inline em vez de página de edição; ação de 1 clique com desfazer em vez de diálogo de confirmação (o desfazer nasce no lugar da ação ou na faixa de status, `references/dopamina.md`).
- Parkinson: diálogo de confirmação só em ação destrutiva irreversível; digitar-para-confirmar só em exclusão de alto risco.
- Parkinson: wizard de vários passos só quando o passo seguinte depende da resposta anterior; senão 1 página.
- Conexão uniforme: una os passos de 1 fluxo com trilho visível no stepper; cole controles que agem como 1 unidade (input + botão com `rounded-r-none`, controle segmentado); agrupe com fundo comum, não com card.
- Similaridade: mesmo visual, mesmo comportamento: badge estático sem hover, sem `cursor-pointer`, sem sombra; badge clicável é `<button>` com estados de hover e foco; 1 ícone por ação em todas as telas.
