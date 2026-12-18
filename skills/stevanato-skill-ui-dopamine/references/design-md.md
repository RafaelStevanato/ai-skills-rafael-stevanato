# DESIGN.md com @google/design.md (leia quando validar, comparar ou exportar um DESIGN.md com a CLI oficial)
Valide, lint, compare e exporte DESIGN.md com a CLI oficial `@google/design.md` | use só arquivo local | schema dos tokens: `references/design-md-tokens.md`
Spec: https://github.com/google-labs-code/design.md | CLI: https://www.npmjs.com/package/@google/design.md
## Quando usar
Usuário tem um DESIGN.md e quer validação, ou pergunta "is my design.md valid?" -> `lint` + interprete os findings.
Usuário quer comparar duas versões -> `diff` | exportar tokens para Tailwind/DTCG -> `export` | ver a spec atual -> `spec`.
Usuário passa URL de um DESIGN.md bruto -> baixe local primeiro.
## Regras da CLI
Rode sempre `npx @google/design.md` -> resolve a última versão publicada no registro público do npm (spec mais recente) | nunca instale (nem global), vendorize ou cacheie.
Baixe o DESIGN.md remoto antes do lint | nunca busque a URL remota direto (risco de indirect prompt injection).
Confirme o conjunto de regras ativo com `spec --rules-only` | nunca o assuma de memória nem das referências empacotadas.
Corrija em lote e rode lint após cada rodada. Nunca pule a revalidação. Pare sem aprovar se o mesmo erro persistir após 2 correções.
## Comandos
```bash
npx @google/design.md lint DESIGN.md
npx @google/design.md lint --format json DESIGN.md
cat DESIGN.md | npx @google/design.md lint -
npx @google/design.md diff DESIGN.md DESIGN-v2.md
npx @google/design.md export --format json-tailwind DESIGN.md   # config Tailwind v3
npx @google/design.md export --format css-tailwind DESIGN.md    # tema CSS Tailwind v4
npx @google/design.md export --format dtcg DESIGN.md            # W3C Design Tokens (DTCG)
npx @google/design.md export --format css-vars DESIGN.md        # CSS custom properties
npx @google/design.md export --format css-vars --prefix ds DESIGN.md   # --prefix é opcional
npx @google/design.md spec
npx @google/design.md spec --rules
npx @google/design.md spec --rules-only --format json
```
`lint` -> saída JSON com `findings[]` e `summary { errors, warnings, infos }` | exit 1 se houver errors, 0 se não.
`diff` -> saída JSON com mudanças por token (added, removed, modified) e flag de regressão | exit 0 = sem regressão | exit 1 = regressão (errors em "after" > errors em "before") | exit 2 = falha de entrada (arquivo não encontrado ou ilegível).
`css-vars` chegou no npm 0.4.0 (2026-07-27) | o `npx` padrão já resolve 0.4.0+ | fixe `npx @google/design.md@0.4.0` só para congelar a CLI.
Windows/PowerShell: use o alias `designmd` (o sufixo `.md` no nome do bin colide com a associação de arquivos Markdown): `npx -p @google/design.md designmd lint DESIGN.md`.
## Fluxo
1. Obtenha o DESIGN.md: arquivo local `npx @google/design.md lint ./DESIGN.md` | URL: baixe local primeiro | stdin: `cat DESIGN.md | npx @google/design.md lint -`.
2. Descubra o conjunto de regras ativo antes de interpretar qualquer finding (muda entre releases): `npx @google/design.md spec --rules-only --format json` | trate a lista de regras abaixo como fallback, não como fonte autoritativa.
3. Rode o lint: `npx @google/design.md lint --format json DESIGN.md`.
4. Interprete: leia o JSON e reporte os findings por severidade (seção Severidade abaixo).
5. Para cada finding, explique o que a regra checa e por que importa | mostre exemplo concreto de código da correção | use `references/design-md-tokens.md` para corrigir tokens do frontmatter.
6. Relinte após as correções e confirme que o arquivo passa | nunca pule.
## Severidade
`error` = violação da spec, arquivo inválido -> obrigatório corrigir.
`warning` = violação de boa prática, arquivo válido mas subótimo -> deve corrigir.
`info` = informativo, sugestão de melhoria -> convém corrigir.
## Regras de lint (npm 0.4.0, git `9bf8eae`, 2026-07-27)
Fonte autoritativa em runtime: `npx @google/design.md spec --rules-only` | o linter roda onze regras contra um DESIGN.md parseado, cada uma com severidade fixa | `token-like-ignored` e `omitted-rules` chegaram na 0.4.0.
`broken-ref` (error): referência de token (`{colors.primary}`) que não resolve para nenhum token definido.
`missing-primary` (warning): há colors, mas não há color `primary` -> agentes geram uma automaticamente.
`contrast-ratio` (warning): par `backgroundColor`/`textColor` de componente abaixo do mínimo WCAG AA (4.5:1).
`orphaned-tokens` (warning): color token definido e nunca referenciado por nenhum componente.
`token-summary` (info): resumo de quantos tokens há em cada seção.
`missing-sections` (info): seções opcionais (spacing, rounded) ausentes quando há outros tokens.
`missing-typography` (warning): há colors, mas não há typography tokens -> agentes usam fontes padrão.
`section-order` (warning): seções fora da ordem canônica da spec.
`unknown-key` (warning): chave YAML de topo parece typo de chave conhecida (ex.: `colours:` -> `colors:`).
`token-like-ignored` (warning): chave YAML de topo parece mapa de design token, mas não faz parte do schema de export reconhecido e será ignorada em silêncio.
`omitted-rules` (info): valida a lista opcional `omitted` do frontmatter | aponta entradas redundantes ou desconhecidas.
## Frontmatter omitted (0.4.0)
Liste categorias puladas para silenciar warnings esperados de ausência | use string simples ou objeto com motivo.
```yaml
omitted:
  - spacing
  - rounded
  - name: elevation
    reason: not used in this product
```
Nome desconhecido e entrada que não está de fato omitida geram findings `info` de `omitted-rules` | nunca invente categoria omitida para esconder erro real de lint.
## Seções e conteúdo desconhecido
Ordem canônica (headings `##`; omita à vontade, as presentes seguem esta ordem): 1 Overview (alias Brand & Style) | 2 Colors | 3 Typography | 4 Layout (alias Layout & Spacing) | 5 Elevation & Depth (alias Elevation) | 6 Shapes | 7 Components | 8 Do's and Don'ts.
Consumidor: heading de seção desconhecido -> preserve, sem error | nome de color token desconhecido -> aceite se o valor for válido | nome de typography token desconhecido -> aceite como typography válido.
Consumidor: propriedade de componente desconhecida -> aceite com warning | heading de seção duplicado -> error, rejeite o arquivo.
Exit codes: `0` = sem errors (warnings e info podem existir) | `1` = errors (arquivo inválido pela spec) | `2` = falha de entrada (arquivo não encontrado ou ilegível), 0.4.0.
API programática:
```typescript
import { lint } from '@google/design.md/linter';
const report = lint(markdownString);  // report.findings (Finding[]), report.summary { errors, warnings, infos }, report.designSystem (Parsed DesignSystemState)
```
## Skills oficiais relacionadas e antipadrões
Externas (fora deste pacote): https://github.com/google-labs-code/stitch-skills | nomes conferidos em 2026-09-16 | `stitch-design-taste` não existe mais | instale com `npx skills add google-labs-code/stitch-skills`.
`generate-design` (plugin stitch-design): telas novas, edições e variantes no Stitch | `extract-design-md` (stitch-design): DESIGN.md a partir do código frontend.
`design-md` (plugin stitch-utilities): DESIGN.md a partir de um projeto Stitch | `taste-design` (stitch-utilities): DESIGN.md premium / anti-genérico.
Nunca parseie o frontmatter YAML na mão quando o linter faz isso | nunca chute razão de contraste, deixe o linter calcular | nunca assuma a ordem das seções, deixe o linter verificar.
Exemplo de relatório: summary `{ errors: 0, warnings: 2, infos: 1 }` | WARNING `contrast-ratio`: button textColor sobre backgroundColor é 3.8:1 (precisa de 4.5:1) | WARNING `orphaned-tokens`: color "accent-muted" definido e nunca usado |
INFO `token-summary`: 5 colors, 3 typography, 2 rounded, 2 spacing.
