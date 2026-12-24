# Tons em Tailwind, shadcn/ui e marca própria (leia ao criar ou mudar token)
- Componente consome token semântico. Paleta crua (`bg-zinc-100`) e hex vivem só no arquivo de cor.
- Marca com cor: tire matiz e croma dela, limite o croma a `.095` e rode `python3 "S/scripts/tons.py" MATIZ CROMA`. Use a cor exata da marca só no logotipo e em peça da marca.
- Os seletores do kit são `data-tema` e `data-cor` na raiz. Projeto com `.dark` mantém `.dark` e troca só os valores.

| shadcn/ui | Tom do padrão |
|---|---|
| `background`, `card`, `popover` | chão, ficha, ficha |
| `foreground`, `muted-foreground` | tinta, detalhe |
| `primary`, `primary-foreground` | tinta, sobre |
| `secondary`, `accent`, `muted` | tinta a 9%, 15% e 6% sobre a ficha |
| `destructive`, `border`, `input`, `ring` | vermelho, tinta a 9%, tinta a 45%, tinta |
| criar `--chama`, `--ambar`, `--melhora` | chama, âmbar, melhora |
- Mapeie em `@theme inline` (v4) ou `theme.extend` (v3). Defina também raio 22, 18 e 14 e a curva `--mola`.
- Mude `components/ui/*` na fonte: `Button` com `default` e `secondary` do padrão, sem `ghost` e `outline` soltos; `Card` sem sombra pronta; `Switch`, `Slider` e `Tabs` nas medidas de `references/padrao.md`.
- `Toaster` vai para o alto, no centro, com 4 s e 8 s com ação. `Sheet` à direita sem véu. `Dialog` só para decisão.
- Troque o padrão de fábrica por escolha: raio de `0.625rem`, neutro sem matiz e Inter como identidade são tells.
- Siga o tema do sistema até a pessoa escolher. Aplique a escolha antes da primeira pintura e atualize `color-scheme` e `theme-color`.
- `npx shadcn add ... --overwrite` apaga seus ajustes: confira o diff depois de cada uso.
- Pronto quando texto, foco, seleção, erro e próximo passo passam no contraste nos dois temas, em repouso, ponteiro e pressão.
