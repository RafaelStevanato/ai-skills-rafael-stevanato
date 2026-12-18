# TEMPLATE-CONFIG: mapa 1/4 de `assets/template.html`, o objeto `CONFIG` campo a campo, com cores e specs de asset (leia antes da 1ª edição de `index.html`)
- `CONFIG` é 1 objeto no topo do script e guarda tudo que é de marca e de produto. Campo opcional aceita `null` ou `[]`: imagem ausente vira placeholder rotulado, linha opcional some e nada quebra.
- Headline (`hook`, `reveal`, `scale`, `proofHl`, `cta.headline`): `*palavra*` ou `*várias palavras*` = cor de acento | `\n` = quebra de linha.
- Caminho de imagem: relativo a `index.html` (ex.: `a/web/03.jpg`). Imagem que pede outro enquadramento: recorte ou espelhe com PIL.

## Campos
| Beat | Campo | Tipo | Efeito |
|---|---|---|---|
| identidade | `brand` | string | wordmark, usado quando `logo` é `null` |
| identidade | `logo` | caminho ou `null` | marca no topo, centralizada, sobre o fundo claro |
| identidade | `logoOnDark` | caminho ou `null` | marca do end card; sem ele, `logo` invertido para branco |
| identidade | `colors` | objeto | os 5 tokens base (seção Cores) |
| A | `hook` | string | headline |
| A | `screen` | caminho ou `null` | captura alta, na largura do telefone, que rola; retrato de cerca de 488x1600 |
| A | `screenScroll` | número | px que a captura rola para cima (negativo) |
| A | `tap` | `{x, y}` | ponto do palco que o dedo toca: o hero cresce dele, dot e ring se centram nele |
| B | `reveal` | string | headline |
| B | `before`, `after` | caminho ou `null` | par do hero; o mesmo enquadramento nos 2 é o que vende a transformação |
| B | `beforeLabel`, `afterLabel` | string | tags sobre o hero: escreva o que as imagens mostram de fato |
| B | `benefits` | string[3] | pills de benefício; só as 3 primeiras renderizam (`slice(0, 3)`) e `PILL_POS` tem exatamente 3 posições |
| C | `scale` | string | headline |
| C | `scaleChip` | string | chip de apoio sob a headline |
| C | `gallery` | caminho[] | imagens de saída da parede (mecanismo abaixo) |
| D | `proofHl` | string | headline |
| D | `showcase` | `[{img, inset, insetLabel, tag}]` | exatamente 3 cards; `inset` = imagem pequena de "antes", `tag` = rótulo pequeno de "depois"; os 2 são opcionais e somem quando falsy |
| D | `showChip` | string | chip sob o carrossel |
| D | `proof` | `{stars, text}` ou `null` | linha de prova; `stars` liga as 5 estrelas; `text` aceita `**negrito**`; `null` remove a linha |
| E | `cta.headline` | string | headline do end card |
| E | `cta.chip` | string ou `null` | linha de reforço sob a headline; aceita HTML (entra por `innerHTML`); `null` ou `''` remove a linha |
| E | `cta.button` | string | rótulo do botão; a seta é um span à parte |
| E | `cta.foot` | string | linha pequena na base, em geral o domínio |
- **`tap` e `screenScroll` são 1 gesto:** o ponto tem de cair no alvo de `screen` depois da rolagem.
  - Para o pixel `(x, y)` de uma captura de largura `L`: `tap.x = 296 + x * 488 / L` e `tap.y = 408 + y * 488 / L + screenScroll` (296 e 408 = `left` e `top` do telefone + 16 de padding; 488 = largura útil da tela).
- **Galeria (mecanismo):** a lista é completada com `null` até 12 entradas (`Math.max(CONFIG.gallery.length, 12)`) e espalhada numa grade 7x7: a célula `i` recebe `gallery[(i * 3 + Math.floor(i / 7) * 5) % gallery.length]` e a célula central mostra `after`.
  - Entrada `null` vira placeholder; com poucas imagens distintas a fórmula põe a mesma imagem lado a lado.

## Cores
`CONFIG.colors` grava variáveis CSS em `document.documentElement` na carga:
```js
Object.entries(CONFIG.colors).forEach(([k, v]) => root.setProperty(`--${k}`, v))
```
- Defina só os 5 tokens base: `primary`, `accent`, `page`, `ink2`, `line`. `color-mix(in srgb, ...)` deriva os outros 6:

| Derivado | Argumentos do `color-mix` | Onde aparece |
|---|---|---|
| `--accent-deep` | `var(--accent) 82%, #000` | texto de acento sobre fundo claro |
| `--accent-soft` | `var(--accent) 45%, #fff` | acento sobre o end card escuro; feixe do scan |
| `--accent-tint` | `var(--accent) 14%, transparent` | chip `tint`, check das pills, brilho do fundo |
| `--primary-raised` | `var(--primary) 80%, var(--accent)` | brilho radial do end card |
| `--primary-deep` | `var(--primary) 70%, #000` | corpo do telefone, notch, tag de `beforeLabel` |
| `--warm` | `var(--page) 92%, var(--primary) 8%` | fundo de tile e de card |
- `page` com valor escuro: confira de novo `#topFade` e `#botFade`. Os 2 esmaecem para `--page` e passam a esconder as bordas da parede no sentido errado.

## Specs de asset
- Imagem real cai em caixa de tamanho fixo no CSS, com `object-fit:cover`. Alinham pelo topo (`object-position:50% 0%`: o topo da imagem sobrevive ao corte): `#heroAfter`, tile da parede, card do showcase e orb. `#heroBefore` e o inset cortam pelo centro.
- Os argumentos `w` e `h` de `ph`, `setImg` e `imgTag` dimensionam só o placeholder.

| Asset | Placeholder | Caixa | Nota |
|---|---|---|---|
| `screen` | 488x1600 | `#screen` 100% x 100%; imagem com `height:auto` | tem de ser alta: captura quadrada deixa o telefone quase vazio |
| `before`, `after` | 600x744 | `#hero` 600x744 | cerca de 4:5; iguale o enquadramento do par. Fora dessa proporção o par desalinha: `before` corta pelo centro e `after` pelo topo |
| `gallery` | 210x262 | tile da parede 210x262 | retrato |
| `showcase[].img` | 570x708 | `.sc` 570x708 | retrato; o card tem os 708px de altura do `#car` |
| `showcase[].inset` | 176x208 | `.bef` 176x208 | girado em `-4deg` |
| orbs | 150x188 | `.orb` 150x188 | recortados de `gallery`: o orb `i` usa `gallery[(i * 5 + 1) % gallery.length]` |
