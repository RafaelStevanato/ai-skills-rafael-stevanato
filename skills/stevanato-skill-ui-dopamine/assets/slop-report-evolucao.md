<!-- Molde: Slop Report de evolução (use no modo tracking, ao avaliar o mesmo design ao longo do tempo com compare) -->
## Evolution: {baseline date} -> {current date}
**Score progression**
| # | Axis | {baseline} | {current} | Delta | Trend |
|---|------|------------|-----------|-------|-------|
| 1 | Color & Light | 40 | 65 | +25 | improved |
| 2 | Typography & Copy | 55 | 60 | +5 | improved |
| 3 | Components & Ornament | 70 | 55 | −15 | regressed |
| 4 | Layout & Composition | 30 | 50 | +20 | improved |
| 5 | Motion & Interaction | NA | 45 | - | newly verifiable |
| 6 | Execution & Craft | 60 | 75 | +15 | improved |
| 7 | Signature & Uniqueness | 30 | 55 | +25 | improved |
| 8 | Cohesion | 50 | 60 | +10 | improved |
| **Overall** | | **38** | **58** | **+20** | improved |
| **Slop Index** | | **62** | **42** | **−20** | improved |
**Trend legend:** improved · regressed · newly verifiable · unchanged
**Tells resolved**
Tells present in baseline but absent in current evaluation:
| ID | Tell | Was | Action taken |
|----|------|-----|--------------|
| C1 | Blue->purple gradient | major | Replaced with monochromatic navy palette |
**New tells**
Tells absent in baseline but present in current evaluation:
| ID | Tell | Sev | Introduced in |
|----|------|-----|---------------|
| K26 | Grain over content | minor | Features section v2 redesign |
**Regressions**
Axes or sections that got worse:
| Area | Baseline | Current | Delta | Cause |
|------|----------|---------|-------|-------|
| Axis 3 (Components) | 70 | 55 | −15 | New feature cards use K1, K4 patterns |
**Section ledger evolution**
| Section | Baseline | Current | Change |
|---------|----------|---------|--------|
| Hero | CRITICAL | SUSPICIOUS | improved |
**Velocity metrics**
| Metric | Value |
|--------|-------|
| Tells resolved | {n} |
| New tells introduced | {m} |
| Net tell change | {n − m} |
| Days since baseline | {d} |
| Score improvement rate | {+X points/week} |
**Recommendations for next iteration**
Based on the evolution analysis:
1. **Protect gains:** Hero and Pricing sections improved significantly - document the decisions that worked and don't regress.
2. **Address regressions:** Components axis dropped due to new feature cards. Apply premium pairs from K1/K4 before next review.
3. **Close the gap:** Signature (Axis 7) improved but still below 60. Focus next sprint on S1 (signature artifact) - the highest-impact remaining gap.
<!-- Boas práticas de tracking (regras do avaliador, não emita no relatório) -->
1. Compare canais de evidência iguais | nunca compare baseline só de código com atual de live URL | marque canais que mudaram.
2. Anote fatores externos | se o brief excluiu tells numa versão e não na outra, registre isso no resumo da evolução.
3. Rastreie renomeação de seção | se "Features" virou "How it works", mapeie explicitamente para a comparação do ledger fazer sentido.
4. Preserve o baseline | mantenha relatórios baseline em controle de versão | o campo `compare` lê o arquivo baseline, não um banco de dados.
