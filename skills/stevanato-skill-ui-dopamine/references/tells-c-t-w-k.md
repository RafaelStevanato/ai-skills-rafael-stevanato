# Catálogo de tells C, T/W e K (leia quando varrer cor, tipografia, copy ou componentes na EVALUATE ou no auto-check pré-entrega da BUILD)
Fonte: destilado de [the pols.dev anti-slop design law](https://pols.dev/slop.md) | uso: varredura da EVALUATE e auto-check pré-entrega da BUILD.
Catálogo: 98 tells | este arquivo cobre os eixos 1 a 3 (C 15, T 10, W 3, K 27 = 55 tells) | eixos 4 a 6 (L, M, X) ficam em `references/tells-l-m-x.md`.
## Source and severity rules
- Busque o tell neste catálogo pelo ID (grep do ID).
- Confronte cada tell com o texto da coluna "Como reconhecer".
- Defina a severidade: crit = quebrado (violação de regra absoluta) | major = assinatura de slop reconhecida | minor = padrão adotado sem intenção.
- Registre cada tell 1 vez por página | cite a pior ocorrência.
- Confira o premium pair em `references/premium.md` antes de registrar o tell | nunca registre a versão elaborada (crafted).
- Pontue os tells registrados com `references/pontuacao.md`.
## C - Color & Light (Axis 1)
| ID | Tell | Sev | Como reconhecer |
|---|---|---|---|
| C1 | Blue->purple gradient | major | Gradiente suave azul-roxo em qualquer lugar (fundos, botões, bordas, avatares); gradiente brilhante de 2 matizes vizinhos também conta; é a jogada de slop mais reconhecível (nome na comunidade: "AI purple problem"). |
| C2 | Purple default palette | minor | Roxo como matiz de marca sem exame; suba para C1 quando houver gradiente com azul. |
| C3 | Pastel candy gradient background | major | Amarelo-manteiga->pêssego->leite de morango (família `#ffe6a8`->`#ffc0da`), menta para lavanda ou banhos sherbet preenchendo página ou seção. |
| C4 | Drifting aurora blobs | major | 2-4 blobs radiais grandes e borrados com ~0.5 opacity, em geral com `mix-blend-mode: multiply` + `blur()`, fundidos numa aurora pastel atrás do conteúdo; hex apagado não salva. |
| C5 | Radial glow halo behind an object | major | Bloom concêntrico centrado atrás de um objeto hero; cor quente não salva halo simétrico: a luz vem de uma direção ou não existe. |
| C6 | Cool blue-charcoal dark default | major | Base "serious dark product" azul-ardósia/índigo (~`#0c0e15`), painéis mais azulados e acento lilás/pervinca; é o dark que ninguém escolheu, gêmeo noturno de C1 e igualmente padrão. |
| C7 | Cream/beige "editorial" default | minor | Creme/osso quente como fundo reflexo de "tasteful premium" (o novo azul-roxo); vira major quando carrega a marca inteira em todas as superfícies. |
| C8 | Slop gray (UI-kit neutral) | minor | Família gray-100/200 (`#f3f4f6`, `#eceef2`, `#e7ecf3`) como faixa de rodapé, fill de card ou base da página: wireframe deixado no padrão. |
| C9 | Saturated accent sprayed everywhere | major | 1 matiz vívido de saturação média na palavra de acento, no eyebrow dot, no fill do botão e nos labels ao mesmo tempo; acento premium é tonal (valor deslocado, dessaturado), não cor de cartaz. |
| C10 | Colliding colors / muddy wash | major | 2 matizes saturados sem relação brigando; acento que não pertence a nenhum sistema; envelope opaco marrom/cinza-bege sob um componente fino. |
| C11 | Hard color seams between sections | major | Gradiente/glow que morre no limite da seção; a página deve resolver a cor de uma seção na seguinte (quebra deliberada, como rodapé pisando em piso próprio, é válida). |
| C12 | Background glow blob | minor | Radial suave de acento sangrando de canto/borda de seção escura por "atmosphere"; a versão cortada é X12. |
| C13 | Gradient-filled headline text | major | `background-clip: text` vertendo magenta-roxo-ciano (ou azul-ciano) em tipo display. |
| C14 | Banded gradient | minor | Transição grande de cor com listras visíveis e sem grain/dither; premium pair: gradiente granulado (noise dithered) lê como caro. |
| C15 | Full-page grid / graph-paper background | major | Grade modular tênue (em geral com máscara radial) sob a página inteira, mesmo com baixa opacidade; premium pair: micro-grid denso e texturizado atrás de 1 painel, ou marcas blueprint esparsas (ticks de régua, crop marks). |
## T - Typography | W - Copy (Axis 2)
| ID | Tell | Sev | Como reconhecer |
|---|---|---|---|
| T1 | Google-shelf signature face | major | Identidade por default grátis do Google. Consulte "T1 Fontes" no fim. Inter como body é aceito. Inter como assinatura é o tell. |
| T2 | Recognizable slop pairing | major | Fraunces+Work Sans, Space Grotesk+Inter, Sora+JetBrains Mono ou qualquer par serif-display+sans limpa reutilizado entre marcas. |
| T3 | Didone-as-luxury reflex | major | Bodoni/Didot/Playfair escolhido porque algo "needs to feel expensive", em geral em caixa alta com letterspacing; Didone escolhida no piloto automático é slop. |
| T4 | Mono as the house voice | minor | Monospace em copyright, eyebrows, legendas e labels por toda parte para sinalizar "technical"; mono só é correta para dado genuíno (timestamps, códigos, preços, tabelas). |
| T5 | One label treatment everywhere | minor | O mesmo figurino de caixa alta espaçada (ou mono) em eyebrow, botões, números de figura, nav e colophon ao mesmo tempo; papéis diferentes pedem tratamentos diferentes. |
| T6 | Letterspaced serif wordmark | minor | Nome da marca em serif caixa alta com tracking largo e nada mais: logo "luxury" instantâneo (gêmeo SaaS: K12). |
| T7 | Multi-line headline + dangling accent | major | Linha display quebrada em 3-4 linhas empilhadas; pior quando a única palavra de acento colorida/itálica fica sozinha na última linha; mantenha display em 1-2 linhas compostas com 1 ênfase coerente. |
| T8 | Cramped display type | major | Números/palavras grandes com tracking negativo até os glifos quase se tocarem e separadores soterrados ("0·fail"); tipo grande precisa de ar. |
| T9 | The "tasteful" font swap | minor | Troca por alternativa boa conhecida (Clash Display, General Sans, Big Shoulders, Newsreader, Instrument Serif, Bricolage) porque é a escolha segura da reputação; escolher tipo por reputação e não pelo brief é o tell. |
| T10 | Novelty rounded display + system body | major | Display arredondada gorda (Baloo, Fredoka, Chewy, Lobster, Bagel Fat One) em títulos, wordmark e preços sobre body system-ui padrão. |
| W1 | Em dashes as AI voice | minor | Copy carregada de em dashes (travessões), o tell clássico de escrita de IA; troque por hífen, dois-pontos ou divida a frase. |
| W2 | Wall of copy | minor | Muitas linhas empilhadas de texto de enchimento onde hierarquia e visuais deveriam carregar o sentido; premium é terso. |
| W3 | Fake-but-impressive metrics | major | Prova social inventada na copy: "velocity jumped 32%", nomes e cargos de clientes fabricados ("VP Engineering, Northwind Labs"). |
## K - Components & Ornament (Axis 3)
| ID | Tell | Sev | Como reconhecer |
|---|---|---|---|
| K1 | Icon-pack icons everywhere | minor | Ícones de linha fina uniformes (lucide-react e afins) em toda feature/seção; cobre também versões "custom" redesenhadas dos mesmos glifos genéricos e emojis no lugar de ícones; premium pair: set sob medida com construção inventada. |
| K2 | Pill / eyebrow badge | minor | A cápsula acima do headline do hero (ícone minúsculo + texto curto): decoração padrão de hero. |
| K3 | Glowy pill buttons | major | Botões totalmente arredondados com fill em gradiente e glow borrado suave embaixo. |
| K4 | Oversized icon in a colored tile | major | Ícone grande centrado em quadrado/círculo arredondado preenchido como visual de hero ou bullet de feature. |
| K5 | Floating/bobbing cards | minor | Cards sobre o hero que sobem e descem ou flutuam em loop: movimento decorativo sem propósito. |
| K6 | Kitchen-sink card | major | 1 card empilhando icon-tile + category pill + tag pills + divisor hairline + preço grande + CTA glowy; a assinatura única mais clara. |
| K7 | Fake macOS / app window | major | Janela CSS com bolinhas traffic-light e UI mock (kanban, avatares, status pills) como filler de hero; premium pair: UI de produto real, detalhada e totalmente populada, flutuando com profundidade, só quando existe UI de produto de fato. |
| K8 | Gradient pill with icon + text | major | Caixa/pill arredondada com fill azul-roxo contendo ícone mais label (em geral caixa alta): a pilha completa num elemento só. |
| K9 | Default CTA button pair | major | Primário em gradiente com seta final + glow, ao lado de ghost outlined ("See how it works"), mesmo raio médio. |
| K10 | Testimonial / quote card | major | Card largo com glifo grande de aspas, citação centralizada e avatar + nome + cargo; inclui aspas tipográficas decorativas gigantes em volta de qualquer linha. |
| K11 | Gradient-circle initials avatar | minor | Iniciais de 2 letras num círculo gradiente no lugar de foto; major quando o gradiente é azul-roxo. |
| K12 | Logo lockup (gradient tile + wordmark) | major | Ícone num squircle gradiente pequeno ao lado do nome em fonte geométrica genérica: o logo made-by-AI instantâneo. |
| K13 | Hairline light border on every box | minor | Outline de 1px com baixa opacidade (branco no escuro / cinza-claro no claro) como estilo padrão de card; premium pair: bordas da própria cor + elevação tonal (borda que se sente, não se vê). |
| K14 | Countdown timer | minor | Caixas DAYS/HRS/MIN/SEC fingindo urgência, termine algo ou não. |
| K15 | Accent-bar card | minor | Caixa escura com 1 linha brilhante numa borda para "add interest"; premium pair: a mesma ideia com silhueta inventada (chamfer, notch, bracket custom). |
| K16 | Fake code-snippet window | major | Painel escuro arredondado, traffic lights, aba `quickstart.ts`, chamada de SDK de brinquedo, paleta keyword roxa/string verde em JetBrains Mono. |
| K17 | Floating tag pinned to an image | minor | Chip de info pequeno ("28°C & clear") colado no canto superior esquerdo de imagem ou caixa gradiente. |
| K18 | Inner-glow box / pulsing live dot | minor | Chip com borda iluminado por dentro; ponto de status com anel de glow que expande. Status vivo real (sessão ao vivo, sincronização em curso) pode ter pulso sutil de opacidade (`references/dopamina.md`). |
| K19 | Dot under the active nav item | minor | Ponto solitário como estado ativo; premium pair: mudança de peso/cor no tipo, ou indicador de aba deslizante genuíno (na troca de tab ele muda de lugar no mesmo frame, sem animação: `references/dopamina.md`). |
| K20 | Eyebrow tick | minor | Hairline de ~30px (em geral com fade gradiente) ao lado do label kicker para parecer "designed". |
| K21 | Unrounded hairline rules as decoration | minor | Linhas de ponta quadrada fingindo estrutura: divisores ao lado de parágrafos, trilhos ao longo de listas. |
| K22 | Metadata as tinted pill chips, everywhere | minor | Toda categoria/status/tag embrulhada em pill colorida: kit de componente de dashboard, não marca. |
| K23 | Faked or missing logos | major/minor | Faked (major): marcas inventadas, clientes falsos, fileiras uniformes de ícones de pack como filler; Missing (minor): sem marcas sociais/de integração reais onde dariam legitimidade; marcas reais, 1 tamanho, 1 tratamento discreto = premium. |
| K24 | Icon or logo in a box | minor | Qualquer marca parada em tile/chip/círculo preenchido; premium pair: a marca nua, dimensionada e colorida com intenção. |
| K25 | Botched glass | major | Banding/pixelização do blur sobre fundo chapado, sombra/glow vazando abaixo, halo em repouso ou blur que estoura no hover; blur ruim é pior que nenhum; premium pair: liquid glass real sobre fundo que vale refratar (ver `references/premium.md`). |
| K26 | Grain over content | minor | Camada de noise sobre texto, ícones ou painéis, turvando a legibilidade; grain pertence ao substrato; 1 palavra display mascarada de propósito é a exceção permitida. |
| K27 | AI-brand convergence kit | minor | Logo mark orbital/orbit-ring + azul corporativo + sans geométrica genérica (em geral nome terminado em -AI/-ly); cite a marca e a paleta realmente mostradas, a vibe sozinha não é evidência. |

## T1 Fontes (rotação rejeitada para assinatura)
- sans: Inter, Space Grotesk, Sora, Syne, Archivo, Onest, Darker Grotesque, Geologica, Hanken Grotesk, Spline Sans, Schibsted Grotesk, Gabarito, Figtree, Quicksand
- serif: Fraunces, Cormorant, Bodoni/Didones, Playfair, Petrona, Hedvig Letters Serif, Brygada 1918, Young Serif
- mono: JetBrains Mono, IBM Plex Mono, Spline Sans Mono, Fragment Mono
