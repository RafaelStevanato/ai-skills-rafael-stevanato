# Schema de tokens do DESIGN.md, spec version alpha (leia quando escrever ou corrigir o frontmatter YAML de um DESIGN.md)
O frontmatter YAML do DESIGN.md guarda os tokens legíveis por máquina | os tokens são os valores normativos que agentes usam para gerar código | a prosa dá o contexto de aplicação | regras de lint e comandos: `references/design-md.md`
## Schema de topo
```yaml
version: <string>          # opcional, atual: "alpha"
name: <string>             # obrigatório
description: <string>      # opcional
colors:
  <token-name>: <Color>
typography:
  <token-name>: <Typography>
rounded:
  <scale-level>: <Dimension>
spacing:
  <scale-level>: <Dimension | number>
components:
  <component-name>:
    <token-name>: <string | token reference>
```
## Tipos de token
Color: qualquer cor CSS (hex, `rgb()`, `oklch()`, nomeada) | exemplos `"#1A1C1E"`, `"oklch(62% 0.18 250)"`.
Dimension: número + unidade (`px`, `em`, `rem`) | exemplos `48px`, `-0.02em`.
Token Reference: `{path.to.token}` | exemplo `{colors.primary}` | Typography: objeto com propriedades de fonte (veja Typography).
## Typography
Os valores de exemplo (Space Grotesk, `label-caps`) são exemplos de schema, não escolhas de design.
```yaml
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 3rem
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.02em
    fontFeature: "ss01"        # opcional
    fontVariation: "wght 700"  # opcional
  label-caps:
    fontFamily: Space Grotesk
    fontSize: 0.75rem
    fontWeight: 500
    letterSpacing: 0.05em
```
Campos obrigatórios por entrada: `fontFamily`, `fontSize` | opcionais: `fontWeight`, `lineHeight`, `letterSpacing`, `fontFeature`, `fontVariation`.
## Colors, rounded (escala de border-radius) e spacing
```yaml
colors:
  primary: "#1A1C1E"
  on-tertiary: "#FFFFFF"     # par de contraste do tertiary
rounded:
  sm: 4px
  md: 8px
spacing:
  sm: 8px
  md: 16px
```
O linter espera a color `primary` | a ausência dispara o warning `missing-primary` | nomes nos exemplos da spec: `secondary` `"#6C7278"`, `tertiary` `"#B8422E"`, `neutral` `"#F7F5F2"`.
## Components e referências de token
Componente mapeia um nome a um grupo de propriedades de sub-token | referência usa chaves com notação de ponto.
```yaml
components:
  button-primary:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.on-tertiary}"
    rounded: "{rounded.sm}"
    padding: 12px
  button-primary-hover:
    backgroundColor: "{colors.tertiary-container}"
  card:
    backgroundColor: "{colors.neutral}"    # resolve para #F7F5F2
    rounded: "{rounded.md}"                # resolve para 8px
```
Propriedades válidas de componente: `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`.
Variantes: hover, active e pressed são entradas separadas com nome de chave relacionado (`button-primary-hover`, `button-primary-active`) | referência quebrada (aponta para token indefinido) dispara o error `broken-ref`.
Desde o npm 0.3.0 (PR #103), grupos de token aceitam subníveis aninhados no frontmatter (ex.: `colors.brand.primary`) | a referência usa o caminho pontilhado completo até o token folha: `{colors.brand.primary}`.
## Estrutura do arquivo
```
---                         # início do frontmatter YAML
name: "My Design System"
colors: ...
typography: ...
rounded: ...
spacing: ...
components: ...
---                         # fim do frontmatter YAML
## Overview                 # seções de prosa Markdown
...
## Colors
...
## Typography
...
```
