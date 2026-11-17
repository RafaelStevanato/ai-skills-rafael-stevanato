# Tokens e overrides da biblioteca base (leia quando criar ou mudar token, `globals.css`, `tailwind.config.*` ou `components/ui/*`, e sempre que o projeto ainda trouxer os padrões do `init` do shadcn/ui: `--radius: 0.625rem`, neutros acromáticos `oklch(L 0 0)`)
Token-only: componente consome token semântico; classe de paleta crua (`bg-zinc-100`, `text-gray-500`) e hex vivem só no arquivo de tokens. Mude todo valor abaixo antes da 1ª tela.
- `--radius` de propósito (`0.25rem` técnico, `0.375rem` equilibrado, `0.5rem` suave). Nunca entregue o padrão `0.625rem` do shadcn.
- Tinja os neutros na direção do matiz da marca `H` com croma `0.003` a `0.012`. Nunca entregue o conjunto acromático `oklch(L 0 0)`.
- Claro: background perto de `oklch(0.985 0.004 H)`, foreground perto de `oklch(0.2 0.01 H)`. Escuro: background perto de `oklch(0.16 0.006 H)`, foreground perto de `oklch(0.95 0.005 H)`.
- Reequilibre o modo escuro superfície por superfície; nunca inverta o tema claro. Baixe a opacidade da borda no escuro: ali a borda pesa mais.
- `--primary` = cor da marca em OKLCH. O quase-preto padrão `oklch(0.205 0 0)` só fica em brief monocromático.
- Derive `--ring` de `--primary`.
- Crie `--success`, `--warning` e `--destructive` em OKLCH (texto e fundo a 10 a 15% de tinta, contraste de texto >= 4.5:1) e mapeie em `@theme inline`; sem eles o status cai em `text-green-*` e o gate acusa "paleta crua".
- Escolha a fonte de propósito e escreva o motivo em comentário ao lado do token da fonte. Nunca herde a fonte do init em silêncio.
- Mapeie os tokens em `@theme inline` (Tailwind v4) ou `theme.extend` (v3), para o componente usar `bg-background`, `text-muted-foreground`, `border-border` e `bg-primary`.
- Edite as fontes copiadas em `components/ui/*`: tire a sombra do Card (estilo classic) ou o `ring-1 ring-foreground/10` (estilo nova), case o padding do Card com o `density` do PRE-FLIGHT e ponha a altura dos controles em 1 escala (`h-8` compact, `h-9` default, `h-10` comfortable).
- Pronto quando todo valor acima está definido ou marcado `BRIEF:` e o contraste de texto passa depois do tingimento.

## Armadilhas
- Neutro tingido costuma derrubar `muted-foreground` abaixo de 4.5:1: meça depois de tingir.
- `npx shadcn add <component> --overwrite` zera os arquivos customizados de `components/ui/*`: faça diff depois de cada add e reaplique os overrides.
- Os padrões do shadcn mudam entre versões (Base UI e o estilo nova viraram padrão em 2026): leia `components.json` e o `globals.css` atual antes de sobrescrever; na dúvida, confira https://ui.shadcn.com/docs/theming.
