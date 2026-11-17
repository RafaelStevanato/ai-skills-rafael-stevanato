# EVALUATE Scoring (leia quando calcular nota de eixo, gate, overall, Slop Index, grade ou gate de CI)

Rode toda aritmética de EVALUATE por `python3 S/scripts/score.py` (a média dos eixos 7 e 8 sai do one-liner da seção Axes 7-8) | nunca calcule à mão.

## Axes and weights

Pontue os 8 eixos com estes pesos.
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
Rode `python3 S/scripts/score.py axis CRIT MAJOR MINOR`.
Conte 1 tell 1 vez | padrão repetido em várias seções é 1 tell só | registre a repetição na evidência.
Suba minor para major só onde o catálogo disser.
Conte cada tell só no seu único eixo do catálogo.

## Axes 7-8 (0/50/100 mean)

Pontue cada um dos 7 elementos da fórmula do eixo 7 com 0 (absent), 50 (attempted, weak) ou 100 (strong).
Use a rubrica de `references/premium.md` | defina o eixo 7 como a média.
Pontue os 4 checks de cohesion do eixo 8 na mesma escala | defina o eixo 8 como a média.
Média de S1-S7 e de H1-H4 sem erro de conta: `python3 -c "v=[50,0,100,50,0,50,100];print(round(sum(v)/len(v),1))"` (troque a lista pelos 7 itens do eixo 7 ou pelos 4 do eixo 8).

## Compounding rule

Limite o eixo 4 a 40 quando 1 página tiver 3 ou mais tells major de layout (grupo L em `references/tells-l-m-x.md`).
Rode `python3 S/scripts/score.py axis CRIT MAJOR MINOR --cap 40`.
Aplique o limite mesmo quando cada bloco estiver limpo.

## Gates

Passe cada gate acionado como `--cap` na execução do overall.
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
Leia overall, Slop Index e grade da saída.
Adicione `--fail-below N` para sair com código diferente de zero quando overall < N (CI gate).
Exemplo: barre um PR pelo preview deploy.
```yaml
# .github/workflows/slop-gate.yml (step excerpt)
- name: Slop gate
  run: |
    # rode EVALUATE contra $PREVIEW_URL, exporte a nota de cada eixo, depois:
    python3 S/scripts/score.py overall \
      1:$A1:2 2:$A2:2 3:$A3:1 4:$A4:2 5:$A5:1 6:$A6:2 7:$A7:3 8:$A8:2 \
      --fail-below 40
```

## Grade scale

Mapeie o overall limitado a 1 linha | copie esta tabela no Slop Report.
A | 80-100 | Slop Index 0-20 | Premium: deliberate, signed, executed
B | 60-79 | Slop Index 21-40 | Considered: mostly deliberate, some defaults
C | 40-59 | Slop Index 41-60 | Generic: clean but templated or unsigned
D | 20-39 | Slop Index 61-80 | Slop: assembled from presets
F | 0-19 | Slop Index 81-100 | Pure slop

## Absolute rules check

Cheque as 6 regras absolutas do `SKILL.md`.
Reporte cada uma como pass, fail ou unverifiable, com evidência, em tabela própria.
Trate todo fail como tell critical: conte no eixo dele e acione o absolute-rule gate.
Mapa lei -> tell: 1 = M1 | 2 = X2 e X11 | 3 = X3 | 4 = X1 | 5 = X5 | 6 = M8
