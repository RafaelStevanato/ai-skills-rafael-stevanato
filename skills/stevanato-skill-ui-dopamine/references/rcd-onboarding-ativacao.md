# Onboarding e activation RCD (ativação, churn inicial, aha, TTV e trial)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
Forma de UI: o `SKILL.md` vence (sem pop-up aberto pelo sistema; progresso e escassez só reais). Ver a 1ª armadilha de `references/rcd.md`.
## Measure activation, not signups
nunca use signups, session time ou tour completion como métrica de sucesso, e troque cada um:
signups -> activation rate | session time -> time-to-first-useful-action (e sua repetição) | onboarding completion -> D7 retention
ache o aha moment empiricamente: liste o que todo cliente pagante fez na semana 1 e o usuário churnado não fez, cheque atos colaborativos primeiro (invite, share, comment) e ancore em TTV/time-to-value |
porque: sem saber quanto o usuário leva do signup ao aha moment, você não mede o que importa | evidência: Userpilot benchmark (547 companies): avg TTV 1d 12h 23m, top performers under 5 min |
SaaS activation rate avg 30-37%, top quartile 40%+, under 20% = structural problem | D7 retention avg 10-15%, over 30% is strong | [fonte](https://x.com/richardrx/status/2059616501544468624)
## Design onboarding as a behavioral trigger, not a feature tour
quando usuários novos evaporam sem reclamar, classifique non-activation silenciosa (cadastra, some em cinco minutos, nunca churna formalmente) como problema de activation, não de produto | dispare um comportamento rápido, nunca narre features |
ache o único comportamento que separa estatisticamente retidos de perdidos, faça dele a activation north star e meça toda decisão de onboarding contra ele | abra pequenos loops (complete profile, invite 3 colleagues, send first message) |
porque: Zeigarnik effect, o usuário carrega uma tarefa inacabada | evidência: Slack: times que trocaram 2,000 messages tiveram 93% de probabilidade de ficar | Facebook: 7 friends in 10 days, foco único da empresa, repetido em todo all-hands |
[fonte](https://x.com/richardrx/status/2053878928494690414)
## Trial conversion is a journey problem, not a pricing problem
quando usuários cadastram, fazem "a bunch of nothing" e nunca voltam, trate o trial como teste de valor e diagnostique qual dos 3 modos de falha se aplica:
1. Blank dashboard: torne o 1º passo óbvio e imediato, leve a valor ou micro-win, abandone "explore our product" | 2. Lost before value: instale Clarity, veja onde travam, otimize esse clique |
  3. Lost to life: envie progress email ("you created 3 reports, your team accessed 12 times, you're in the top 20%"), não um "trial ending" genérico
porque: o trial testa valor, e trial mais longo não salva onboarding ruim | [fonte](https://x.com/richardrx/status/2052096365128273956)
## Treat sub-30-day churn as an onboarding fix, not a feature gap
quando usuários saem antes de gostar do produto e você quer lançar features, trate churn dos primeiros 30 dias em SaaS early-stage como problema de onboarding, nunca adicione features para consertá-lo | diagnostique com 3 perguntas:
1. quanto leva até o 1º resultado real? "It depends" ou mais de um dia = você sangra usuários | 2. o usuário sabe onde está? use progress bar ou checklist | 3. o que acontece quando ele larga no meio (email, push, nada)?
  use o Zeigarnik effect para lembrar que ele começou
aplique o Progress effect: quem vê 30% pronto termina mais que quem vê 0% | começar em 0% é erro de design: toda progress bar começa em 20% ou mais (o crédito inicial vem de passo concluído de fato, nunca de valor inventado) |
[fonte](https://x.com/richardrx/status/2046212675017887881)
## Celebrate the activation moment, don't just confirm it
quando o usuário completa uma 1ª ação difícil (1ª transaction, 1ª integration) e recebe um success state estático, mostre um gráfico subindo, não um número: é progresso e cria memória emocional do produto |
engenheire o peak moment no ponto de maior vulnerabilidade emocional, logo depois de o usuário vencer o esforço | escale movimento e sensação de conquista ao esforço investido | porque: peak-end rule,
usuários julgam uma experiência pelo pico emocional e pelo final, raramente pela média | evidência: Stripe mostra um gráfico subindo (não um número) no momento em que a 1ª transaction processa, e o fundador que integrou às 3am lembra exatamente onde estava |
[fonte](https://x.com/richardrx/status/2040415841628651689)
## Give the trial an active goal, not passive access
quando seu trial é acesso aberto sem desafio nem meta, troque o trial passivo ("use it if you want, cancel guilt-free") por um trial com meta ativa, que constrói commitment antes da cobrança |
defina uma meta diária recorrente e exija que o usuário faça opt-in e a conclua | espere que cada dia concluído suba o custo psicológico de cancelar | porque: progressive commitment |
evidência: Wispr Flow desafia usuários do trial a ditar 100+ words por dia por 7 dias, parece generoso, é behavioral science | [fonte](https://x.com/richardrx/status/2037316988981174464)
## Treat onboarding as the bridge between CAC and LTV
quando usuários entram no trial sem intenção de resultado e somem antes de pagar, trate onboarding como a ponte do CAC ao LTV e o ponto de maior alavanca para expandir receita | acompanhe activation cost |
espere cancelamento no dia 1 (o billing reminder do Stripe só o formaliza) | aplique 2 correções:
1. Turn support into UX: trate todo ticket de suporte de onboarding como falha de design, mapeie perguntas recorrentes de setup, converta as respostas em features ou in-flow tooltips (na forma de UI: dica inline em linha reservada) |
  2. Compress TTV obsessively: faça o usuário experimentar a promessa central do produto no menor tempo possível, e se ele configura 5 telas antes de qualquer resultado, você já perdeu
porque: o trabalho do design não acaba no signup, é aí que ele começa a render | [fonte](https://x.com/richardrx/status/2032485654811083005)
## Pick onboarding patterns by awareness × flow complexity
quando você escolhe ou combina padrões de onboarding para um fluxo novo (SaaS, PLG, B2B early stage), escolha o onboarding que remove atrito e entrega valor cedo para os seus usuários |
trate os 9 padrões como mecanismos de moldar comportamento, não componentes de UI | pontue 2 eixos: **awareness level** (low = precisa de guia, high = precisa de velocidade) e **flow complexity** (high = precisa de estrutura) |
build vs. buy é decisão financeira/operacional, não estética: compre (Wistia, PostHog, Sprig) quando velocidade é crítica, o dev está sobrecarregado ou você roda A/B tests, construa quando onboarding é estratégico,
quando precisa de integração estética perfeita ou quando deve evitar dependência de terceiros
os 9 padrões (pattern -> ideal use / tradeoff): 1. Welcome modal (na forma de UI: painel de boas-vindas no lugar, não modal) -> ICP de alta awareness ou produto de baixa complexidade, fácil de construir e de ignorar |
2. Wizard / product tour (na forma de UI: o passo seguinte nasce no lugar, sem tour que cobre a tela) -> B2B e fluxos complexos ou de alto custo de erro (fintech, compliance), tour longo causa tédio e exige manutenção constante |
  3. Contextual tooltips (na forma de UI: dica inline em linha reservada, sem tooltip aberto pelo sistema) -> features avançadas/secundárias, derrubam support tickets mas o usuário pode não ver se o contraste for ruim |
    4. Empty state (favorito de Richard) -> dashboards, listas, áreas dependentes de dados, se bem executado é obrigatório, direciona a 1ª ação e acelera TTV
5. Personalization -> produtos com muitos ICPs e jornadas diferentes, ótimos dados de CRM, mas longo demais mata a conversão do signup | 6. Checklists -> fluxos críticos com pré-requisitos obrigatórios (webhook, KYC), explora o Zeigarnik effect,
  mas lista longa gera aversão: todo item deve levar ao valor, sem tarefa burocrática | 7. Goal-setting -> habit products (finance, productivity, health), usa commitment bias, mas uma meta quebrada pode quebrar o contrato emocional |
  8. Sample data -> venda o sonho de um produto cheio e organizado antes de o usuário inserir algo (distinto de skeleton screens) | 9. Use cases / demos -> produtos que queimam recurso caro (AI tokens) com outputs infinitos,
    mostram o potencial máximo sem forçar criatividade do zero
matriz awareness x complexity: low awareness + high complexity -> tours + checklists + personalization | low awareness + low complexity -> modal + empty state | high awareness + high complexity -> checklist + tooltip + empty state |
high awareness + low complexity -> modal + empty state (depois saia do caminho do usuário); na forma de UI, leia modal como painel de boas-vindas no lugar e tooltip como dica inline | [fonte](https://x.com/richardrx/status/2019019293761941566)
