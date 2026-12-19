# EVALUATE: Exclusions and Quality Checklist (leia quando registrar exclusões ou entregar o Slop Report)

## Exclusion system
Dê a todo tell excluído 1 tag da tabela abaixo (trilha de auditoria).
Conte todo tell sem tag | sem exceção.
Forma: `BRIEF: <direção>` ou `motivo: <porquê>` em comentário na sintaxe do arquivo (`// ...`, `/* ... */`, `<!-- ... -->`).
Rejeite exclusão preguiçosa: nunca aceite "we liked it" ou "it looked good".

## Justification tags
`BRIEF:` | quando: cliente/stakeholder dirigiu a escolha de forma explícita | ex.: `BRIEF: client requested blue-purple gradient as brand identity`
`motivo: DESIGN DECISION:` | quando: decisão de design documentada com razão concreta | ex.: `motivo: DESIGN DECISION: countdown is real, sale ends 2026-08-01`
`motivo: CONTEXT:` | quando: o contexto de design torna o padrão aceitável | ex.: `motivo: CONTEXT: mono typeface is appropriate for code snippets in SaaS docs`
`motivo: PREMIUM PAIR:` | quando: esta é a versão trabalhada, não a slop | ex.: `motivo: PREMIUM PAIR: glass effect has proper refraction, edge dispersion, tuned shadows`
Barra de evidência por tag:
Cite referência real do brief em `BRIEF:`.
Dê razão concreta em `motivo: DESIGN DECISION:`.
Use `motivo: CONTEXT:` só para tell da tabela Tolerance do contexto identificado (`references/contextos.md`).
Cite atributos da tabela de pares de `references/premium.md` em `motivo: PREMIUM PAIR:`.

## Valid vs invalid exclusions
Válidas:
| C1 | Blue->purple gradient | `BRIEF: brand guidelines v2.3 specify #6366f1->#8b5cf6` |
| K14 | Countdown timer | `motivo: DESIGN DECISION: real sale ends 2026-12-31, verified in CMS` |
| T4 | Mono as house voice | `motivo: CONTEXT: SaaS product with code-heavy documentation` |
| K25 | Glass effect | `motivo: PREMIUM PAIR: proper backdrop blur, chromatic dispersion, directional light` |
Inválidas (o tell continua contando):
C1 | Blue->purple gradient | "we liked it" | não é justificativa
K9 | Default CTA pair | "it's our style" | vago demais
L1 | Default hero stack | "approved by team" | quem? quando? por quê?
K6 | Kitchen-sink card | "industry standard" | slop É o padrão da indústria

## Exclusion limits
Mais de 5 exclusões: revise cada uma | suspeite de brief ignorado ou avaliador leniente.
Mais de 10 exclusões: trate o relatório como defeituoso | ou o brief permite quase tudo (então por que avaliar?) ou as exclusões inflam a nota.
Trate exclusão de elemento de signature como quase nunca válida | se S1-S7 forem excluídos, o design não tem signature por definição.

## Exclusion documentation in report
Formate a tabela Excluded tells assim:
```markdown
## Excluded tells

| ID | Tell | Exclusion reason |
|----|------|------------------|
| C1 | Blue->purple gradient | `BRIEF: brand guidelines v2.3 specify #6366f1->#8b5cf6` |
| K14 | Countdown timer | `motivo: DESIGN DECISION: real sale ends 2026-12-31, verified in CMS` |

**Exclusion summary:** 2 tells excluded (1 BRIEF, 1 DESIGN DECISION)
```

## Challenging exclusions
Cheque as exclusões primeiro ao revisar o Slop Report de outro.
1. Cheque se a tag existe | sem tag = o tell conta.
2. Cheque se a tag é apropriada | `BRIEF:` exige referência real de brief | aplique a barra de evidência às outras tags.
3. Cheque se a razão é concreta | razão vaga = o tell conta.
4. Cheque se a contagem é razoável | mais de 5 pede escrutínio.

## Quality checklist
Rode todo item antes de entregar | 1 item falho = "report not ready".
Pre-sweep:
- [ ] Evidence inventory complete: documente o que capturou (code, screenshots, live URL) e o que é Unverifiable.
- [ ] Brief documented: resuma o brief no cabeçalho do relatório ou escreva "no brief".
- [ ] Design context identified: identifique o tipo (landing page, SaaS dashboard, editorial, e-commerce) | leia `references/contextos.md` para ajustar prioridades e tolerâncias.
- [ ] All reference files read: carregue `references/tells-c-t-w-k.md`, `references/tells-l-m-x.md`, `references/premium.md` e `references/contextos.md` antes da varredura.
During-sweep:
- [ ] Cite-or-cut enforced: dê a todo tell registrado ID, severidade e citação concreta (hex value, font name, `file:line` ou região do screenshot).
- [ ] Premium pair checked: verifique que o tell não é a versão premium trabalhada do padrão.
- [ ] Portability test applied: em caso limítrofe, pergunte "Could this element be moved to another site without alteration?" | sim = tell | não (específico desta marca) = sem tell.
- [ ] Defense test applied: em caso limítrofe, pergunte "Could the designer defend this choice with concrete reasoning if asked?" | não = tell | slop não se defende, escolha deliberada sim.
- [ ] Section attribution: atribua todo tell a uma seção (Hero, Features, Pricing, Footer etc.) para o Section Ledger.
- [ ] Severity discipline: reserve critical só para violação de regra absoluta | nunca infle severidade.
Exclusion checks:
- [ ] Exclusions documented: tagueie todo tell excluído.
- [ ] Exclusions are genuine: rejeite "we liked it" e "it looked good" | aceite só razão que atinja a barra de evidência.
- [ ] Exclusion count reasonable: reconfira cada exclusão acima de 5 | exclusão em massa indica brief ignorado, não tell inaplicável.
Post-sweep:
- [ ] All unverifiable checks marked: nunca passe nem pule check em silêncio.
- [ ] Para cada regra inegociável do `SKILL.md`, reporte pass/fail/unverifiable com evidência.
- [ ] All 11 signature/cohesion items scored: pontue cada um 0/50/100 com justificativa de 1 linha.
- [ ] Section Ledger complete: dê a toda seção principal um veredito (CLEAN/SUSPICIOUS/INFLATED/CRITICAL), contagem de tells e ação.
- [ ] Gates applied correctly: signature gate (se Axis 7 < 40, limite o overall a 59) | absolute-rule gate (se houver qualquer crit, limite o overall a 69) | compounding cap (se houver ≥3 tells major de layout, limite o Axis 4 a 40).
- [ ] Math from script only: rode toda pontuação por `python3 S/scripts/score.py` e, nos eixos 7 e 8, pelo one-liner de média de `references/pontuacao.md` | nunca calcule à mão.
Report checks:
- [ ] Template followed exactly: siga a estrutura de `assets/slop-report.md`.
- [ ] Fixes ranked by weighted impact: signature (peso 3x) costuma superar tell isolado.
- [ ] Language correct: escreva o relatório na língua do usuário | mantenha IDs de tell em inglês.
Final self-audit:
- [ ] "What still looks like obvious slop that I didn't flag?" Se algo grita slop e não está nos achados, ache o tell ou registre lacuna do catálogo.
- [ ] "Did I over-correct?" Relatório esparso sobre design claramente slop sugere tell perdido | relatório inchado sobre design premium sugere falso positivo.
- [ ] "Would I trust this report if someone else wrote it?" Leia o relatório como trabalho de colega | cheque que toda afirmação se sustenta.
