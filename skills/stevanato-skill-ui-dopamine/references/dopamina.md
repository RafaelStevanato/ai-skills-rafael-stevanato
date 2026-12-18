# Motor de dopamina: estímulo, carga fantasma, botão fixo e movimento (leia quando desenhar carga, feedback, animação ou posição de controle)
Associe cada resposta a um gesto, um avanço comprovado ou uma ação seguinte. Remova a animação se a tela comunicar a mesma coisa sem ela.

## Hover compartilhado
- Aplique um único padrão a botões, links de ação, ícones, abas, itens de menu e linhas clicáveis. Inclua a navegação e os controles secundários. Proteja o documento em modo foco.
- Em `(hover: hover) and (pointer: fine)`, transicione face, cor, borda e sombra em `--dur-hover: 520ms` com `cubic-bezier(.16, 1, .3, 1)` na ida e na volta. Comece no primeiro quadro, sem atraso.
- Mantenha posição e área clicável. Mova apenas o glifo no sentido da ação em 2 a 3 px ou amplie-o entre 1,1 e 1,14. Aplique a direção de `references/botoes.md`. Sem ícone, altere o contraste da superfície.
- Interrompa o hover ao pressionar, iniciar operação ou perder o ponteiro. Dê resposta curta à pressão e foco visível imediato. Reserve o tempo longo ao acabamento visual.
- Use um token da casa em vez de espalhar durações literais. Ao revisar alerta de duração do `slop_scan.py`, confira se a regra é exclusiva do hover.
- Em toque, use o estado pressionado e a seleção real. Desligue hover persistente, pulso, giro, mola e escala com movimento reduzido. Preserve texto, contorno e mudança de cor.
- Pronto quando cruzar controles rápido, clicar durante a transição e voltar pelo teclado mantém o alvo sob o ponteiro e a ação disponível.

## 1. Orçamento de estímulo
| Nível | Quando | Estímulo | Tempo |
|---|---|---|---|
| micro | toda ação: clique, tecla, hotkey, toggle, arraste | o estado muda no mesmo frame: a seleção, prévia ou fase aparece com cor e compressão (em `:active`; na tecla, o mesmo estado por classe) | compressão em 120 a 160 ms; a fase segue a cadência dela |
| meso | item ou etapa concluída | o resultado se constrói no lugar, junto do visto: a linha entra, o número anda, a barra avança | cadência de `references/fases.md`, sem bloquear a próxima ação |
| pico | objetivo do fluxo atingido (fila zerada, pedido enviado) | 1 momento por fluxo: resultado nomeado + próxima ação, com o maior polimento da tela | 1 sequência cadenciada, nunca mais rápida que a fase de `feito` |
- Estímulo proporcional ao esforço: nunca comemore ação trivial com o nível pico. Confete, som e vibração só com `BRIEF: <direção>` em comentário na sintaxe do arquivo.
- 1 foco por vez: fora os fantasmas (que pulsam todos na mesma fase), no máximo 1 elemento em movimento contínuo por viewport, e ele é o próximo passo ou um status vivo.
- Recompense só progresso real da tarefa do operador: barra de progresso credita só passo concluído de fato; nunca contador, timer ou escassez inventados, nunca medo fabricado (armadilhas de `references/rcd.md`).

## 2. Mesmo frame (resposta)
- Em operações reversíveis, antecipe o estado local e confirme no servidor. Em falha, desfaça a mudança. O item volta à posição e ao estado originais, e a causa + tentar de novo aparecem no lugar da ação. Erro novo nunca apaga erro ainda não resolvido.
- Dê resposta no mesmo quadro. Use a prévia ou seleção para efeitos locais e `references/fases.md` para operações. Bloqueie envio duplo enquanto o botão está em `carga`.
- Mantenha a caixa durante as fases (`references/fases.md`, seção 2, Rótulos).

## 3. Carga fantasma (construir, não surgir)
- Fantasma = bloco com as dimensões do layout final (mesma altura, largura e número de linhas, pelo maior estado, erro incluso, em cada breakpoint), tinta neutra (`bg-muted`) e pulso de opacidade (`animate-pulse`). Controle nunca vira fantasma.
- 1º paint: toda região que depende de dado ausente nasce como fantasma, sem atraso. Refetch: o dado antigo fica visível e o pending vai no controle que disparou; nunca troque dado por fantasma. Troca de visão dentro do app: a visão anterior fica até 300 ms; passou disso, entra o fantasma da nova.
- O conteúdo substitui o fantasma no lugar, por `opacity` com stagger na ordem de leitura; nada em volta se desloca. Preencha por partes: cada pedaço entra quando chega, nunca segure a tela pelo dado mais lento. Fantasma nascido de ação: `references/fases.md`, seção 5.
- Só se constrói o que chega depois do 1º paint ou nasce de uma ação. O que já veio no 1º payload aparece no 1º paint, sem reveal (regra absoluta 1). Nunca fade-up disparado por scroll.
- Faixa de status = região reservada do layout que nunca flutua sobre o conteúdo nem cobre controle; o desfazer mora nela em slot fixo. Aviso, dica e resultado iniciados pelo sistema nascem no lugar da ação ou nela, e nunca roubam o foco.
  Toast flutuante, snackbar e banner que desce sobre a tela são pop-up: não use.
- Camada aberta pelo operador (menu, popover, dialog): os itens são controles e nascem no lugar final, por `opacity`,
  e a camada sai por `opacity` antes de desmontar (`references/fases.md`, seção 5); a superfície de fundo pode escalar a partir do gatilho, com `transform-origin: var(--radix-dropdown-menu-content-transform-origin)` (Radix)
  ou `var(--transform-origin)` (Base UI), de `0.95` a `0.97` com opacity 0, nunca de `scale-0`. Use o formato de ficha de `references/produto.md` em apps.
- Número que muda por ação do operador ou por dado vivo anda até o valor novo com `tabular-nums`. Número estático nunca conta de zero na carga.

## 4. Botão fixo (X, Y, Z)
Mantenha a caixa do controle estável na mesma posição de rolagem. Em uma trilha ou lista, o alvo acompanha o conteúdo. Meça antes e depois do gesto sem misturar duas posições de scroll.
- Mantenha ações recorrentes em região fixa. Em percursos, deixe a ação junto do marco e ofereça retorno ao atual (`references/trilha.md`).
- Lista viva (itens entram e saem): o botão pertence ao slot, não ao item. Use barra fixa que age no item em foco, ou N slots de linha com altura fixa e botão em coluna fixa; quando um item sai, os itens andam pelos slots e nenhum botão se move.
- Reserve o slot: `aria-disabled="true"` em vez de desmontar, usar `hidden` ou usar `disabled` nativo: mantém o lugar, o foco e a ordem de Tab, e o clique responde com `nega` e o motivo (`references/fases.md`, seção 4).
- `invisible` guarda o lugar mas sai do Tab: use só para ação que não pode existir no estado.
- Conteúdo variável nunca empurra controle: rótulo que troca (Salvar, Salvando) tem largura fixa | texto vizinho trunca em slot de largura fixa (`truncate`) | mensagem de erro e de ajuda ocupa linha já reservada. Nunca trunque erro, status, rótulo de botão nem total;
  rolagem interna termina em linha inteira.
- Segure o layout enquanto o dado chega: fantasma com a geometria final | mídia com `width` e `height` ou `aspect-ratio` | `scrollbar-gutter: stable` só no contêiner que rola.
- Mesma ação = mesma posição, mesmo atalho e mesma ordem de Tab em toda tela e estado; mostre o atalho no próprio controle (`<kbd>`, `aria-keyshortcuts`). Nunca reordene ações por estado, frequência ou personalização. Nada de barra de ações que se esconde ao rolar nem de carrossel que gira sozinho.
- Nunca aplique a um controle `translate`, `rotate`, `skew`, perspectiva, escala fora de `:active`, nem margem, padding, borda ou tamanho de fonte que mudam por estado: nem no hover, nem no foco, nem na entrada.
  O controle está no lugar final e clicável desde o 1º frame (sem `pointer-events: none`, sem atraso de animação).
- Z: nada cobre um controle em repouso; a faixa de status, o widget de chat e a barra de cookies ocupam área sem controle embaixo; `z-index` não muda por estado.
- Anime no lugar (permitido e desejado): cor, fundo, borda, sombra e opacidade no hover e no foco | conteúdo interno em movimento (ícone, traço, brilho; aqui `translate` pode) dentro da caixa |
  animação em repouso só no halo do próximo passo (1 por tela) ou em status vivo, sutil (opacidade, brilho, sombra), nunca `animate-bounce` nem escala.

## 5. Movimento (instant on repeat)
- Mola `stiffness: 350-450 / damping: 26-32`. Sem lib de mola: ease-out `cubic-bezier(0.23, 1, 0.32, 1)` na entrada e na saída; ease-in-out `cubic-bezier(0.77, 0, 0.175, 1)` em movimento dentro da tela. Nunca ease-in.
- Compressão tátil em todo botão: `scale(0.97)` com origem no centro, só em `:active` (`active:scale-[0.97]`).
- Stagger `<= 40ms` por item, com teto `< 150ms` no total, só em conteúdo que não é controle.
- Reserve 120 a 160 ms à pressão e 125 a 220 ms ao balão. Mantenha-o aberto durante a consulta. Abra a ficha em até 250 ms e feche em 140 ms. Nunca atrase o gesto. Operações seguem os mínimos de `references/fases.md`.
- Use 125 a 200 ms em tooltip ou popover pequeno e 150 a 250 ms em dropdown, modal e drawer.
- Zero animação de entrada ou saída em navegação por teclado, paleta de comandos, filtro de lista, resultado de busca, troca de tab e ação repetida por hotkey: a visão troca no mesmo frame.
- Preserve seleção, estado visível e resposta ao clique seguinte durante a troca.
- Nomeie as propriedades (`transition-[opacity,transform]`, `transition-colors`); nunca `transition-all` nem `transition: all`. Layout que nunca se anima: `width`, `height`, `top`, `left`, `margin`.
- Respeite `prefers-reduced-motion` e o ajuste interno do produto. Retire o movimento e mantenha opacidade e cor (`motion-reduce:transform-none`). Troque fases na hora, com tempo de leitura (`references/fases.md`, seção 5).
- Bana loop decorativo (`animate-bounce`; `animate-ping` fora de status vivo), `scale-105` de hover em card, `animate-spin` solto no lugar do aro das fases e fade-up disparado por scroll.

## 6. Progresso e pico
- Zeigarnik: use `references/trilha.md` para jornadas retomáveis e "Etapa 2 de 4" com barra para formulários encadeados | persista rascunho | mantenha o checklist de setup visível até concluir e então remova.
- Peak-End: dê o maior polimento ao momento central de valor e ao estado final (texto do fim de fluxo e do estado vazio em `references/copy.md`). Erro e sucesso também terminam em 1 ação: nenhuma tela é beco sem saída.
- Trabalho longo mostra marcos na mesma página; cada marco concluído ganha estímulo meso.
- Nunca perca o que o operador digitou: rascunho salvo, retomada de onde parou, erro que não limpa campo.

## Armadilhas
- Barra de rolagem que aparece quando o conteúdo cresce desloca tudo em X.
- Fonte web que troca depois do 1º paint realinha texto e controles: use fallback de métrica ajustada (`size-adjust`) ou `font-display: optional`.
- `disabled` nativo tira o botão da ordem de Tab: o macro de teclado que conta Tabs erra o alvo.
- Conteúdo que nasce com `opacity: 0` e depende de JS some se o script falha (M1): o fantasma é visível por padrão.
