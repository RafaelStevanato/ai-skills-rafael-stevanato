# RCD: dashboards e visualização de dados (leia quando projetar ou auditar dashboard, painel de KPI ou superfície de retenção)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
Siglas: ICP = perfil de cliente ideal | CAC = custo de aquisição de cliente | LTV = valor do cliente no tempo de vida | MRR = receita recorrente mensal | ARPU = receita média por usuário | DAU = usuários ativos por dia | MAU = usuários ativos por mês |
ROAS = retorno sobre gasto em anúncio | CPA = custo por aquisição
Trate dashboard como superfície de retenção, não ferramenta de relatório | dashboard bom elimina churn: entrega tanto valor que o usuário sente a necessidade de voltar | ver **Make the dashboard answer "what do I do now?"** em `references/rcd-filosofia.md`
## Removing information creates room for direction - the dashboard should say what to do with the data
Quando o dashboard mostra tudo mas não guia nada: remova, mostre menos e dê clareza ao que resta, com base no que o usuário precisa naquela tela | use o espaço liberado para direção: o app para de mostrar dados e diz o que fazer com eles (camada acionável) |
compare antes e depois: antes, número gigante briga com o gráfico abaixo, abas dentro de abas, barras que não dizem nada; depois, o gráfico respira, o mês selecionado se destaca e um card tem espaço para avisar
"two installments end in August, save what's left over." | porque: bom design de produto é sobretudo *remover*; produto que guia dá razão para voltar, então engajamento vira retenção (+LTV); mostrar menos encurta a curva de aprendizado |
[fonte](https://x.com/richardrx/status/2075623473565647202)
## A good dashboard informs at a glance - like a car dashboard, the user must focus on where they're going
Ao projetar ou auditar qualquer dashboard de analytics/admin, torne-o informativo e sem esforço de leitura; a meta é maximizar LTV, não informar | [fonte](https://x.com/richardrx/status/2000930776636940333)
1. Defina para quem é o dashboard (ICP): informação sem contexto é spam | 2. Corte tudo que não é útil: elemento que não merece lugar é ruído; conte cada linha, card ou ícone extra como carga cognitiva, salvo se indispensável para consumir o dado |
  3. Aplique o F-pattern: KPI principal no topo à esquerda | 4. Dê significado ao dado: "You generated 500 tickets" -> "That's 15% above your monthly target"; use framing ("You're in the top 20%") para pertencimento/social proof
5. Projete o empty state: escreva bons empty states e guie o usuário a preenchê-los | 6. Direcione a ação, não o excesso: painel acionável vence o "completo" (GA4 tem tudo, pouco usável) |
  7. Personalize por papel: nunca dê o mesmo painel a um CEO e a um analista de marketing
Anatomia do exemplo anotado de oficina mecânica ("Quadro Geral"), 7 callouts: 01 logo | 02 sidebar navigation | 03 KPI principal de receita (R$57,257, ↗6.2% vs last month) no topo à esquerda | 04 average ticket |
05 abas de período Max / 12-month / 3-month / 30-day | 06 uma única ação primária ("Adicionar OS") | 07 menu de opções ⋮ do card de composição (personaliza o que o painel mostra); também mostra donut de composição da receita,
histórico de receita de 12 meses e cards de detalhamento de serviços / peças / terceirização
## Dashboards: not a pile of gauges - every extra indicator slows the scan for what's actionable
Quando stakeholders pedem "just one more" KPI: nunca monte pilha de medidores; construa em torno dos principais indicadores do negócio e escolha a shortlist de KPI do tipo de negócio, deixando o resto fora do painel |
porque: mais informação aumenta a carga cognitiva e alonga a busca pelo que é importante e acionável | evidência: o "dashboard" original era uma tábua de carruagem que evitava lama de cavalo nos passageiros;
o primeiro Ford T o manteve só com chave de ignição e amperímetro, e os medidores se acumularam dali; essa estética da era industrial sobrevive em carros de luxo e relógios (as "complications" de um Patek Philippe ou de um Pagani), onde é interessante,
mas não em dashboard de software | [fonte](https://x.com/richardrx/status/1985828780838097317)
E-commerce (6): conversion rate | average order value (AOV) | CAC | customer lifetime value (CLV) | cart-abandonment rate | ad return (ROAS/CPA)
SaaS (5): MRR | churn | CAC | LTV | ARPU
Apps (7): DAU | MAU | retention rate | ARPU | app-store rating | engagement (session length, frequency) | cost per install (CPI)
