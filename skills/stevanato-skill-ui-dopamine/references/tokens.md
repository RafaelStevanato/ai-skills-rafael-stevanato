# Tokens e overrides da biblioteca base (leia quando criar ou mudar token, `globals.css`, `tailwind.config.*` ou `components/ui/*`, e sempre que o projeto ainda trouxer os padrões do `init` do shadcn/ui: `--radius: 0.625rem`, neutros acromáticos `oklch(L 0 0)`)
Token-only: componente consome token semântico; classe de paleta crua (`bg-zinc-100`, `text-gray-500`) e hex vivem só no arquivo de tokens. Compare com os tokens do produto antes de adotar novos valores.
- Use família de raios coerente com a escala. Para apps táteis, comece com 16 px em botões e 20 px em fichas. Para interfaces densas, parta de `0.25rem` a `0.5rem`. Confirme se o padrão de fábrica serve à marca.
- Preserve a paleta existente quando ela identifica a marca. Calibre o escuro por superfície. Use tom escuro tingido quando o produto pede esse acabamento e preto absoluto no tema OLED.
- `--primary` = cor da marca em OKLCH. O quase-preto padrão `oklch(0.205 0 0)` só fica em brief monocromático.
- Derive `--ring` de `--primary`.
- Crie `--success`, `--warning` e `--destructive` em OKLCH (texto e fundo a 10 a 15% de tinta, contraste de texto >= 4.5:1) e mapeie em `@theme inline`; sem eles o status cai em `text-green-*` e o gate acusa "paleta crua".
- Escolha a fonte de propósito e escreva o motivo em comentário ao lado do token da fonte. Nunca herde a fonte do init em silêncio.
- Mapeie os tokens em `@theme inline` (Tailwind v4) ou `theme.extend` (v3), para o componente usar `bg-background`, `text-muted-foreground`, `border-border` e `bg-primary`.
- Edite as fontes copiadas em `components/ui/*`: tire a sombra do Card (estilo classic) ou o `ring-1 ring-foreground/10` (estilo nova), case o padding do Card com o `density` do PRE-FLIGHT e dimensione os controles pelo alvo de `references/interacao.md`.
- Pronto quando todo valor acima está definido ou marcado `BRIEF:` e o contraste de texto passa depois do tingimento.

## Referência neutra sem paleta prévia
- Tinja os neutros na direção do matiz da marca `H` com croma `0.003` a `0.012`. Reserve a exceção OLED ao fundo da página.
- Ajuste o raio intermediário de interface densa a partir de `0.375rem`. Reserve alturas `h-8`, `h-9` e `h-10` a ponteiro fino, com área de toque ampliada em dispositivos híbridos.
- Calibre a base clara entre `oklch(0.985 0.004 H)` no fundo e `oklch(0.2 0.01 H)` no texto.
- No escuro tingido, parta de `oklch(0.16 0.006 H)` no fundo e `oklch(0.95 0.005 H)` no texto.

## Temas de aplicativo
- Use o tema do sistema até a pessoa escolher. Persista a escolha local, aplique-a antes da primeira pintura e atualize `color-scheme` e a cor do navegador.
- Ofereça troca com ação explícita, como "Usar tema claro". Mantenha a escolha ao navegar e reabrir, inclusive na entrada e nos diálogos.
- No OLED, declare `--bg: #000; /* motivo: fundo OLED */` no seletor do tema. Dê aos cartões e fichas níveis visíveis mesmo com as sombras desligadas.
- Use as combinações do Exams como referência de função. Calibre o matiz ao produto antes de adotar a escala.

| Papel | Claro | OLED |
|---|---|---|
| Fundo contínuo | `#fdfdff` | `#000` |
| Superfície de leitura e card | `#f6f5fb` | `#201610` |
| Superfície secundária e agrupamento | `#eeedf7` | `#2e2018` |
| Controle elevado e seleção | `#e4e3f0` | `#402b20` |
| Texto principal e apoio | `#302e45` e `#616079` | `#f9f0e5` e `#baa494` |
| Ação principal e tinta sobre ela | `#7543c6` e `#fdfdff` | `#ff9e66` e `#1c100a` |
| Texto de conclusão | `#087352` | `#8cc29f` |

- Ajuste bordas de controle e anéis de foco pelo contraste local. A borda discreta de um card pode falhar como único indicador de seleção.
- Pronto quando texto, foco, seleção, sucesso, erro e próximo passo são legíveis em repouso, hover e pressão nos dois temas.

## Armadilhas
- Neutro tingido costuma derrubar `muted-foreground` abaixo de 4.5:1: meça depois de tingir.
- `npx shadcn add <component> --overwrite` zera os arquivos customizados de `components/ui/*`: faça diff depois de cada add e reaplique os overrides.
- Os padrões do shadcn mudam entre versões (Base UI e o estilo nova viraram padrão em 2026): leia `components.json` e o `globals.css` atual antes de sobrescrever; na dúvida, confira https://ui.shadcn.com/docs/theming.
