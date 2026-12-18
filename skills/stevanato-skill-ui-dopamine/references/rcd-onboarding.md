# Onboarding e activation RCD (leia quando projetar primeiro uso, trial, empty state, checklist, tour ou ativação)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
Forma de UI: o `SKILL.md` vence (sem pop-up aberto pelo sistema; progresso e escassez só reais). Ver a 1ª armadilha de `references/rcd.md`.
## Map the whole journey to value - then fix the biggest drop, not the first step
quando activation está baixa e você não vê onde vaza, procure o vazamento no meio da jornada (esforço alto, sem prova de valor), não no topo do funil | defina "value" como o 1º momento em que o usuário recebe o resultado prometido, mensurável em dados |
liste no papel todo passo do signup ao value (screen, click, wait, field) e espere mais passos do que lembra | meça o drop por passo e corrija a queda mais íngreme primeiro | diagnostique a causa: friction (corte), confusion (direcione atenção),
ordering (entregue valor antes de pedir esforço) | construa o caminho mais curto ao primeiro resultado, não o produto mais completo | porque: o mapa na cabeça sempre parece mais curto que o real, e cada passo antes do resultado é chance de abandono |
[fonte](https://x.com/richardrx/status/2074814716824731651)
## An onboarding video welcomes - it doesn't teach
escreva boas-vindas, nunca manual | construa conexão, mostre o produto de relance, aponte onde o valor chega mais rápido | mire cortar TTV (time-to-value), support tickets e a sensação de perdido, nunca educar |
defina a duração pela urgência do seu ICP (quem tem pressa vs. quem gosta de montar Lego) | dispense ator e cenário sofisticado | estrutura do welcome modal (na forma de UI: painel de boas-vindas fixo no lugar, fantasma até o vídeo chegar,
nunca modal aberto pelo sistema): "Your account was created!", miniatura do vídeo embutida, 1 CTA "Next" | porque: ninguém lê manual (nem o do carro nem o do iPhone) | evidência: Richard gravou o seu no Screen Studio e superou vídeos de muitos produtos grandes
| [fonte](https://x.com/richardrx/status/2067987722954735812)
## Rising MRR with rising churn means you lost them on day one
quando o churn sobe e você quer culpar o produto ou somar features, leia MRR subindo com churn subindo como perda no dia 1 (dashboard vazio morto), não como falta de feature | meça **TTV** (time-to-value) e reduza obsessivamente |
classifique CAC, LTV e activation como métricas de *produto*, não de marketing | nunca compre mais aquisição com retenção fraca | porque: enche o balde furado mais rápido | [fonte](https://x.com/richardrx/status/2067591574138052804)
## Put friction in the right place, not zero friction everywhere
quando você corta cliques e campos por reflexo, ou seu time humano de vendas faz qualificação que o produto deveria fazer, nunca trate "Less friction" como lei universal | remova atrito em trial signup e checkout, onde mata aquisição |
adicione atrito calibrado só em 3 pontos:
1. trial com cartão upfront (filtra intenção comercial) | 2. onboarding obrigatório antes do dashboard (vira power-users mais rápido) | 3. formulário de demo enterprise com 6-8 campos (role, team size, current tool, budget, timeline),
  que baixa o volume de leads e sobe o close rate
porque: effort justification (Aronson & Mills, 1959), mesma raiz dos endowment e IKEA effects | evidência: ChartMogul 2026: opt-in trial (no card) converte 8.9%, opt-out (with card) converte 31.4% | Superhuman exige call humana de 30 min antes do acesso |
[fonte](https://x.com/richardrx/status/2057436163841941980)
## Never ship a blank dashboard
quando o usuário novo cai pós-signup numa tela sem dados e sem direção, trate o dashboard vazio como o principal ponto de perda do trial (cada segundo decidindo é um passo para sair) | aplique 4 correções:
1. empty state com dica de próxima ação e CTA direto ao valor | 2. dados de exemplo (seed sample data) para o usuário ver o destino antes de começar | 3. uma única ação clara ("Import your first spreadsheet"), nunca oito, nunca tour de 12 passos |
  4. progresso visível desde o 1º clique, com a barra começando em 20% ou mais, nunca em 0%, para a conclusão parecer já em curso (credite só o que o usuário já fez de fato, como conta criada e e-mail confirmado; nunca valor que ele não conquistou) |
    [fonte](https://x.com/richardrx/status/2054283657934758021)
## Map the journey from session replays, not from your diagram
quando você "sabe" o happy path mas não sabe que % dos usuários o executa, desconfie do mapa do fundador: o fundador constrói 12 passos top-down (o que o produto quer), o usuário roda 4 bottom-up (o problema pelo qual abriu a aba),
e o churn evitável do early-stage mora nessa diferença | rode 3 passos, sem Figma:
1. escreva no papel sua versão da jornada, em passos numerados | 2. abra 5 session recordings reais dos primeiros 7 dias e anote o que cada usuário faz, em ordem, com tempos, incluindo o que tenta e abandona | 3. coloque as duas listas lado a lado
leia o relatório nas diferenças e trate cada divergência como hipótese a confirmar ou matar | porque: a jornada do usuário é o que aparece no replay, o que está no Figma e no Excalidraw é hipótese | [fonte](https://x.com/richardrx/status/2052711138572263474)
## Add declarative friction, cut administrative friction
ao auditar passos de onboarding e decidir o que cortar ou expandir, classifique cada atrito ("Good onboarding is short onboarding" é incompleto): Administrative (coleta dado que o sistema usa depois, não dá nada ao usuário) |
Declarative (força o usuário a declarar o que veio fazer, custa um instante, compra commitment, customização e direção da jornada) | corte o passo que só coleta dados | expanda o passo que faz o usuário declarar intenção |
peça uma declaração ("what do you sell, what's your long-term goal?") e ramifique a jornada (recomendações, tutoriais, próximas ações) a partir da resposta | porque: micro-commitment antes de o usuário tocar o produto |
evidência: plataforma de pagamentos brasileira cortou time-from-signup-to-first-sale de 24.2 para 2.5 dias adicionando um passo de intenção de ~30 segundos (entre signup e produto), sem remover passos |
[fonte](https://x.com/richardrx/status/2052350703541039324)
## Make onboarding active, not passive
quando seu onboarding abre com "Welcome, here's the documentation", bana onboarding passivo (tooltips, guided tour, docs: learn if you want) como caminho principal | desenhe uma sequência em que cada ação entrega valor e esse valor dispara a próxima |
assuma que você conhece o caminho mais curto ao valor melhor que o usuário: desenhe, tire o atrito, faça o usuário chegar | nunca pergunte "what's the minimum the user must do?", pergunte
"what's the smallest action that delivers the most value in the least time?" | porque: entender fazendo vence entender lendo | evidência: Slack joga você num canal e faz enviar uma mensagem primeiro, você usa o produto antes de qualquer tutorial |
[fonte](https://x.com/richardrx/status/2046959126245249288)
## Deliver the promised result before teaching mechanics
quando seu onboarding é checklist de mecânicas de setup e não caminho ao resultado, entregue o resultado prometido no hero da landing page e nunca ensine mecânica primeiro ("create a project -> add a member -> configure integrations"),
porque valor primeiro converte | abra com o resultado: "In 2 minutes you'll see your first report -> let's start with the data you already have -> done, that's the insight competitors pay consultants for" |
credite o esforço já gasto: "You've done the hard part, just 3 steps left" | mantenha loops pequenos, pessoas só fecham loops que parecem fecháveis | pré-selecione o plano certo com os dados já coletados em vez de perguntar, depois ofereça o upsell |
porque: Progress effect (crédito do esforço) e Zeigarnik effect (loops pequenos) | [fonte](https://x.com/richardrx/status/2044785090832543998)
## Qualify by behavior, not by a long signup form
quando você pesa um formulário de 8 campos contra email + password, qualifique por comportamento: padrão = formulário mínimo, qualifique depois, dentro do produto | o argumento "more qualified leads" costuma perder |
decida o atrito por contexto ("it depends"): ver **Put friction in the right place, not zero friction everywhere** em `references/rcd-onboarding.md` | evidência: mesmo produto, dois fundadores: formulário de 8 campos (name, email, company, role, phone,
segment, team size, how-did-you-hear) -> 12% signup rate, só email + password -> 34% | step de onboarding anotado da DevNoodles: pergunta de ICP/intent marcada "Zeigarnik effect" (step progress dots) e seletor B2C/B2B marcado "Default effect" (card B2C
pré-marcado com badge "Mais comum") | [fonte](https://x.com/richardrx/status/2042558822825239030)
## Cut time-to-value by reorder and removal, not feature changes
quando seu activation flow é lento e você supõe que o produto é o gargalo, trate TTV alto como problema de forma e ordem, quase nunca de complexidade do produto | cada dia até o 1º resultado soma risco de abandono, e abandono = churn |
rode 3 ciclos de iteração sem mudar o produto:
1. reduza carga cognitiva: agrupe e padronize o que o usuário preenche | 2. trabalhe com legal/compliance e tire tudo que é exigido por hábito e não por necessidade real | 3. inverta a sequência para o usuário sentir valor antes de enfrentar o passo mais
  pesado
evidência: grande plataforma de pagamentos brasileira: 24 days -> 2.5 days até a 1ª venda (89.7% reduction), sem mudar o produto e sem cortar passos obrigatórios de compliance | TTV por mês: Jan 24.2d -> Feb 19.6d -> Mar 16.8d -> Apr 9.3d -> May 2.5d,
ao lado de contas criadas, aprovadas e novos sellers por mês | [fonte](https://x.com/richardrx/status/2037583944283996418)
## Calibrate the first step to the user's real willingness
quando seu 1º passo junta setup, data import, team invites e project creation, ou exige ação do tamanho de uma campanha, julgue a 1ª tarefa pelo esforço percebido | bana 1º passo que pede demais,
porque imaginar o custo paralisa o usuário (activation-barrier effect) | aplique 2 vieses:
1. Started-progress effect: mostre o que o usuário já fez antes do que falta (cartão fidelidade com o 1º carimbo preenchido vence cartão de 9 carimbos em branco; o carimbo tem de corresponder a um passo real) |
  2. Small-steps effect: "Create one story today" tem custo percebido radicalmente menor que "post 5×/week", mesmo com a tarefa idêntica
sequencie o esforço para o usuário atingir o 1º valor antes de notar quanto investiu | evidência: Instagram A/B test pôs "Create 5 new public reels" como 1ª tarefa (checklist semanal em "0% completed", item do topo "Create 5 new public reels (0/5)"),
paralisante para quem mal posta toda semana | [fonte](https://x.com/richardrx/status/2036461688505909250)
