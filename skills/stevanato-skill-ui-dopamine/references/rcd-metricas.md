# Métricas, experimentação e matemática de negócio RCD (leia quando medir tração, rodar A/B test, calcular sample size ou converter churn em dinheiro)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
## Duolingo's lesson: optimize the metric that moves DAU, not the borrowed mechanic
quando você adiciona gamificação copiando uma mecânica em vez de achar seu CURR (current-user retention rate), ache a única métrica de retenção que compõe seu DAU antes de escolher mecânicas |
trate PBL (points, badges, leaderboards) como a amostra grátis (~290 mecânicas existem) | aceite PBL só se medir progresso real da tarefa do operador; selo, ponto e confete decorativos ficam fora (`references/dopamina.md`, seção 1) |
use 3 primeiro: competition (missões com início, meio e fim definidos) | progress bars como trajectory achievement, além do onboarding | engagement-unlocked content (um painel de previsão que só abre após 30 entradas reais, bloqueado como escada,
não como paywall) | porque: mecânica copiada não move o número que compõe o DAU | evidência: o Duolingo copiou mecânica de jogo 2 vezes e falhou nas duas: moves-counter do Gardenscapes (neutro) e programa de referral estilo Uber (+3%,
porque a recompensa excluía os melhores usuários) | depois modelou qual número mover (usuários em buckets por engajamento, simulando +2%/quarter por 3 anos) e CURR teve ~5x o impacto da 2ª melhor métrica |
gamification passou a funcionar: CURR +21% em 4 anos, churn diário dos melhores usuários −40%+, DAU ×4.5 | leaderboards sozinhos deram +17% total learning time e triplicaram highly-engaged learners,
depois da troca para competir com usuários de similar prior-week engagement (auto opt-in = default effect, sem tarefa extra) | curva de DAU do Duolingo de mid-2018 a mid-2022, marcada "Started working on CURR" na inflexão, com seta de 4.5× ao topo |
[fonte](https://x.com/richardrx/status/2081714430811730162)
## Don't mistake signups for traction
quando uma curva de signups subindo parece prova de tração, sobretudo em freemium, trate signups só como topo de funil | acompanhe o retorno no dia 2 e no dia 7 (D1/D7 retention) e a conclusão da ação que entrega valor (activation) |
espere que paid media infle signups enquanto a retenção real fica estável | porque: signup é a ação de usuário mais barata e mede curiosidade, não valor, e crescimento real é gente que volta e executa a ação que entrega valor |
[fonte](https://x.com/richardrx/status/2065082771987394651)
## Don't bet your product on an underpowered A/B test
quando, em traction ou survival stage, um teste de 1 semana mostra "variant B won by 12%" e você quer lançar para todos, calcule antes o sample size mínimo com `python3 S/scripts/revenue_math.py sample-size` |
se não alcança esse piso em tempo razoável (o script reporta "underpowered" acima de 8 weeks), não comece | teste coisas grandes (headline, offer, pricing structure, onboarding), porque efeitos grandes pedem menos sample |
nunca pare um teste porque o número parecia bonito no meio | sem volume, decida por pesquisa qualitativa: 5 boas entrevistas vencem um A/B test underpowered | cuidado com law of small numbers e confirmation bias |
porque: a maioria dos A/B tests de SaaS pequeno não tem volume para provar nada, mas fundadores trocam o produto inteiro pelo resultado | evidência: ProfitWell: nunca faça A/B test de preço,
você jamais terá volume ou contexto para o resultado significar algo | [fonte](https://x.com/richardrx/status/2061463480868229189)
## Celebrate signal quality, not list size
quando você lança uma waitlist e quer celebrar o headcount bruto, converta o tamanho em clientes esperados primeiro: uma boa waitlist converte 15-20% em pagantes, acima de 30% é excelente | trate a hipótese como não validada até existir uma transação |
porque: a waitlist valida que a dor é uma que pessoas pagam para resolver, não existe para vender, e tamanho absoluto é vanity metric, o sinal real é a qualidade ponderada por conversão |
evidência: 53 pessoas a 20% = 10 clientes, 1,000 pessoas a 1% = 10 clientes, mesmo resultado, percepção diferente | [fonte](https://x.com/richardrx/status/2045094511106220220)
## Translate churn points into LTV, not percentages
quando você trata o % de churn como vanity number e não como dinheiro, faça a conta churn->LTV com `python3 S/scripts/revenue_math.py churn-ltv` (o número anual dele, rampa de 12 meses, difere dos R$72,000 abaixo) |
a 25% de churn mensal em 1,000 usuários você precisa de 250 novos usuários/mês só para empatar, e se matar o tráfego pago o produto morre em ~4 meses | melhore a retenção sem Figma:
1. defina o Aha Moment | 2. meça time-to-value (TTV) do signup até ele | 3. pergunte "how do I deliver this faster?" | 4. se não der, quebre o caminho em micro-wins | 5. teste, meça, repita
porque: poucos calculam o que cada ponto de churn custa em LTV acumulado em 12 meses, e cortar churn é alavanca de caixa sem aumento de preço nem nova aquisição | evidência: SaaS de finanças,
ARPU R$120: cortar churn em 5 pontos (25%->20%) = +R$72,000/ano em caixa | [fonte](https://x.com/richardrx/status/2041184077106004289)
## Nine product metrics, each telling one thing
quando o fundador fixa em 1 número ou mistura o que cada métrica diagnostica, leia cada métrica como diagnóstico de 1 camada:
ARR = size (não necessariamente saúde) | Burn rate = risk (tempo até a morte) | CAC = efficiency (obsessão em baixá-lo pode piorar a conversão com um cohort menos qualificado) | DAU/MAU = engagement (<20% = bad sign) | LTV = product (o cliente vê valor?)
Churn = fit (usuário não entende ou não vê valor -> cancela) | NRR = real growth (>100% = good) | Gross margin = model (<70% em SaaS = problema, exceto AI wrappers) | Runway = survival (<12 months = danger)
trate 1 resultado ruim como alerta específico e leia o painel inteiro antes de prescrever correção: ARR sozinho não prova saúde, CAC baixo pode esconder cohort fraco, e crescimento forte sem margem ou runway pode ser fatal |
porque: métricas são como exame de sangue, 1 leitura ruim é crítica, tudo bom é saúde real, e o conjunto é o health check do negócio | [fonte](https://x.com/richardrx/status/2010675817483817384)
