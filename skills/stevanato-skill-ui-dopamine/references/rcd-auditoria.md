# Molde de saída de auditoria RCD (leia quando entregar auditoria de landing page, preço, onboarding, cancelamento ou features)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
Entregue toda auditoria neste molde: landing page | pricing page | onboarding flow | cancellation flow | features page.
Escreva o conteúdo no idioma do usuário. Entregue a auditoria no chat, a menos que o usuário peça arquivo.
Adicione uma linha de achado só depois que ela passar o critério do passo 4 do Fluxo em `references/rcd.md`.
## Header
Abra toda auditoria com este bloco.
> **Target:** <URL or flow name> · **Date:** <date>
> **ICP:** <buying criteria: trigger, pain, prior attempt, proof needed; not demographics>
> **Awareness level:** <Schwartz stage of the arriving traffic>
> **Verdict:** <one sentence: the single biggest revenue leak found>
- ICP ou awareness `não declarado` entra sempre como linha #1 da tabela; ordene as demais por impacto esperado na receita.
- Awareness: 1 estágio único dos 5 de Schwartz, nunca faixa; sem o criativo do anúncio, marque `(assumido)` e peça o criativo.
Depure nesta ordem: ICP -> awareness -> proof -> visual; nunca comece pela camada visual (ver **Debug ICP and awareness level before touching design** em `references/rcd-conversao.md`).
## Findings
Ordene os achados por impacto esperado na receita, não pela posição na página (exceto a linha #1 de ICP ou awareness `não declarado`).
|#|Finding|Mechanism|Principle (reference file)|The move|Evidence|
|---|---------|-----------|----------------------------|----------|----------|
|1|Hero opens with the product category, not the visitor's pain|5-second test|"Pass the 5-second test - lead with the problem, not the feature" (`references/rcd-conversao.md`)|Rewrite the first line to the pain: "Your team loses 6 hours a week hunting for information"|Descriptive vs transformation-led LPs: 0.5% vs 3% across 30 Brazilian SaaS ([source](https://x.com/richardrx/status/2045154631974539650))|
Quando o achado envolve números (tamanho de amostra de A/B, churn->LTV, CAC por negócio fechado), cole na célula Evidence a saída real de `python3 S/scripts/revenue_math.py`; nunca escreva estimativa.
- Evidence de princípio sem número: só o link da fonte dele; nunca regra de passo do diagnóstico.
## Close
- **Do first:** liste os 1 a 3 movimentos principais, cada um com uma linha sobre por que supera os demais.
- **Don't:** nunca liste qualquer mudança que as Armadilhas em `references/rcd.md` descartam (fabricated scarcity, LP rules applied to content pages, review manipulation, underpowered tests…).
- Anexe cada jogada prescrita a `rcd-log.md` na raiz do projeto (crie no 1º uso; regra no passo 6 do Fluxo em `references/rcd.md`); o próximo trabalho parte do que já foi tentado.
