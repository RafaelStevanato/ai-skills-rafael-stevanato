# RCD: churn e retenção (leia quando diagnosticar churn, desenhar tela de cancelamento ou projetar retenção e lock-in)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
Forma de UI: o `SKILL.md` vence (sem pop-up aberto pelo sistema; progresso e escassez só reais). Ver a 1ª armadilha de `references/rcd.md`.
Siglas: ICP = perfil de cliente ideal | LP = landing page | CAC = custo de aquisição de cliente | LTV = valor do cliente no tempo de vida | MRR = receita recorrente mensal | ARR = receita recorrente anual | ARPU = receita média por usuário | NPS = Net Promoter Score |
TTV = time-to-value | CS = Customer Success | CSM = Customer Success Manager
## The funnel leaks at three points - diagnose which before fixing
Ao triar onde o funil vaza, case cada sintoma com seu dono (fundadores brasileiros veem 3 buracos comuns no funil de SaaS) | porque: as causas se misturam, então construa primeiro ICP claro e oferta boa, depois experiência alinhada à promessa;
copy não salva tráfego errado, cheque a fonte de aquisição primeiro | evidência: Kyle Poyar/ChartMogul+ProductLed (Jan): median free-to-paid 8%; trial-without-card good 4-6%, great 10-15%; trial-with-card good 25-35% (US) |
[fonte](https://x.com/richardrx/status/2085056354360729949)
1. Cancela no mês 1-2: falta onboarding ou a LP prometeu errado e trouxe usuário fora do ICP -> corrija ativação e expectativa (onboarding ausente = problema de produto: encurte o caminho até o valor |
  promessa errada = problema de marketing: aperte a promessa)
2. Muitos trials, poucos pagantes: paywall no momento errado ou escada de valor quebrada -> corrija timing do paywall e escada de valor | 3. Muitas visitas, poucos cadastros: ICP confuso, proposta de valor genérica ou ambos -> corrija ICP,
  posicionamento e fonte de tráfego
## Churn and payback are one problem, measured in two places
Quando você corrige churn na tela de cancelamento e persegue CAC menor no gerenciador de anúncios ao mesmo tempo: corrija a ativação e encurte o TTV; nunca corrija churn só na tela de cancelamento nem persiga só CAC menor |
antes de perseguir CAC menor, conte os clientes que morrem antes de pagar o que custaram | cheque churn que não é de ativação (preço, canal ruim) | porque: a primeira sessão decide os dois, no intervalo entre entrar e sentir que o produto funciona;
ativação retém mais e leva cada cliente além da linha do payback antes de sumir | evidência: cliente que morre no mês 2 com payback de 4 meses nunca fecha a conta | [fonte](https://x.com/richardrx/status/2071931705573748896)
## Switching cost is what turns months of LTV into years
Ao projetar retenção ou lock-in, ou ao explicar por que um produto útil ainda churna: engenhe switching cost de propósito, como juros compostos que crescem o valor do produto no tempo;
instale hábito de propósito (leva meses, separa LTV de meses de LTV de anos) | porque: switching cost é o esforço que o usuário *percebe* ao sair; custo baixo = histórico fino e saída fácil;
sunk cost prende o usuário como prende o investidor em ação em queda | [fonte](https://x.com/richardrx/status/2069382946214080985)
5 alavancas: 1. **Muscle memory** (Superhuman/Photoshop shortcuts) | 2. **Mental model** (Mac↔Windows, Gmail labels) | 3. **Accumulated personalization** (Spotify playlists, home-screen layout) | 4. The **vault effect** (iCloud/Drive/years of WhatsApp) |
5. **Autopilot/habit** (variable-reward Skinner-box loops; na forma de UI, só rotina formada por progresso real, nunca recompensa variável fabricada)
## Tell the existing base about upgrades before they want to leave
Quando lançou versão ou feature melhor mas anunciou só fora, ou o suporte oferece migração só no cancelamento: ofereça upgrades e migrações de forma proativa a usuários ativos | não dependa de e-mail de release que ninguém lê nem de post no Instagram |
não espere o cancelamento: migração oferecida nele converte expansão limpa em retenção de emergência | pergunte: "When we shipped the last relevant feature or version, how many active customers were told?" | acompanhe Net Revenue Retention (NRR) |
porque: divulgar versão nova só para tráfego frio (para não canibalizar o produto antigo) é vetor sorrateiro de churn; a base assume que a versão antiga é o teto e sai quando o concorrente parece melhor |
evidência: em B2B SaaS, NRR acima de 110% separa crescimento sustentável de funil vazando | [fonte](https://x.com/richardrx/status/2056715097796411514)
## Design the cancel screen - it's your last conversation, not a form
Quando o fluxo de cancelamento é só "Are you sure?" com 2 botões, ou o template padrão do Stripe, enquanto o cadastro foi cuidado: desenhe a tela como última conversa, rode 3 jogadas |
porque: formulário burocrático desperdiça a última chance de reter; perda concreta pesa mais que benefício abstrato (loss aversion) | [fonte](https://x.com/richardrx/status/2054562119962501186)
1. Mostre perda concreta: "You'll lose access to relationship data on your 476 configured clients and 8 months of history" | 2. Ofereça alternativa antes do adeus: "Pause 30 days instead?" ou mais 1 mês grátis (ChatGPT faz bem)
3. Colete o motivo com pergunta aberta: "What was missing for you to stay?" | nunca use dropdown: raramente lista o motivo real
## Churn starts on the landing page, not at cancel
Quando o churn de 30 dias é alto mas o NPS está bem, suspeite do que você prometeu antes da entrada, não do produto; recalibre a promessa à entrega real e ao ICP | porque: promessa de LP que o produto não entrega cria dívida de expectativa;
o usuário pensa "this isn't what I expected" todo dia e a decepção vem pré-programada, mesmo com produto excelente | [fonte](https://x.com/richardrx/status/2049568514311172355)
Audite 3 descompassos: 1. Promessa de resultado vs entrega da ferramenta ("Increase sales 30%" -> a metrics dashboard) | 2. Promessa de simplicidade vs produto complexo ("Set up in 5 minutes" -> 47 fields, 3 integrations, 20-min tutorial)
3. Promessa para o ICP errado (a LP fala com startup de 2 pessoas; o produto foi feito para time de 15 pessoas em escala)
## Anchor one-time-job products to a recurring life event
Quando o produto resolve problema pontual (resume builder, contract/legal-doc generator, data migration tool, pitch-deck builder, due-diligence platform) e o churn sobe mesmo com 4.2 stars e NPS positivo: use jobs-to-be-done, nunca fabrique engajamento |
ancore o produto em evento que já recorre na vida do usuário e volta todo ano sem empurrão | pergunte: "If the job my product does is finished, what life event justifies the user coming back?" | sem resposta = problema de modelo de negócio, não de produto |
porque: produto contratado para trabalho pontual gera churn estrutural; o usuário que ama e cancela terminou o trabalho, e nenhum valor contínuo o traz de volta | evidência: TurboTax (software americano de imposto de renda) atrelou-se à temporada de imposto;
o evento torna o uso inevitável e o produto virou ritual | [fonte](https://x.com/richardrx/status/2047620778338795918)
## Treat support volume as a design problem, not a staffing one
Quando o suporte é seu maior gargalo, sobretudo com produto de low-ticket/impulse-buy, e você quer automatizar tickets: corte o volume no próprio onboarding com interface que responde antes da pergunta |
em SaaS, redesenhe a jornada: adicione FAQ contextual no produto e UI que se auto-responde | não pare em automatizar o suporte: isso trata o sintoma; o redesenho da jornada corrige a causa e pode cortar churn também |
porque: produto digital de ticket baixo gera até 3x mais suporte que tickets convencionais | evidência: caso antigo da McAfee cortou o volume de suporte em 90% com FAQ em texto puro, sem chatbot | [fonte](https://x.com/richardrx/status/2047289409238712726)
Espere 3 drivers: 1. Perfil de comprador diferente (menos paciência, menos familiaridade digital, mais expectativa de ajuda humana) | 2. Compra por impulso (baixo atrito -> compra sem entender -> busca suporte) |
3. Custo de oportunidade invertido (perguntar é mais fácil que procurar)
## Strip the jargon before you blame onboarding
Quando o churn é alto e onboarding e produto já foram revisados, revise linguagem e estrutura: reescreva copy densa e cheia de jargão em linguagem simples, mesmo em tema complexo |
exemplo: cláusula contratual densa e jurídica (X vermelho) vs reescrita simples "In this contract you authorize the bank…" (check verde), com destaque "Easy-speech bias" | vigie 2 vieses: curse of knowledge (você sabe demais e esquece que o outro não sabe) |
easy-speech bias (linguagem simples parece mais confiável e aumenta a consciência) | porque: o fundador técnico escreve em jargão; o ICP compra por salto de fé, nunca percebe valor, acumula pequenas decepções e cancela |
[fonte](https://x.com/richardrx/status/2041829519611371727)
## Retention is raising the cost of leaving day after day - iFood's behavioral lock-in
Em retenção ou lock-in de longo prazo em qualquer escala, aprenda com o mecanismo, de forma ética | adicione camadas de valor que encarecem a saída: data history, integrations, financial products, workflow embedding |
mire em elevar o custo de sair ao longo do tempo, não só em "satisfy" | porque: o iFood é o lock-in comportamental mais sofisticado do Brasil; cada camada (delivery, dados, crédito,
cartão) eleva o custo psicológico e operacional de sair (sunk-cost effect mais dependência de ecossistema); o restaurante fica porque sair ficou caro demais, não porque o iFood é bom; retenção não é feature |
[fonte](https://x.com/richardrx/status/2037543117612630126)
## Churn math: restructured onboarding can preserve R$4.8k MRR from an existing base
Ao justificar investimento em onboarding para fundador guiado por números, mantenha as unidades explícitas; churn menor também eleva valuation, porque toda ação de crescimento opera com mais margem |
evidência: 6% de churn em 900 usuários a R$300 ARPU = 54 cancelamentos, R$16.2k MRR saindo por mês; onboarding reestruturado (contextual welcome + empty state + activation checklist) cortou cancelamentos em ~30%;
~16 contas ficaram, preservando R$4.8k MRR: R$57.6k ARR run-rate, ou R$52.8k sobre os 11 meses de vida média declarados no post; sem tráfego novo, sem feature nova | [fonte](https://x.com/richardrx/status/2034571753263939621)
Cancelamentos mensais = base × churn mensal | Cancelamentos evitados = cancelamentos × redução relativa | MRR recuperado = cancelamentos evitados × ARPU | ARR run-rate = MRR recuperado × 12
Valor de coorte = MRR recuperado × vida média declarada em meses
## Engineer addiction like a game so CS isn't a churn tax
Ao diagnosticar por comportamento: ganhe retenção em 3 fases de game design | dropout nos minutos 2-8 do onboarding = Fase 1 | ~1.3 logins/semana quando deveria ser 4x = Fase 2 | um funcionário que sai mata a conta inteira = Fase 3 |
LTV:CAC abaixo de 3:1 = você financia produto que não se sustenta organicamente | porque: Customer Success é o imposto de um produto não viciante; se precisa de exército de CSMs para parar cancelamentos, o produto falhou;
o concorrente real é o tédio (CAC infinito); o CNPJ que compra seu SaaS tem o mesmo cérebro de um jogador de Candy Crush | [fonte](https://x.com/richardrx/status/2017274698699067466)
Fase 1 - Time-to-value vs. cognitive load: descarte o setup wizard (pedir trabalho antes de valor soa território hostil em 10 segundos) | use progressive disclosure: deixe criar e ver resultado antes de pedir email/cartão (Zeigarnik effect = tensão de laço
incompleto; endowment effect = valoriza 3x mais o que ajudou a construir) | empty states vendem o sonho: nunca mostre "0 data" nem template em branco, popule um demo que simula uso do dia 30
Fase 2 - Habit loop / retention as biology: não entregue software passivo que só reage (não cria dependência), entregue recompensas variáveis proativas (achados reais que o operador consegue verificar, nunca recompensa fabricada) |
o sistema de recompensa mesolímbico libera dopamina na antecipação, não na recompensa; recompensa previsível (relatório mensal) cria tolerância, a variável mantém o laço vivo: "we detected a positive anomaly yesterday" |
converta vanity metrics em gatilhos de loss-aversion: "Your team broke a record and you haven't seen it" | adicione escassez temporal de dados: "sync in 24h or lose the weekly benchmark" (só com prazo real do dado, nunca prazo criado para pressionar)
Fase 3 - Defensive moat: produto single-player morre quando o champion sai (dependência de pessoa, não da org) | construa modo multiplayer e data debt via social switching cost e network effects |
faça o trabalho do Usuário A bloquear ou depender do Usuário B | adicione relatórios que exigem aprovação multi-stakeholder e dashboards que agregam 3 departamentos | alvo: sair exige reunião de alinhamento entre Sales,
Ops e Finance -> churn negativo por inércia burocrática; datasets acumulados somam organizational endowment effect
## The 3 biggest churn reasons - and the fix for each
Quando o churn é alto e você não sabe a causa, diagnostique primeiro: separe 3 grupos de usuário, cada um com dono e correção próprios | nunca trate todo churn como um problema só | [fonte](https://x.com/richardrx/status/2001408166404530231)
1. Nunca chegaram ao valor (ativação, onboarding ruim): imersão guiada gradual no que mais valorizam | Zeigarnik progress bar (a incompletude cutuca) | tooltips direcionados em features inexploradas (na forma de UI: dica inline em linha reservada,
  nunca tooltip aberto pelo sistema)
2. Chegaram ao valor e saíram (falta valor percebido): mostre o ROI do usuário em dashboard simples (Grammarly mostra words helped) | promova descoberta de features continuamente | construa comunidade |
  3. Sofreram (interface difícil/confusa): rode um projeto de design de produto de verdade
