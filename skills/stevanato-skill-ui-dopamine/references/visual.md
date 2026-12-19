# Visual: hierarquia, borda, cor, ícone, sombra e assinatura (leia quando criar ou mudar a aparência de uma tela)
Vale além do Contrato de `references/build.md` e das regras inegociáveis do `SKILL.md`. Tag entre parênteses = ID de tell (`references/tells-c-t-w-k.md`, `references/tells-l-m-x.md`).

## Hierarquia e layout (flat-first: espaço, peso e cor antes de caixa, borda ou sombra)
- Componha a tarefa principal no fundo da página. Use espaço e tipografia para agrupar conteúdo de leitura contínua.
- Reserve cards para superfície flutuante, objeto selecionável ou arrastável, item clicável de grade ou resumo independente que orienta uma decisão.
- Dê função a cada nível de superfície (`references/tokens.md`). Use uma borda comum para controles relacionados. Evite caixas dentro de caixas e sombras acumuladas (K13, K6, L21).
- Troque fileira de cards de KPI por faixa plana de números: rótulo apagado em cima, valor grande embaixo, `gap-x-12` entre itens, sem caixa, sem tile de ícone.
- Separe grupos com espaço primeiro, mudança de fundo depois (`bg-muted/40`) e borda fina por último.
- Use só a escala de 4 px (passos padrão do Tailwind). Nunca valor arbitrário como `p-[13px]`.
- Proximidade: espaço entre grupos >= 2x o espaço dentro do grupo; espaço entre seções >= 2x o espaço entre grupos (`gap-2`, depois `gap-6`, depois `gap-12`).
- Ênfase por peso e cor, não só por tamanho: no máximo 3 cores de texto (`text-foreground`, `text-muted-foreground`, 1 terciária) e 2 pesos.
- Título de app modesto: `<h1>` de página em `text-xl` a `text-2xl font-semibold tracking-tight`; `<h2>` de seção em `text-sm` a `text-base font-medium`.
- Atenue os concorrentes antes de destacar o foco: primeiro silencie texto e ícone secundários.
- Corte rótulo que o valor já explica (`ana@exemplo.com` dispensa "Email:"). Em par chave-valor, silencie o rótulo e destaque o valor.
- Nunca texto cinza sobre fundo colorido: use um passo mais claro ou mais escuro do matiz do fundo.
- Alinhe número à direita em coluna de tabela. Nunca centralize texto com mais de 2 linhas.
- Alinhe tamanhos de fonte diferentes na mesma linha com `items-baseline`, não `items-center`.
- Ícone inline na altura da linha (`size-4` com `text-sm`, `size-5` com `text-base`); acerto óptico com `translate-y-px` quando o glifo parece fora do centro.
- Texto de leitura em `max-w-prose` (65ch), nunca acima de 75ch. Nunca limite tabela ou shell de app com ele.
- Occam: entre 2 layouts que resolvem a tarefa, entregue o de menos nós de DOM, bordas, cores de superfície e raios. Apague todo `div` sem função de layout.
- Prägnanz: 1 escala de raio, 1 estilo de borda e 1 estilo de sombra por produto. Nunca misture raios no mesmo componente.
- Bana o cabeçalho dividido (título à esquerda, descrição à direita, mesma linha): empilhe título e texto de apoio. 1 subtítulo por bloco de título.

## Bordas e divisores (box test: apague card, borda, anel ou divisor; se o grupo ainda se lê, deixe apagado)
- Tire a borda sob título de página e de seção | entre seções da sidebar (use `gap-6` e rótulo de grupo apagado) | em volta de gráfico, junto com o card (gráfico no fundo da página, título em cima).
- Tabela: sem borda vertical de célula; 1 sistema de separação de linha: fio `divide-y divide-border/60` ou fundo no hover, nunca os 2.
- Mantenha limite visível em input, select e checkbox com contraste 3:1 contra o fundo (WCAG 1.4.11).
- No máximo 1 divisor estrutural entre regiões do chrome (sidebar | main); prefira mudança de fundo.
- Nunca escureça borda para consertar hierarquia fraca: conserte espaço e peso.
- Depois de apagar um card, aplique a regra de proximidade e devolva um título se o grupo perdeu o nome; senão o conteúdo fica solto.

## Cor (1 significado por cor; botão de ação veste a cor da família)
- Aplique a hierarquia de `references/botoes.md`. Em listas, destaque a linha em foco pelo fundo, sem apagar as demais ações.
- Use um acento principal por tema. Preserve o significado de seleção, atenção, conclusão e erro ao trocar a paleta.
- Mantenha o contraste de texto no botão e a leitura da borda contra a superfície vizinha. Estado selecionado ganha forma visível além da cor.
- Badge neutro por padrão (`bg-muted text-muted-foreground`); colorido só quando codifica estado sobre o qual o usuário age.
- Dê cor própria a destinos identificáveis por ícones e rótulos. Mantenha consistência entre ícone, área e ações. Corte variações arbitrárias por índice de card.
- Status suave: texto tingido sobre fundo com 10 a 15% de tinta. Preenchimento sólido só em botão de ação.
- Confira a tela em escala de cinza primeiro: a hierarquia tem de se ler sem cor; a cor entra depois, e 2 famílias também se distinguem pelo ícone.
- Bana `indigo-*`, `violet-*` e `purple-*` do Tailwind como acento, salvo se o matiz da marca for um deles (`BRIEF:`).
- Reserve `#000` ao fundo OLED em `references/tokens.md`. Evite `#fff`, `oklch(0 0 0)` e `oklch(1 0 0)` no restante da interface.
- Gradiente (C1, C2, C13, C14): as classes banidas são `bg-gradient-to-*` (v3), `bg-linear-to-*` (v4) e `bg-clip-text text-transparent`; use cor sólida de marca ou monocromia estrita; mesh ou gradiente com grão só em família de matiz fora de roxo/azul e com `motivo:`;
  nunca gradiente em faixas (C14).

## Componentes, ícones e gráficos
- Pill e badge (K2, K8, K18, K22) só para dado dinâmico e acionável (`Status: Active`, `14 Errors`). Eyebrow (K2, K20, L5, L6): nada de texto pequeno em caixa alta acima de título de seção, colorido ou não (`text-xs uppercase tracking-wider`); nunca pill em caixa alta decorativa.
- Card numerado (01, 02, 03) só em processo sequencial estrito ou funil cronológico (L12).
- Bana card com borda esquerda colorida (`border-l-4 border-<color>`), blob SVG e orbe desfocado de fundo (círculos `blur-3xl`).
- Ícone: conjunto próprio em 1 estilo da casa para marca e feature; ícone de biblioteca (Lucide, Phosphor) só em controle utilitário de `32px` ou menos, 1 biblioteca em 1 espessura de traço.
- Nunca 1 ícone de pacote em cada card de feature (K1). Nunca ícone ou logo sobre tile ou chip preenchido (K24). Nunca escale ícone de linha genérico a `128px` como ilustração de hero (K4): use forma abstrata própria, imagem ou trecho de UI.
- Gráfico mostra escala e agrupamento realistas; nunca gradiente linear varrendo o fundo de métricas soltas.
- Glassmorphism (K25): `backdrop-filter: blur()` só em elemento que flutua sobre fundo complexo, em movimento ou muito texturizado, e então com refração, dispersão de borda, brilho no lábio superior, frost leve e sombras interna e projetada afinadas.
- Sombra ambiente (X6 a X9) curta, tingida e direcional. Evite projeção sólida duplicada ou halo borrado ao redor de caixas.
- Relevo tátil é a lateral visível do controle. Una a face a uma base mais escura do mesmo matiz. A base encurta ao pressionar. Deixe a sombra de contato abaixo dela.
- `tabular-nums` em todo número que muda ou alinha: preço, métrica, célula de tabela, timer, contador, data em coluna. Ele não faz nada em fonte sem a feature `tnum`: confira a fonte.

## Assinatura (toda tela nova; em landing page, site de marca e hero ela é o centro da entrega)
- Leia o brief e trate direção explícita como override (`BRIEF:`). Leia Como usar e o contexto ativo de `references/contextos.md`. Se automático, veja Heurísticas.
- Defina o ponto de vista antes do layout, com referência fora do nicho, e decida o artefato de assinatura (S1) primeiro; monte as seções em volta dele (`references/premium.md`, S1 a S7).
- Teste a fonte renderizada. Para app, siga `references/produto.md`. Em marca, use as fundições de `references/premium.md`. S4 = 100 pede face licenciada ou self-hosted.
- Reserve a prateleira do Google ao corpo, respeite T1 Fontes (`references/tells-c-t-w-k.md`) e nunca cite fonte de memória.
- Construa a versão premium de todo padrão da tabela de pares slop -> premium.
- Em página de marca, estenda a assinatura visual pela rolagem (S1 e S2). Em produto, preserve espaço para leitura, curvas e alvos. Corte ornamento que dispute atenção com a tarefa.
