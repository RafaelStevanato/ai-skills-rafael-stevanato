# Motor de dopamina: estímulo, carga fantasma, botão fixo e movimento (leia quando desenhar carga, feedback, animação ou posição de controle)
Associe cada resposta a um gesto, um avanço comprovado ou uma ação seguinte. Aplique o teste de corte só a efeitos extras. Preserve os gestos obrigatórios.

## Hover compartilhado e gestos contextuais
- Aplique um único padrão a botões, links de ação, ícones, abas, itens de menu e linhas clicáveis. Inclua a navegação e os controles secundários. Proteja o documento em modo foco.
- Defina os dois tokens uma vez na base do produto. Reutilize os equivalentes nativos em outras plataformas.
- Use `--hover: .52s cubic-bezier(.16, 1, .3, 1)` em cor, fundo, borda e sombra, na ida e na volta.
- Use `--elastico: .68s linear(0, .28 7%, .78 16%, 1.12 26%, 1.19 32%, 1.03 46%, .95 57%, 1.015 78%, 1)` nas peças internas.
- Restrinja hover a `(hover: hover) and (pointer: fine)`. Responda no primeiro quadro. Dê ao foco visível o mesmo gesto e um contorno imediato.
- Anime uma parte que represente a ação. Abra a tampa da maleta, faça o avião ganhar impulso ou levante as colunas do gráfico em sequência.
- Desenhe o gesto para o objeto do produto. Diferencie ações pela silhueta e pelo gesto. Vete o mesmo salto genérico em tudo.
- Preserve a área clicável. Use as direções de `references/botoes.md` no glifo. Sem ícone, altere contraste ou sublinhado sem deslocar texto.
- Interrompa o hover ao pressionar, iniciar operação ou perder o ponteiro. Dê resposta curta à pressão e foco visível imediato. Reserve o tempo longo ao acabamento visual.
- Interrompa e reverta a partir do ponto atual. Vete filas, repetição decorativa e salto para o quadro inicial.
- No toque, confirme pela pressão e seleção real. Não deixe hover preso.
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
- Dê resposta no mesmo quadro. Use a prévia ou seleção para efeitos locais e `references/fases.md` para operações. Bloqueie envio duplo em `carga` e `feito`.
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
- Nunca aplique a um controle `translate`, `rotate`, `skew`, perspectiva, escala fora da pressão e do retorno, nem margem, padding, borda ou tamanho de fonte que mudam por estado: nem no hover, nem no foco, nem na entrada.
  O controle está no lugar final e clicável desde o 1º frame (sem `pointer-events: none`, sem atraso de animação).
- Z: nada cobre um controle em repouso; a faixa de status, o widget de chat e a barra de cookies ocupam área sem controle embaixo; `z-index` não muda por estado.
- Anime no lugar (permitido e desejado): cor, fundo, borda, sombra e opacidade no hover e no foco | conteúdo interno em movimento (ícone, traço, brilho; aqui `translate` pode) dentro da caixa |
  animação em repouso só no halo do próximo passo (1 por tela) ou em status vivo, sutil (opacidade, brilho, sombra), nunca `animate-bounce` nem escala.

## 5. Movimento normal e transição entre abas
- Use o movimento normal em todos os projetos, inclusive quando o aparelho pedir menos movimento.
- Remova cortes por `prefers-reduced-motion`, resets e ritmos alternativos do produto. Não altere as configurações do aparelho.
- Aplique a mola do hover ao título, conteúdo e símbolo do destino na troca de aba ou seção. Preserve a primeira pintura sem animação de entrada.
- Troque seleção, conteúdo, URL aplicável e foco no mesmo quadro. Nunca aguarde a animação para liberar a próxima ação.
- Oriente o deslocamento pela posição relativa das abas. Anime o texto do título dentro do alvo fixo e faça o conteúdo acompanhar em até 45 ms.
- Parta de 14 px na horizontal. Reduza o percurso se faltar espaço. Mantenha todo o conteúdo legível durante o trajeto.
- Faça o símbolo selecionado reagir com o gesto do destino. Escalone as peças do ícone em até 55 ms entre elas e 110 ms no total.
- Reinicie apenas o efeito da troca efetiva. Não remonte formulários nem perca edição, rolagem, histórico ou foco por causa do movimento.
- Prove ida, volta, troca rápida, tecla, toque, clique e Voltar/Avançar quando houver rotas. Exija o mesmo destino final sem fila ou rolagem horizontal.
- Comprima o botão a `scale(.97)` só em `:active`. Solte com `transform .2s ease-out` sem ultrapassar 1. Reserve o rebote ao interior.
- Em listas, escalone apenas conteúdo interno em até 40 ms por item e menos de 150 ms no total.
- Reserve 120 a 160 ms à pressão e 125 a 220 ms ao balão. Mantenha-o aberto durante a consulta. Abra a ficha em até 250 ms e feche em 140 ms. Nunca atrase o gesto. Operações seguem os mínimos de `references/fases.md`.
- Use 125 a 200 ms em tooltip ou popover pequeno e 150 a 250 ms em dropdown, modal e drawer.
- Atualize busca, filtro, paleta de comandos e atalho repetido sem animação de entrada ou saída.
- Nomeie as propriedades (`transition-[opacity,transform]`, `transition-colors`); nunca `transition-all` nem `transition: all`. Layout que nunca se anima: `width`, `height`, `top`, `left`, `margin`.
- Compare os dois ajustes do aparelho. Exija os mesmos gestos, tempos e fases nas duas execuções.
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
