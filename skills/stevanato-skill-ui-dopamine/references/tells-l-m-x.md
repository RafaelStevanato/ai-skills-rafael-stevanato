# Catálogo de tells L, M e X (leia quando varrer layout, motion, interação ou execução na EVALUATE ou no auto-check pré-entrega da BUILD)
Severidade (crit, major, minor), registro 1 vez por página e conferência do premium pair: siga as regras de fonte e severidade em `references/tells-c-t-w-k.md`.
Catálogo: 98 tells | este arquivo cobre os eixos 4 a 6 (L 21, M 8, X 14 = 43 tells) | eixos 1 a 3 (C, T, W, K) ficam em `references/tells-c-t-w-k.md`.
Pontuação: `references/pontuacao.md`.
## L - Layout & Composition (Axis 4)
Limite o eixo 4 a 40 quando este grupo tiver ≥3 tells major (teto composto: `references/pontuacao.md`).
| ID | Tell | Sev | Como reconhecer |
|---|---|---|---|
| L1 | Default hero stack | major | Eyebrow -> headline -> subline -> botão primário + link secundário, centrados no meio; layout slop mesmo com tipo e cor bons. |
| L2 | Split hero / hero + right panel | major | Coluna esquerda (kicker, headline grande, subline, 2 botões, fileira de stats) + visual/painel de produto emoldurado à direita; o esqueleto é o tell, não qualquer peça. |
| L3 | Three-tier pricing preset | major | Cards Free/Pro/Enterprise, pill sobre o título, "$X /mo", lista de checkmarks e card do meio "MOST POPULAR" brilhando. |
| L4 | Pre-footer CTA slab | major | Caixa gradiente arredondada em largura total: headline centrado, byline "no credit card required", 1 botão escuro + 1 claro. |
| L5 | Kicker + serif-H2 section head | minor | Kicker minúsculo de acento em caixa alta ("HOW IT WORKS") sobre headline serif médio abrindo toda seção; major quando abre 3+ seções. |
| L6 | Small-label-over-big-heading | minor | L5 generalizado além das serifs: label mono/caixa alta sobre heading grande como molde para abrir qualquer seção. |
| L7 | Big serif statement block | minor | Kicker + 1 sentença serif grande com 1 palavra de acento em itálico como batida de "philosophy". |
| L8 | Inset enquire island as default closer | minor | O painel arredondado flutuante (kicker + headline serif + lead + form) como CTA de fechamento, sempre. |
| L9 | Email-pill + button form | minor | Input de e-mail em pill longa ao lado de botão pill: a linha de captura mais repetida que existe. |
| L10 | Image card with overlay caption | minor | Tile retrato, scrim gradiente embaixo, label meta em caixa alta, nome serif e seta de link. |
| L11 | Flat fill under everything after the hero | major | Hero atmosférico e depois toda seção cai num campo chapado escuro/creme com caixas; a página inteira precisa de atmosfera, não só a dobra. |
| L12 | Numbered steps beside a vertical rail | minor | Itens 01/02/03 ao longo de uma régua; pior com pontas quadradas (também K21). |
| L13 | Filled + outlined button pair | major | Primário sólido ao lado de secundário ghost como linha de ação padrão, em qualquer cor/raio. (só em hero e CTA de landing; em app o botão de ação segue a família de `references/botoes.md`) |
| L14 | Standard footer | minor | Wordmark + tagline, régua, 4 colunas de links sob labels em caixa alta, régua, copyright com despedida fofa: correto, esperado, sem ideia. |
| L15 | The SaaS meta-skeleton | major | Clone Stripe/Linear/Vercel: hero 2 colunas -> 3 cards de feature com icon-tile -> troca por abas -> cards de preço -> acordeão FAQ -> CTA slab -> rodapé multicoluna; conta como 1 major E cada bloco presente conta por si, e é assim que o teto composto dispara. |
| L16 | Hero doesn't own the fold | major | Hero menor que o viewport com a próxima seção espiando desalinhada; o primeiro frame é acidente, não composição. |
| L17 | Content flung to far edges | minor | 2 clusters colados em bordas opostas com um abismo morto no meio (rodapés assimétricos por padrão); use simetria e grid real, salvo assimetria composta. |
| L18 | Fixed background trailing the scroll | minor | 1 folha `position: fixed` arrastada atrás de toda seção (e do nav): textura estática fantasiada. |
| L19 | Recycling your own house style | major | As mesmas 5 formas de seção entre briefs com paleta nova: tema repintado, não design; exige contexto de portfólio, senão Unverifiable. |
| L20 | Botched oversized footer wordmark | major | Palavra de marca gigante colada sem composição: fora de centro, caixa alta cortada, gradiente brigando com o fundo, fonte padrão sem tratamento; premium pair: ancorada rente à borda inferior, sobre a textura, com caixa e espaçamento deliberados, sangrando de propósito. |
| L21 | Repeated section template | major | 3+ seções (ou 3+ blocos seguidos: cards idênticos com ícone + heading + 2 linhas) sobre o mesmo esqueleto grid/card/coluna, com só conteúdo, ícone ou cor trocados; o autoclone é o tell, não um bloco isolado (L15 é a sequência da página, este é a repetição dentro de 1 página). |
## M - Motion & Interaction (Axis 5)
| ID | Tell | Sev | Como reconhecer |
|---|---|---|---|
| M1 | Invisible-content trap | crit | Conteúdo que começa em `opacity:0` / transladado para fora e é revelado por JS ou scroll timeline; cobre `animation-timeline: view()`, toggles de IntersectionObserver e `initial={{opacity:0}}`; se a revelação nunca dispara, a seção SUMIU; conteúdo é visível por padrão (regra absoluta 1). |
| M2 | Hover boop | minor | Botão sobe (translateY) ou escala no hover; botões não se movem, mude o estado de forma limpa (troca de fill/cor, ícone desliza). |
| M3 | Underline-fill hover | minor | Sublinhado que cresce/varre/viaja em links ou botões ghost. |
| M4 | Default card hover-lift | minor | Translate-up + bloom de sombra em volta + borda de acento brilhante em todo grid de cards. |
| M5 | Sun-and-moon theme toggle | minor | A pill padrão com um knob deslizando entre sol e lua. |
| M6 | Botched fill animation | major | Caps virando de reto para arredondado no meio da transição (scaleY numa forma arredondada), preenchimento parcial da trilha, ease gaguejante; motion meio construído grita slop. |
| M7 | Dead page | major | Nenhum motion autoral: nav estático, nada responde a scroll ou hover; "Boring/static" é rejeição por si só; calma é permitida, morta não. Aqui "motion autoral" = resposta de estado (hover, foco, clique, carga); a falta de motion decorativo nunca é tell (teste de corte de `references/dopamina.md`). |
| M8 | Dead controls / fake interactivity | crit | Abas, acordeões, toggles ou botões que parecem vivos e não fazem nada ao clicar, ou props vestidos de controles (regra absoluta 6); verifique com um clique real. |
## X - Execution & Craft (Axis 6)
Família "broken, not designed" | X1, X2, X3, X5, X11, M1 e M8 são as regras absolutas do `SKILL.md`.
| ID | Tell | Sev | Como reconhecer |
|---|---|---|---|
| X1 | Nothing actually centered | crit | Números flutuando no alto de círculos, glifos baixos em tiles, labels fora de eixo em pills; armadilhas de SVG: `text-anchor: middle` sem `dominant-baseline`, centro óptico vs bounding-box; dê zoom e verifique. |
| X2 | Content sliced by an edge | crit | Caps raspados, controles sem os pixels de cima, descendentes sumindo em bordas, por clip-path, notches, `overflow:hidden`, alturas fixas; "Clear the cut": o conteúdo deve ficar inteiro dentro da região visível. |
| X3 | Ragged comparison columns | crit | Colunas de preço/plano/feature em que títulos, preços, início de listas e sobretudo botões ficam em alturas diferentes porque o tamanho da copy empurrou as linhas; exija alturas iguais, CTAs ancorados embaixo e baselines compartilhadas. |
| X4 | Text jammed against the edge | major | Copy beijando a borda do viewport/container sem gutter (marcas d'água cortadas de propósito são exceção). |
| X5 | Unreadable contrast | crit | Texto próximo demais do fundo em valor, pior em botões preenchidos; toda string deve se afastar do fundo por uma diferença real de valor. |
| X6 | Default all-around shadow | major | Sombra suave simétrica espalhada em todos os lados de tudo por reflexo: a assinatura "float it on a fluffy cloud"; premium pair: apertada, baixo offset, direcional, tingida para a superfície/elemento, ou profundidade por tom sem sombra. |
| X7 | Fake shadow (second box) | major | Retângulo offset literal/elemento duplicado imitando sombra para driblar uma regra de no-shadow: contornar a regra é pior que a sombra. |
| X8 | Botched shadow (hard-edged box) | major | Silhueta sólida deslocada atrás da caixa. Diferencie a base tátil integrada ao botão, que encurta sob pressão e mantém o alvo estável (`references/visual.md`). |
| X9 | Bloom = blurred self-copy | major | Glow/sombra que é o próprio contorno do elemento borrado e deslocado: adesivo com halo, acumulando nas laterais, nunca se misturando. |
| X10 | Off-center strike line | major | Barra de tachado/redação flutuando fora do centro óptico real dos glifos (meça contra o x-height real). |
| X11 | Clipped at a section overlap | crit | Conteúdo que deveria continuar sob um painel/folha sobreposto, guilhotinado na costura pela borda da camada superior ou por `overflow:hidden`. |
| X12 | Cut-off glow | major | Glow cortado pela borda da seção, terminando em linha dura: a borda acidental num efeito "premium". |
| X13 | Hard image seams | major | Imagem full-bleed encostando em seção chapada com linha visível; correção premium: mascare os pixels da própria imagem com fade longo de muitos stops, seção alta e cor de página contínua, nunca com overlay de cor e nunca com scrim terminando no limite. |
| X14 | Focus states stripped | major | `outline: none` (ou `:focus` suprimido) em elementos interativos sem substituto visível, deixando a navegação por teclado invisível; irmão de X5: as leis de legibilidade valem para quem usa teclado; verifique no código ou tabulando numa página viva. |
