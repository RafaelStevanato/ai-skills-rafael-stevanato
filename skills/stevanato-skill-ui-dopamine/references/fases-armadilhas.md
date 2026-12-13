# Armadilhas das fases do botão: sintoma, causa medida e conserto (leia quando implementar as fases do zero, portar o molde ou depurar salto de 1 quadro)
Cada linha saiu de medida quadro a quadro numa tela real. Chave de busca = o sintoma. "Seção N" = seção de `references/fases.md`, que guarda a regra.
| Sintoma | Causa medida | Conserto |
|---|---|---|
| botão que monta já em `carga` fica parado e pálido por 500 ms | transição não roda na montagem; `@starting-style` com seletor mais fraco que a regra de fase perde na cascata | keyframes na carga curta (rodam na montagem) + `@starting-style` com o mesmo seletor da regra de fase |
| vermelho vira verde passando por bege turvo | `background-color` interpolado entre 2 matizes | tinta (seção 2) |
| trilho chega a 60% em 150 ms e rasteja | `scaleX` com ease-out | trilho linear (seção 2) |
| 2 rótulos legíveis juntos por 2 quadros | fades cruzados com o mesmo tempo | o que sai apaga em 45% do rolo; o que entra espera 30% e acende em 60% |
| 145 camadas compostas com 24 botões parados (5 sem elas) | animação infinita aplicada e pausada em repouso | peça fora do desenho em repouso (seção 5) |
| o selo some em 1 quadro no fim do feito | regra de fase que redeclara `transition` sem a parte do `display` | repita `display ... allow-discrete` em toda regra que redeclara a `transition` da peça |
| halo some em 1 quadro (alfa 0,9 -> 0) e renasce cheio | cortar `animation` não dispara transição: ela não parte de valor animado | 2 números por `@property` (pulso animado x força que transiciona), multiplicados no `color-mix` da cor do halo |
| halo apaga rápido demais (3/4 do alfa em 58 ms) | `ease-out` em fade curto | fade linear no tempo do rolo do rótulo |
| 1 quadro em opacidade 1 antes do fade (40% das trocas; 100% com CPU 4x mais lenta) | efeito passivo roda depois da pintura fora de evento discreto | dispare a animação em efeito de layout, antes da pintura |
| o 3º Esc fecha o `<dialog>` no meio da carga | o Chromium só deixa cancelar 2 eventos `cancel` seguidos | barre `Escape` no `keydown`; o `cancel` fica de reserva |
| botão preso no rótulo da espera | o seletor de arquivo fechou sem escolha e o framework não entrega `cancel` do `input[type=file]` | `addEventListener('cancel')` no input + volta ao repouso em todo retorno cedo |
| 2º arquivo solto durante a carga some calado | a carga mínima de 1,2 s alargou a janela da trava | trava e aviso (seção 4) |
| bandeja vazia por 0,7 s com o botão em `feito` | 2 gravações cruzadas: a 1ª tirou o fantasma com a tela ainda segura pela 2ª | o fantasma só sai quando a linha real chega; nome ocupado lido do estado vivo, não da tela segura |
| a linha pisca quando o fantasma vira linha real | o fantasma saía em opacidade 1 e a linha real entrava em 0,35 | troca sem piscar (seção 5) |
| anel do pulso vira 2 parênteses | contêiner que rola recorta o `outline` em cima e embaixo | sem anel em vão apertado (seção 2) |
| botão desce 14 a 16 px quando a frase chega | faixa de status ou diálogo de altura livre | altura fixa (seção 5) |
| visto, aro e tinta somem em 1 quadro no clique seguido | o botão remonta e nasce do repouso pelo `@starting-style` | no clique, leia do botão antigo a opacidade do selo e do glifo, o raio da tinta e o traço do visto; o novo parte deles no `@starting-style` |
| o visto some em 1 quadro quando o `feito` vai direto à `carga` | só a regra do `feito` tinha `transition` no traço | `transition` de base no traço do visto (150 ms) |
| a prova lê opacidade 0 com movimento reduzido | reset global de `transition-duration: 0.01ms`: a 1ª amostra pega o valor de partida, que nunca é pintado | descarte a 1ª amostra da fase |
| o filme diz "sem salto" e há salto | 1 quadro a cada 90 ms não vê 16 ms | amostre por `requestAnimationFrame` |
| O verificador acusa `repouso` no SVG após gravar com o mouse sobre o botão | A volta ao estado de hover ainda anima o ícone por 520 ms. No exemplo, a medição aos 3420 ms falhou | Espere o término das transições finitas antes de medir. Aos 4160 ms o mesmo gesto passou. Não ignore animação contínua |
