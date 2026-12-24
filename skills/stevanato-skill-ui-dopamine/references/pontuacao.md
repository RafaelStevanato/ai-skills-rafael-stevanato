# EVALUATE Scoring (leia quando calcular nota de eixo, gate, overall, Slop Index, grade ou gate de CI)
Use `python3 S/scripts/score.py` (`score.py axis|overall`) e, para as médias de 7 e 8, o comando de Axes 7-8. Nunca calcule à mão.

## Axes and weights
1 Color & Light | 2x | Tells C1-C15 (`references/tells-c-t-w-k.md`)
2 Typography & Copy | 2x | Tells T1-T10, W1-W3 (`references/tells-c-t-w-k.md`)
3 Components & Ornament | 1x | Tells K1-K27 (`references/tells-c-t-w-k.md`)
4 Layout & Composition | 2x | Tells L1-L21 (`references/tells-l-m-x.md`)
5 Motion & Interaction | 1x | Tells M1-M8 (`references/tells-l-m-x.md`)
6 Execution & Craft | 2x | Tells X1-X14 (`references/tells-l-m-x.md`)
7 Signature & Uniqueness | 3x | 7-element formula (positive rubric)
8 Cohesion | 2x | 4 checks (positive rubric)
O eixo 7 é o mais pesado | nunca premie zero tells sem signature: aplique o signature gate.

## Axes 1-6 (tell-counted)
Conte os tells confirmados do eixo por severidade | calcule `score = max(0, 100 − 30·critical − 15·major − 5·minor)`.
Conte 1 tell 1 vez | padrão repetido em várias seções é 1 tell só | registre a repetição na evidência.
Suba minor para major só onde o catálogo disser.

## Axes 7-8 (0/50/100 mean)
Pontue cada um dos 7 elementos da fórmula do eixo 7 com 0 (absent), 50 (attempted, weak) ou 100 (strong).
Use a rubrica de `references/premium.md` | defina o eixo 7 como a média.
Pontue os 4 checks de cohesion do eixo 8 na mesma escala | defina o eixo 8 como a média.
Média de S1-S7 e de H1-H4 sem erro de conta: `python3 -c "v=[50,0,100,50,0,50,100];print(round(sum(v)/len(v),1))"` (troque a lista pelos 7 itens do eixo 7 ou pelos 4 do eixo 8).

## Compounding rule
Limite o eixo 4 a 40 quando 1 página tiver 3 ou mais tells major de layout (grupo L em `references/tells-l-m-x.md`).
Rode `python3 S/scripts/score.py axis CRIT MAJOR MINOR --cap 40`.

## Gates
Signature gate: Axis 7 < 40 limita o overall a 59 (grade C max) | passe `--cap 59`.
Absolute-rule gate: qualquer tell critical confirmado limita o overall a 69 (no grade A with broken execution) | passe `--cap 69`.
Aplique todo cap acionado | nunca deixe espaçamento limpo levantar a página acima de um cap.

## Overall and Slop Index
```
overall    = sum(axis_score × weight) / sum(weight)   # limitado pelos gates
Slop Index = 100 − overall
```
Rode `python3 S/scripts/score.py overall 1:80:2 2:65:2 ... [--cap 59] [--cap 69]`.
Escreva cada argumento de eixo como `axis:score:weight`.
Pontue eixo não verificável como `NA` (`7:NA:3`; `N/A` também funciona) | NA tira o eixo das duas somas.
Adicione `--fail-below N` para sair com código diferente de zero quando overall < N (CI gate).
## Grade scale
Mapeie o overall limitado a 1 linha | copie esta tabela no Slop Report.
A | 80-100 | Slop Index 0-20 | Premium: deliberate, signed, executed
B | 60-79 | Slop Index 21-40 | Considered: mostly deliberate, some defaults
C | 40-59 | Slop Index 41-60 | Generic: clean but templated or unsigned
D | 20-39 | Slop Index 61-80 | Slop: assembled from presets
F | 0-19 | Slop Index 81-100 | Pure slop

## Absolute rules check
Cheque as regras inegociáveis do `SKILL.md`.
Reporte cada uma como pass, fail ou unverifiable, com evidência, em tabela própria.
Trate todo fail como tell critical: conte no eixo dele e acione o absolute-rule gate.
As leis 7 a 9 descrevem o padrão da casa. Em alvo que não o adota, marque-as como não aplicáveis: elas não contam como tell nem acionam gate.
Mapa lei -> tell: 1 = M1 | 2 = X2 e X11 | 3 = X3 | 4 = X1 | 5 = X5 | 6 = M8. As leis 7 a 10 entram em eixo: 7 no 3, 8 e 9 no 5, 10 no 6.

## Exclusões
Tell excluído leva 1 tag com evidência. Sem tag válida, ele conta. "We liked it" e "industry standard" não valem.
| Tag | Exige |
|---|---|
| `BRIEF:` | referência real do brief que dirigiu a escolha |
| `motivo: DESIGN DECISION:` | razão concreta e conferível (`countdown real, termina em data X no CMS`) |
| `motivo: CONTEXT:` | tell da tabela Tolerance do contexto ativo (`references/contextos.md`) |
| `motivo: PREMIUM PAIR:` | atributos do par em `references/premium.md` |
Acima de 5 exclusões, reveja uma a uma. Acima de 10, o relatório está defeituoso. Excluir S1 a S7 quase nunca vale.

## Conferência final
- [ ] Inventário de evidência, brief e contexto no cabeçalho. Todo item não observado está como Unverifiable.
- [ ] Todo tell tem ID, severidade, seção e citação concreta. Par premium conferido antes de registrar.
- [ ] Caso limítrofe passou nos 2 testes: serviria em outro site sem mudança? A escolha se defende com razão concreta?
- [ ] Critical só em regra absoluta quebrada. Cada regra inegociável tem pass, fail, unverifiable ou não aplicável.
- [ ] S1 a S7 e H1 a H4 têm nota e justificativa. Gates e teto composto aplicados. Toda conta veio do script.
- [ ] Section Ledger completo. Fixes por impacto ponderado. Relatório no idioma do usuário, IDs em inglês.
- [ ] Releitura: o que ainda grita slop e não foi registrado? O que foi acusado e é bem feito?
