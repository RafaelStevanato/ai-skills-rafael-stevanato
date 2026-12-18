# Posicionamento, ICP e go-to-market (leia quando dimensionar mercado, definir ICP, desenhar indicação, validar primeiros usuários, escolher canal ou diagnosticar gargalo)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
## Size the market with TAM -> SAM -> SOM (and know which one matters)
Ao dimensionar mercado, montar deck ou julgar se um nicho é grande o bastante, trate o mercado real como muito menor que a população | defina TAM como teto endereçável teórico (213M de brasileiros viram ~101M de portadores de cartão de crédito para app pago) |
defina **SAM** como a fatia realista que seu modelo alcança (~40% no exemplo dele) | defina **SOM** como o 1-5% que você ganha de fato em ~36 meses, derivado de CAC, ativação, capacidade de suporte e LTV reais, nunca de % chutado |
não tente mudar o TAM: mude quanto do SAM você converte e retém | porque: investidores costumam ignorar TAM abaixo de ~R$1B, e o número que importa é o **SOM**, o que você consegue capturar |
evidência: RepareCar: ~76k mechanic shops (honest TAM) -> SAM ~47k -> ~3% ≈ 1,414 shops ≈ R$1.6M ARR; ritmo atual (~10 shops/day) ≈ 7% of SAM in 12 months | [fonte](https://x.com/richardrx/status/2070140923380420796)
## Frame the referral prize as a gift to the friend, not a commission to the referrer
Ao projetar ou corrigir programa de indicação (padrão "refer a friend, get $20"), venda a recompensa como presente ao amigo, não comissão a quem indica | aplique o framing effect: mostre o prêmio do lado do receptor ("João gave you 500MB") |
peça a indicação no pico de valor: logo após ganho concreto ou quando o usuário bate num limite | evite dinheiro: dê recompensa que aprofunda o uso do seu próprio produto | embuta a indicação como operação contínua no produto, não campanha pontual |
porque: programas MGM (member-get-member) vencem por framing e timing, não só por recompensa dupla; dinheiro torna a troca transacional e benefício no produto parece presente genuíno |
evidência: Dropbox grew 3900% in 15 months (100k -> 4M users), pico perto de 3M convites em um único mês; ~1/3 dos usuários já chegava por word-of-mouth antes do programa | [fonte](https://x.com/richardrx/status/2061766945582559509)
## Pick a deliberately under-served niche as your ICP
Com tração inicial e tentação de "embrace the world" por medo de TAM pequeno, escolha um nicho nítido: ICP (ideal customer profile) não é "everyone who could use my product" | valide 4 filtros de ICP (abaixo) |
porque: nicho nítido vence a falta de nicho (você não vence o generalista gigante entrincheirado); com ICP claro a falha tem diagnóstico ("I got the messaging wrong"), sem ele você não sabe se produto, copy, canal,
preço ou público falhou e todo teste queima runway | [fonte](https://x.com/richardrx/status/2056789797646029232)
1. O segmento sente a dor com peso real (dor proporcional ao que se perde quando o problema fica sem solução: lead perdido custa R$3,000 a uma clínica de estética facial vs. R$60 a um barbeiro) | 2. O TAM é grande o bastante para sustentar a operação |
  3. O segmento tem dinheiro para o ticket exigido, então a unit economics fecha | 4. Founder-fit: dá linguagem nativa, rede rápida de validação e instinto que dinheiro não compra
## Don't claim PLG without the four structural conditions
Ao escrever pitch deck ou estratégia que chama o motion de "self-service" / PLG, exija as 4 condições antes de afirmar PLG | se falhar nas condições, rode sales-led com honestidade |
porque: product-led growth (PLG) é consequência de condições estruturais, não decisão de produto declarada, e a maior parte do B2B SaaS que se diz PLG é sales-led com rótulo PLG | evidência: Brazil has ~20,000 companies with 100+ employees,
e só ~a dozen B2B SaaS onde PLG faz sentido econômico real | [fonte](https://x.com/richardrx/status/2051262752547536941)
1. TTV < 10 minutes (demo de consultor, suporte de API ou implementação paga = não é PLG; tell: full trial, zero activation) | 2. Ticket abaixo de ~R$1,000 (ticket maior = buying committee)
3. Virality ou colaboração nativa (Notion, Figma e Slack puxam usuários; ferramenta de CRM/AI precisa de SDRs, demos, follow-up) | 4. Mercado endereçável enorme com TAM bottom-up real
## Charge your first ten users from day one
Ao validar produto novo e sentir vontade de dar acesso antecipado de graça para "build a base", cobre dos 10 primeiros usuários desde o dia 1, mesmo com o produto em protótipo | traga os 10 de comunidades fechadas, alcance pessoal ou guerrilha pura |
quando alguém disser que não pode pagar, pergunte: "What does the system need to do for you to pay right now?" e trate o atrito do pagamento como parte do teste | colete feedback denso | comece o design visual só depois de ~20 usuários pagantes |
em apps B2C, mude o método (ex.: pré-venda de solução em andamento) e mantenha o princípio | porque: os 10 primeiros definem a curva inteira do produto e pagamento é o teste mais barato de dor real |
evidência: RepareCar: as primeiras 25 oficinas testaram o protótipo; o time visitou cada oficina, cobrou no fim e desenhou o visual só depois de 20 oficinas pagantes | [fonte](https://x.com/richardrx/status/2048359526487716333)
## Reverse-engineer the funnel math before celebrating an MRR target
Ao ouvir "is it hard to hit X MRR?" ou dimensionar aquisição para uma meta de clientes, trate a meta de receita como problema de tráfego e retenção e trabalhe de trás para frente |
atribua o problema a dev, design e marketing juntos, porque nenhuma função isolada é dona | porque: churn reseta o funil inteiro, em silêncio, todo mês | evidência: 20% monthly churn -> 5-month average lifetime;
em ticket baixo, muitos operam com 40-50% churn, então "the bucket never fills" | [fonte](https://x.com/richardrx/status/2046222319912132977)
Para 2,500 clientes líquidos com 5% de conversão de LP, precisa de 50,000 visitantes | com anúncios a 3% de CTR de criativo, precisa de ~1.6M impressões | trate 5% e 3% como top-decile: a maioria cai em 1-2% de LP e abaixo de 1% de CTR, então teste dezenas
Adicione o leaky bucket: com 20% de churn mensal, você repõe 500 clientes todo mês para sempre só para ficar parado (≈10,000 visitors / 333,000 impressions)
## Concentrate channels with the Bullseye framework, not scattershot testing
Ao espalhar conteúdo e tráfego por muitos canais sem leitura clara do que funciona, priorize distribuição com foco usando o framework Bullseye (do livro *Traction*), em 3 anéis de prioridade |
escolha entre canais com ICE Score (Impact, Confidence, Ease, cada um de 0-10, divida por 3, priorize) | feche a lacuna que o livro ignora: escalar distribuição sobre estrutura de recepção quebrada (LP, onboarding,
primeiros passos do produto) não gera crescimento, então rode distribuição e retenção simultaneamente, não em sequência | porque: testar dez canais ao mesmo tempo esconde o que gerou resultado, e você culpa o canal quando o negócio trava |
[fonte](https://x.com/richardrx/status/2036035304868434115)
Inner ring: no máximo 3 canais de maior potencial, com foco total | Middle ring: até 6 canais sondados com pequenos experimentos | Outer ring: tudo que é plausível no longo prazo, sem foco ativo agora
Rótulos do Bullseye: What's Possible -> What's Probable -> What's Working | triângulo "Marketing Framework for Startups": Prioritization, Testing, Quick Iteration
## Diagnose the bottleneck: no entries is distribution, leaving without paying is design
Quando um builder lança app, ganha quase zero usuários e espera que um redesign o resgate, separe o diagnóstico: se ninguém entra no produto, é problema de distribuição; se entram, não pagam e saem, é problema de design |
leia *Traction*, mesmo que possa pagar agência ou time de marketing | cheque o awareness level de cada canal, não só o custo por canal: o awareness level muda conversão e retenção conforme onde e como o usuário chegou |
porque: design não salva um "ghost product", ele otimiza e eleva o LTV do que já tem tráfego e não fabrica demanda | [fonte](https://x.com/richardrx/status/2027721170569564521)
