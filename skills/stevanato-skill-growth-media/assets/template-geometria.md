# TEMPLATE-GEOMETRIA: mapa 2/4 de `assets/template.html`, DOM por beat, constantes JS e posições CSS (leia em re-layout 9:16 ou 1:1, ao criar elemento novo ou quando a headline estoura)
- Todo elemento é `position:absolute` (classe `.abs`) dentro de `#stage`. Elemento novo: ponha dentro de `#stage` e posicione em px.
- Posição CSS mora no `<style>`; posição JS mora no script.

## DOM por beat
| Beat | Ids | Classes |
|---|---|---|
| quadro | `#stage` `#bgGlow` `#dots` `#brand` | `.abs`, `.wordmark` |
| A | `#hl1` `#phone` `#screen` `#screenImg` `#notch` `#ring` `#dot` | `.hl` |
| B | `#hl2` `#hero` `#heroBefore` `#heroAfter` `#beam` `#beamTrail` `#scanGrid` `#tagBefore` `#tagAfter` `#pills` | `.tag`, `.pill` |
| C | `#wallWrap` `#wall` `#topFade` `#botFade` `#hl3` `#sub3` `#spark` | `.t` |
| D | `#hl4` `#car` `#track` `#sc0` a `#sc2` `#showChip` `#proof` `#stars` | `.sc`, `.bef`, `.aft`, `.stars` |
| E | `#wipe` `#end` `#endGlow` `#orbs` `#orb0` a `#orb5` `#endLogo` `#endHl` `#endChip` `#endBtn` `#btn` `#btnArrow` `#endFoot` `#tap` | `.orb`, `.chip` |
- Headline: `words()` gera, por palavra, `<span class="w"><span class="wi">...</span></span>`, com `<br>` entre as linhas. A `.w` de fora corta (`overflow:hidden`) e a `.wi` de dentro desliza: é a máscara que faz a palavra entrar e sair. Palavra de acento vai dentro de `<em>`.
- Headline que estoura: cada linha ocupa cerca de 94px a 82px (104px no end card, a 92px); o teto de linhas por beat está na tabela de beats de `references/video.md`.

## Constantes e números de palco no JS
| Nome | Valor no script | Significado e quando mudar |
|---|---|---|
| `TAP` | `CONFIG.tap` | alvo do dedo e origem do crescimento do hero |
| `HERO` | `{ x: 240, y: 392, w: 600, h: 744 }` | caixa do hero no beat B; `y` é o número mais importante do 9:16 |
| `PILL_POS` | `[{ left: 70, top: 560 }, { left: 690, top: 780 }, { left: 110, top: 1010 }]` | posição de cada uma das 3 pills de benefício |
| `SC_W`, `SC_GAP` | `570`, `44` | largura e vão do card do showcase: o card `i` fica em `left: 255 + i * (SC_W + SC_GAP)` (passo de 614) e `carTo(i)` vale `-i * (SC_W + SC_GAP)` |
| `orbData` | 6 x `{ x, y, r }` | miniaturas flutuantes do end card, presas às bordas do quadro (4 cantos, 2 meios de lado); a pilha central (headline, chip, botão, rodapé) é o que tem de ficar legível |
| `WALL_CENTER` | `24` | célula central da grade 7x7; mostra a imagem `after` do hero |
| grade da parede | 7 colunas de 210px, vão de 22, 49 tiles de 210x262 | a fórmula que escolhe a imagem de cada célula está em `assets/template-config.md` |
| saída do telefone | `tl.to('#phone', { y: 1150` | o telefone desce `y` px: `top` + `y` tem de passar da altura do palco |
| alvo do hero ao encolher | `left: 540 - 105, top: 675 + 60 - 131` | célula central da parede: centro do palco (540, 675) + `y: 60` da parede - meia tile (105, 131) |
| anel do toque no botão | `tl.fromTo('#tap', { left: 640, top: 870` | ponto de palco sobre o `#btn`; acompanha `#endBtn` |

## Posições CSS (palco de 1080x1350)
| Seletor | Posição |
|---|---|
| `html,body` e `#stage` | 1080 x 1350 (`width:1080px;height:1350px`) |
| `.hl` (toda headline) | `top:128px;left:60px;width:960px` e `font-size:82px` |
| `#brand` | `top:58px`, centralizado |
| `#phone` | `left:280px;top:392px;width:520px;height:1100px`, com `padding:16px` (tela útil de 488x1068) |
| `#sub3` | `top:246px` (style inline na marcação) |
| `#car` | `top:372px;width:1080px;height:708px`; o `#track` fica dentro, em `top:0` |
| `#showChip` | `top:1108px` |
| `#proof` | `top:1196px` |
| `#wipe` | círculo de 3400x3400 com centro em `left:540px;top:1350px` (meio da base do palco) e `z-index:60` |
| `#endLogo` | `top:330px` |
| `#endHl` | `top:440px` e `font-size:92px` |
| `#endChip` | `top:710px` |
| `#endBtn` | `top:840px` (o `#btn` tem `height:110px`) |
| `#endFoot` | `top:1010px` |
| `#topFade`, `#botFade` | gradientes de `height:560px` (topo: esconde a parede atrás da headline e do `#sub3`) e `height:260px` (base) que esmaecem para `--page` |
