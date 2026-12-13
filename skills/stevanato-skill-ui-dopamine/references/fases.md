# Fases do botão: estados, cadência, peças, efeito e prova (leia quando criar ou alterar botão de ação, carga, confirmação, diálogo ou feedback de ação)
Use fases para operações com trabalho, confirmação ou resultado. Consulte `references/botoes.md` para a família e `references/fases-armadilhas.md` para erros de implementação.

## 1. Contrato de fases (atributo `data-fase` no botão; sem atributo = `parado`)
| Fase | Entra quando | O botão mostra | Fica no mínimo |
|---|---|---|---|
| `espera` | a ação abriu uma superfície e depende do operador (seletor de arquivo, card de confirmação, diálogo, menu, impressão) | aro tracejado que marcha + fôlego de luz + rótulo do que falta | enquanto a superfície está aberta; fechar sem agir volta ao repouso, sem visto |
| `carga` | o trabalho roda | arco que gira no aro + trilho que anda em velocidade constante + rótulo no gerúndio + `aria-busy="true"` | 1200 ms; 500 ms na curta (`data-ritmo="curta"`), mesmo se o trabalho acabou antes |
| `feito` | o trabalho deu certo | o arco fecha o aro, o visto se desenha dentro dele e a cor de feito abre a partir do ícone | 1400 ms; 1000 ms na curta |
| `erro` | o trabalho falhou ou a entrada foi recusada | o mesmo fecho com X, cor de erro e tremor de dentro; causa + conserto na faixa de status | 1800 ms |
| `assenta` | depois de `feito` ou de `erro` (`data-desfecho`) | a cor recolhe ao ícone, o ícone volta e, depois de `feito`, 1 pulso de contorno sai do botão | 600 ms; termina na cara de repouso |
| `nega` | clique em ação que não vale agora | tremor do ícone e do rótulo + motivo na faixa de status | 360 ms |
- Ordem: `carga -> feito -> assenta -> parado`, com `espera` antes só quando a ação abre superfície. No ciclo nenhuma fase some nem fica abaixo do mínimo; ritmo diferente só com `BRIEF:`.
- Navegação, prévia, seleção, tema e dispensa respondem pelo próprio estado. Preserve a ação seguinte sem simular carga, gravar progresso ou exibir visto.
- 1 só glifo (o aro) atravessa `espera`, `carga` e `feito`: o último quadro da carga é o 1º do feito. Nunca troque um spinner por um ícone de check.
- Fonte dos tempos: as constantes do módulo de fases (no molde, `S/assets/fases/fases.js`), entregues ao CSS por variável; o CSS não guarda ms cru.
- Projeto que já tem módulo de fases: valem os tempos e as peças dele. Estenda; não troque pelo molde.

## 2. Peças (só elas se movem; o botão não)
- Invariante: o retângulo do botão é igual em toda fase e em todo viewport (0,5 px). Peça de dentro se move por `transform`, `translate`, `opacity` e `clip-path`.
- Aro: tracejado na espera | arco de 30% que gira na carga | arco que se desenha de 0 a 100% no tempo da carga curta | fechado, com o visto, no feito.
- Trilho: faixa de luz que cruza o botão por `translateX` linear, com a frente marcada; vai a 88% na carga e fecha no feito.
- Tinta: a cor de feito (ou de erro) é um disco que abre do centro do ícone por `clip-path: circle()`, por cima do fundo. Nunca transicione `background-color` entre matizes.
- Rótulos: os rótulos de todas as fases ficam empilhados na mesma célula de grid (o mais largo define o vão) e trocam por rolo de 320 ms.
- Pulso: `outline` que abre e apaga no `assenta`. Em vão apertado ou contêiner que rola, sem anel (`data-pulso="dentro"` no molde): ficam o disco que recolhe e o ícone que assenta.
- Troca de peça entre 150 e 480 ms, sempre por token ou variável.

## 3. Onde o efeito cai
| Ação | O trabalho roda | A tela mostra |
|---|---|---|
| seletor de arquivo (anexar) | depois da escolha | botão de origem em `espera` até a escolha; depois `carga` e `feito` nele mesmo; fechar sem escolher volta ao repouso, sem visto |
| grava (criar, salvar, excluir) | no clique | fantasma do resultado no mesmo quadro; linha, contador e selo reais só junto do visto (segure o dado da tela e solte no `feito`) |
| lê ou baixa | de modo a acabar no fim da carga | o arquivo ou o dado cai junto do visto |
| cópia | no clique | confirme após o retorno da área de transferência, com ritmo curto |
| prévia de marco | primeiro toque ou foco | balão local imediato. Abra a ficha só por ativação deliberada (`references/trilha.md`) |
| abre superfície (card, diálogo, menu) | quando o operador confirma | botão de origem em `espera`; carga e visto rodam no botão que executa, dentro da superfície, e ela fecha sozinha depois do visto |
- Resultado que o sistema não vê (diálogo de impressão do navegador): só `espera`, sem visto e sem rótulo que afirme o feito.

## 4. Recusa, curso e clique seguido
- Não vale agora: `aria-disabled="true"` + `title` com o motivo; o clique roda `nega` e manda o motivo à faixa de status. Nunca `disabled` nativo.
- Em curso: o próprio botão ignora o clique; o Esc não fecha a superfície e os botões de saída dela tremem (`nega`).
- Gesto repetido durante a carga (2º arquivo solto, 2º envio): 1 trava por referência + aviso na faixa de status. Nunca perda calada, nunca 2 gravações com o mesmo nome.
- Clique seguido: `carga` sobre `carga` não reinicia peça | `feito` -> `carga` recolhe a tinta e o visto em 150 ms e recomeça o arco.
- Botão que remonta em fase parte do estado visual que o anterior mostrava, nunca do repouso.

## 5. Repouso, entrada e saída
- Em repouso nenhuma peça tem animação aplicada nem camada composta: selo e fôlego em `display: none`, entrada por `@starting-style`, saída com `display` na `transition` (`allow-discrete`).
- O que uma ação cria, abre, remove ou troca (superfície, linha, frase da faixa, botões) entra e sai por `opacity`. A saída espera a animação antes de desmontar.
- Navegação e filtro ficam fora: trocam a visão no mesmo frame (`references/dopamina.md`, seção 5).
- Fantasma de ação: entra por `opacity` no quadro do gesto. A linha real toma o lugar dele sem piscar: o que o fantasma já mostrava fica cheio e só o que é novo acende.
- Diálogo e faixa de status têm altura fixa pelo maior estado: a frase que chega nunca move botão.
- Halo do próximo passo (`references/botoes.md`, seção 2): apaga e acende por fator que transiciona, nunca por corte da animação; pausa enquanto algum botão está em `espera` ou `carga`.
- Movimento reduzido: as fases trocam na hora, pelos estados finais. Fica o tempo de leitura (carga 400 ms, curta 150 ms, feito 900 ms, erro 1800 ms); `assenta` e `nega` saem.

## 6. Molde e prova
- Projeto sem botão de fases: `cp` de `S/assets/fases/fases.css` e `S/assets/fases/fases.js` para a pasta de UI; troque os tokens do cabeçalho do CSS pelos do projeto.
- Porte o JS ao framework da casa (hook, store ou componente) sem mudar atributo, ordem nem tempo. `S/assets/fases/demo.html` mostra 1 botão de cada tipo de ação.
- Prova, com navegador: injete `S/scripts/fase_probe.js`. Grave 1 visão por vez (navegar fica fora da gravação), com `__fase.grava('<seletor das superfícies e das linhas>')`.
- Em cada gravação: 1 ciclo de cada tipo de ação da visão, mais cancelar a superfície, erro, clique em ação que não vale e clique seguido. Espere o fim da transição de hover após o repouso e rode `__fase.confere()` até o `resumo` dar `FALHA 0`.
- O probe acusa: ordem | cadência abaixo do mínimo | retângulo que muda na fase | peça ou superfície que surge, some ou salta mais de 0,5 de `opacity` em 1 quadro | troca no lugar com salto.
- Acusa também: carga sem `aria-busy` | `disabled` nativo | animação aplicada em repouso | clique sem fase (`REVISE`: confira se era dispensa ou resposta local visível, como o primeiro toque de uma prévia).
- Pronto quando o campo `phases` diferencia operações de gestos locais e, para operações, o probe deu `FALHA 0` em 1 viewport estreito e 1 largo.
