# RCD: preço e monetização (leia quando definir preço, planos, trial, freemium ou desenhar página de preço)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
Siglas: ICP = perfil de cliente ideal | LP = landing page | CAC = custo de aquisição de cliente | LTV = valor do cliente no tempo de vida | MRR = receita recorrente mensal | CTA = chamada para ação
## Use a disfluent font for genuine deals - and name tiers for the mix you want
Quando a distribuição de planos está estável por meses ou os cards de preço parecem intercambiáveis (página polida escaneia fácil mas vende pouco): teste fonte disfluente (feia) só no preço de promoção genuína e mantenha o resto da UI legível |
escolha rótulos de tier por resultado (Wang et al.): Silver/Gold/Platinum (soam superiores) reduziram choice deferral mas baixaram o mix; Bronze/Silver/Gold (soam inferiores) moveram o mix para tiers mais caros |
trate a aplicação de Richard a nomes funcionais (Basic/Standard/Essential) como hipótese | meça separadamente purchase incidence e escolha inicial de tier | nomes aspiracionais vendem mais unidades,
nomes sem glamour vendem mais tier alto: escolha pela métrica que você otimiza (ver **Build a single value axis, then tune the decoy's distance to your target plan** em `references/rcd-preco.md`, que recomenda nomes aspiracionais estilo Starbucks) |
evidência: Motyka et al. (2016): fonte disfluente no preço de oferta induz processamento mais profundo e aumenta compras, embora as pessoas gostem menos do visual; Wang et al. (2024), 5 experimentos,
1,954 participantes: rótulos superiores aumentaram purchase incidence mas deslocaram escolhas para opções mais baratas; templates genéricos citados do post de @pankajstwt: 3 colunas Basic/Starter/Pro com includes quase idênticos | 2 colunas Launch/Scale |
pagamento único Starter/Premium/Pro mais Ultimate | [fonte](https://x.com/richardrx/status/2092692547244007852)
## Price from cost+margin floor and value ceiling - never tarot or competitor-minus-20%
Ao definir ou revisitar preço de SaaS, calcule piso e teto | piso = cost to serve (infra, suporte, ferramentas, tokens) + margem alvo | teto = valor de referência: o que o cliente paga hoje para resolver do jeito dele (Excel + 1.5h/day of admin) ou a perda de
não resolver | quantifique o delta em dinheiro para o cliente | deslize o preço entre piso e teto: valor fácil de provar, comprador convencido, pouca concorrência = suba; valor difícil de provar, comprador cético,
concorrente em toda esquina = contente-se com ~10% do valor gerado | nunca sustente preço com commodity features (work orders, scheduling, reports): só te põem na mesma tabela de comparação |
porque: preço baixo demais sinaliza baixa qualidade antes do uso; CAC come margem | evidência: R$10 por conta a 80% de margem dá R$50; CAC R$100 + margem R$40/mo = payback de 2.5 meses, e churn no mês 3 = você trabalhou 3 meses por R$20;
ICP oficina mecânica: ~12 quotes/month perdidos sem follow-up × R$800 ticket × 30% margin × recuperando 1/3 -> R$3,200/mo revenue, R$960/mo profit | [fonte](https://x.com/richardrx/status/2084250609687884144)
## The freemium trap, in numbers: higher conversion, far lower cash
Quando a conversão melhor do freemium tenta, rode os 2 funis antes de escolher plano free, com as mesmas entradas: R$80k/mo traffic, plans from R$199 | use freemium só se o free trouxer usuários *organic/viral* que você não pagou |
porque: os free users queimam tokens de IA | [fonte](https://x.com/richardrx/status/2072312844784152628)
Com freemium: ~8% -> 800 signups -> 80% activate -> 5% pay = 32 payers (R$6,368 MRR), saturando ~160 payers sob 20% churn; os 768 free users queimam tokens de IA (~$0.08 each); CAC real ≈ R$2,540/payer, payback ~13 months
Sem freemium: ~3% -> 300 payers = R$59,700 MRR (~10×), CAC ~R$275, payback ~6 weeks, LTV:CAC 5:1
## Whether freemium works is decided by the cost to serve a free user
Ao considerar plano free, sobretudo como fundador bootstrapped (non-bigtech), decida pelo *cost of free*: (1) custo de servir não pagantes | (2) quão longa e cara é a ativação | use free como canal de aquisição quando servir um usuário free custa quase nada e
o TTV (time to value) é curto (Slack: primeira mensagem em minutos; o TTV curto, não o caixa, sustenta) | trate conta free como aposta cara quando o produto roda em IA (tokens em dólar) ou a ativação é longa: pequena fração de usuários financia a aposta,
que exige bolso fundo (a exceção, não o fundador médio) | senão cobre, cobre bem e cobre cedo | planeje com 3-4% free-to-paid conservador (o funil de **The freemium trap, in numbers: higher conversion, far lower cash** modela 5% dos ativados pagando;
ver **The funnel leaks at three points - diagnose which before fixing** em `references/rcd-retencao.md` para a mediana de 8% de Kyle Poyar) | evidência: em média amigável só ~3-4% do freemium converte |
[fonte](https://x.com/richardrx/status/2071962778072469560)
## Price is the cheapest money - stop anchoring it to the cheapest competitor
Ao definir ou revisitar preço, ou temendo um "no.": suba o preço em direção ao valor | espere que aumento de 30% no preço renda menos de 30% de MRR (algum churn); o que sobra é quase caixa puro, sem aquisição no meio;
crescer canal 30% custa dinheiro e tempo e tem teto | evite preço baixo, que custa depois: menos orçamento para alcançar o ICP | armadilha de obsessão por CAC (a métrica real é o *gap* CAC↔LTV, que o preço alarga dos dois lados) |
churn maior, porque barato atrai comprador sem compromisso | sustente o preço com valor percebido: sua página e o primeiro uso justificam ou destroem | porque: pricing é a maior alavanca de SaaS, mas ~90% dos produtos estão subprecificados;
o fundador, que conhece cada limitação, ancora no concorrente mais barato, enquanto o comprador só vê o problema resolvido | [fonte](https://x.com/richardrx/status/2071634185228329219)
## 1% on price beats 1% on acquisition - you raise prices too little and too late
Quando passaram mais de 12 meses desde a última mudança de preço e o produto melhorou: teste o preço novo só em clientes novos | nunca toque a base | conte o teste como vitória se o ticket maior compensar a queda de conversão (quem paga mais churna menos) |
suba o preço gradualmente, ancorado em valor, e comunique o que melhorou | nunca envie aumento nu | nunca teste o preço em si abaixo do piso de amostra de `python3 S/scripts/revenue_math.py sample-size` (falta volume) |
experimento de página de preço só acima do piso | abaixo do piso: segmente clientes e rode willingness-to-pay research | porque: loss aversion deixa o preço intocado, pois o medo de perder pesa mais que a chance de ganhar |
evidência: 1% de melhora em preço gera ~8-11% mais lucro (ProfitWell) em margens típicas de SaaS; 1% de melhora em aquisição rende ~2%; 70% dos executivos ranqueiam aquisição como principal alavanca de crescimento |
[fonte](https://x.com/richardrx/status/2062127283977019757)
## Competing on price is adverse selection - you filter in the worst client
Quando tentado a diferenciar só por ser mais barato que um big player, siga Kawasaki "Be a baker, not an eater": asse sua própria torta via nicho (a CRM for facial-aesthetics clinics, not another CRM); cobre 5x sem comparação |
use o peso do gigante contra ele (jiu-jitsu): ache os pontos cegos dos grandes em reclamações públicas (ReclameAqui, app stores, Google Places, communities, FB/WhatsApp groups, niche sites) |
minere reclamações para nicho, ângulo, vocabulário, dor e promessa da sua LP | aceite que será copiado: vitrines parecem iguais, o modelo por baixo (seu nicho, ângulo, economia) não |
porque: copycats guiados por preço atraem caçadores de pechincha, que entram por você ser o mais barato e saem no segundo em que alguém é R$1 mais barato; espere churn alto, zero lealdade e mais tickets de suporte |
evidência: cada reclamante representa ~26 silenciosos igualmente insatisfeitos; McDonald's is a real-estate company dressed as a burger joint; BK is royalties | [fonte](https://x.com/richardrx/status/2062314549483589691)
## Make the middle plan the one you actually want to sell
Em página SaaS, atribua função a cada tier, sobretudo se copiado do concorrente. Use o decoy effect. Ponha o alvo (Pro) no meio, um plano claramente inferior em 1 atributo importante (user cap, no critical integration,
no priority support) abaixo e Enterprise acima só como âncora de preço.
Siga a regra de planos de `references/rcd.md`. A origem alerta que 4 ou mais disparam o paradoxo da escolha. Pergunte "What is my decoy today?" Se não souber nomeá-lo, provavelmente falta.
Evidência: no MIT, Ariely comparou os tiers de The Economist. Online/combo com decoy só-impresso: 16%/84%. Sem ele: 68%/32%, receita do combo caiu mais da metade. Estimativa de +30-43% em assinaturas. [fonte](https://x.com/richardrx/status/2059951433827426437)
## Ask for the card in trial - but optimize for the right ICP, not raw conversion
Ao escolher entre trial com cartão e sem cartão (ou freemium), ou ao desenhar cobrança recorrente no mercado brasileiro: espere que cartão obrigatório multiplique a conversão trial-to-paid mas encolha os cadastros |
pese o funil dos 2 lados: trial com cartão converte mais forte mas te deixa sem volume; trial sem cartão inunda o funil de baixa intenção | rode a conta completa, não só a taxa de conversão |
no Brasil, considere PIX recorrente: a dinâmica difere da cobrança mensal em cartão | pergunte qual modelo atrai e retém o ICP certo, não qual converte mais | evidência: ChartMogul 2026 (US, 200 products): trial com cartão converte ~31.4% vs 8.9% sem (3x+);
funil: 1,000 visitors -> 30 trials -> 9.4 paying (com cartão) vs 85 trials -> 7.5 paying (sem); o autor observa que coortes de PIX recorrente churnam mais que coortes de cartão | [fonte](https://x.com/richardrx/status/2055247161349054950)
## Frame the upgrade as a loss at the moment of value, not a feature you're selling
Quando um free user feliz e ativo nunca faz upgrade, ou a taxa de upgrade está abaixo de 5%: lembre o que o usuário investiu e perde, com 3 framings que vencem prompts genéricos de limite/desconto/feature-gate |
timing e contexto do gate importam mais que o gate | [fonte](https://x.com/richardrx/status/2046544442216054981)
(1) Sunk cost: mostre os ativos que o usuário construiu: "You created 47 custom reports. On the free plan you lose access to 40." | (2) Loss aversion: enquadrar perda converte mais que enquadrar ganho: "You'll lose access to 8 months of history" vence
"Get unlimited history."
(3) Limited-access gate: ligue a um resultado iminente e conhecido: "Your report is ready. To export as PDF, activate Pro."
## Engineer the comparison frame with a decoy and a high anchor - and drop Free from the top
Se Pro não converte entre Free e Enterprise sob consulta ("price on request"), mude a comparação. Opções parecidas atrasam a escolha.
Tire Free do topo visível: ancora tudo em zero. Abra com preço maior, anterior ou Enterprise. Insira um Starter com limitações relevantes a R$79 logo abaixo do Pro a R$99: o decoy favorece Pro por R$20 a mais.
Evidência: The Economist vendeu 3x mais print+digital com decoy só-impresso de mesmo preço que ninguém comprou. O autor cita +10-20% de conversão só com reframing. [fonte](https://x.com/richardrx/status/2044014136770580743)
## Tie the trial's end to value consumed, not the calendar
Quando copiou o trial de 14 dias de um concorrente e a conversão paga falha, ou ao definir a duração do trial do zero: nunca bloqueie acesso por contagem fixa de dias (7/14/28) | dispare o gatilho de cobrança por consumo de valor,
depois da primeira vitória real | nunca ponha paywall antes de um micro-win claro ou antes de o usuário resolver o problema central | só conte com sunk cost se o usuário construiu ativo real; onboarding ruim produz frustração, não switching cost |
porque: paywall precoce mata a conversão e gera boca a boca ruim | [fonte](https://x.com/richardrx/status/2033502548301091057)
Defina a duração com 4 variáveis: 1. Product complexity: enterprise precisa de tempo para compliance/security review, não só do usuário | 2. Time to Value: Spotify entrega em segundos; CRM precisa de dias de dados
3. Usage frequency: produto de uso raro pode precisar de trial longo, ou de nenhum; ferramenta de imposto de 1 vez por ano não deve ter trial | 4. Card entry: sem cartão, trial mais curto para criar urgência;
  com cartão, vigie o churn silencioso do mês seguinte
## Order pricing rows by the serial-position effect: killer feature first, differentiator last
Ao dispor as linhas de feature num card de preço ou tabela de comparação, explore o serial-position effect (primacy + recency): atenção e memória se concentram no primeiro e no último item |
topo, o value anchor: nunca abra com "24/7 support"; abra com a core/killer feature que resolve a dor principal do ICP e justifica ~80% do ticket e o ROI | meio: features utilitárias (exports, integrations, storage limits);
o usuário as escaneia para comparar com o plano seguinte e não as memoriza, o meio é "a cognitive black hole" | base (perto do CTA): diferencial, bônus ou gancho de loss-aversion, como lifetime guarantee ou dedicated support |
formato: 1ª linha em negrito (core feature), última linha em negrito (super bonus), linhas utilitárias do meio em cinza | [fonte](https://x.com/richardrx/status/2029623167900061970)
## Engineer the pricing page with Good-Better-Best and control the comparison
Use GBB no desenho e correção da página, sobretudo se houver perda de conversão no fim apesar de CAC forte. O LTV perdido costuma refletir paralisia de escolha: sem referência (priming + anchoring), comparam com "nothing" ou o concorrente mais barato.
- **Good** ancora baixo. Limite para o usuário sentir a falta. Nunca free: encarece o resto por contraste.
- **Better** é o padrão (~80% dos compradores), mais perto de Good que de Best: "paying only ~20% more I get double?" Destaque por cor, tamanho ou badges.
- **Best** ancora valor para baratear Better na comparação, como a bicicleta de fibra de carbono faz pelas rodas de carbono.
Compare em 1 eixo, nunca "10,000 tokens" contra "Priority Support". Prefira crescimento linear, idealmente assimétrico. Siga **Make the middle plan the one you actually want to sell** em `references/rcd-preco.md`.
Escolha indicadores a favor da tese, como em "Brazil vs Paraguay". "Stop making the user do the math - do the math for them."
Evidência: Briesch et al. (1997) e Mazumdar et al. (2005), reference-price models. Chernev (2015), choice overload. Em 2 tabelas BR-vs-PY, mudar indicadores inverte quem "vence". Mockup de 4 tiers destaca "Most Popular" junto da âncora alta (Hick's law / few
options). [fonte](https://x.com/richardrx/status/2018693884449009956)
## Build a single value axis, then tune the decoy's distance to your target plan
Ao nomear e precificar tiers, deixe óbvia a "value staircase": suba créditos/usuários ou benefícios qualitativos (24/7 human support, features especiais), nunca ambos. No padrão Starbucks (Tall/Grande/Venti), todos os nomes soam bem e elevam a marca.
Decoy perto do plano caro barateia o caro por comparação. Perto do barato, o decoy vira a melhor oferta.
Nomes aspiracionais elevam purchase incidence. Sem glamour, deslocam o mix para cima. Veja **Use a disfluent font for genuine deals - and name tiers for the mix you want** em `references/rcd-preco.md`.
[fonte](https://x.com/richardrx/status/2018357024543715480)
