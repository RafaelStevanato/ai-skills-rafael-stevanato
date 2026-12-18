# Filosofia e processo do RCD (leia quando decidir onde investir design, justificar design como alavanca de receita, auditar vazamentos ou desenhar dashboard)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
## The 9 principles of Revenue Centric Design (RCD)
Ao projetar produto que precisa converter, reter e expandir e que exige checklist north-star, aplique as 9 regras da espinha em `references/rcd.md` | contexto: Richard criou o framework RCD depois das 10 leis de Dieter Rams (forma/função) e da Calm Technology
de Amber Case (atenção/contexto) | porque: nenhum dos dois ensina a pensar em receita | [fonte](https://x.com/richardrx/status/2051672248348479691)
## Design's leverage isn't constant - it changes with the product stage
Ao decidir onde pôr esforço de design no estágio atual, case a disciplina com o estágio e olhe design por último quando o produto está morrendo | siga a ordem Shorten -> Activate -> Convert -> Expand -> Systematize |
porque: o retorno do design é quase zero no MVP e cresce até decisivo em escala; conhecer o estágio mostra se design move caixa ou é vaidade | [fonte](https://x.com/richardrx/status/2066476811177877962)
MVP: encurte o caminho até o valor e diga não a features "obvious" | Survival: corrija onboarding/activation, porque a primeira semana vale mais que o roadmap inteiro e compra runway |
Traction: corrija conversão, afie a LP e ajuste onboarding conforme os canais saturam
PMF: adicione profundidade, desenhe o segundo "aha", o caminho de upgrade e a expansão para a retenção estabilizar mais alto | Scale: faça do design um sistema, monte design system para 3-4 times entregarem sem você
## Design owns the flow, not the final coat of paint
Quando design é escopado como "make it pretty before launch" e product/eng/requirements donos do fluxo (comum em grandes orgs ou times liderados por eng), puxe design para a frente e assuma o fluxo | mostre o argumento com 2 versões do mesmo app lado a lado |
porque: ordem da informação, momento do pedido de cartão, o que aparece nos momentos de dúvida e o primeiro momento de valor sentido decidem converter ou churn, e product, eng e requirements definem e codam isso muito antes de o produto "finished" chegar ao
design | evidência: Richard built the same app twice (requirements-led vs UX-led); o lado a lado lhe rendeu a liderança do projeto | [fonte](https://x.com/richardrx/status/2064327349894553855)
## Find the leaks before you rebuild the bucket
Quando conversão ou retenção cai e o reflexo do time é redesign completo (blank-page urge), conserte os vazamentos em vez de redesenhar do zero (fração do esforço para a maior parte do ganho) | rode análise heurística |
porque: produtos raramente morrem de um erro dramático, sangram por micro-disappointments acumuladas ao longo da jornada | [fonte](https://x.com/richardrx/status/2062621019978760424)
Percorra o produto área por área, da landing à activation | marque cada ponto como OK ou not-OK e tire screenshot de toda falha
Gradue a severidade em 4 níveis, de aesthetic (feio mas inofensivo) a critical (usuário trava, conversão morre) | entregue um mapa de buracos e sele os vazamentos
Legenda do gráfico de jornada: score cumulativo descendo | pontos verdes = wins | pontos vermelhos pequenos = micro-disappointments acumulando
## Refactor to solve a real problem, not to repaint the wall
Ao sentir coceira de refazer uma tela no meio do projeto, separe "this resolves a known pain" de "this just looks nicer" | libere a mudança só se ela atacar dor real e validada; até o uso provar, "you're just selling the visual" |
refatore só depois do feedback de usuários e para corrigir um problema | porque: designers entram em loop ("it's great -> could be better -> better -> repeat") e refatoram UI como código;
repintar porque a cor antiga enjoou é vaidade que queima uma semana em pixel-perfect que ninguém pediu | evidência: o exemplo de Richard passou no gate porque atacava uma dor antiga do setor: clientes sem confiar no orçamento da oficina;
RepareCar quote builder: peças pré-carregadas com foto, código e custo, resumo financeiro ao vivo (labor + parts -> total) | [fonte](https://x.com/richardrx/status/2062554393447141438)
## Mine the tactical layer - it's the most under-explored
Quando a UI do seu SaaS parece a de todo concorrente e você acha polimento "too obvious", invista o cuidado básico que a maioria pula | use estética distintiva para diferenciação e branding, mesmo em commodity (exemplo: Resend vestindo seu ICP) |
corte custo aqui também | porque: product design tem 3 drivers de alavancagem (Tactical -> Organizational -> Strategic) e o Strategic tem o maior upside assimétrico, mas todos terceirizaram estética ao mesmo UI kit gerado por IA,
então a camada tática (estética + função) é a menos explorada: menor alavancagem na teoria, maior retorno na prática, porque ninguém olha | evidência: garrafas quadradas da Johnnie Walker cortaram quebra e frete;
a caixa menor do iPhone coube mais unidades por container (ambos vão direto para margem); o primeiro EV da Ferrari (Luce, Jony Ive-led) teve a pior recepção de marca da história recente: ~8% stock drop, bilhões de valor de mercado apagados em 48 horas,
zombaria comparando a um Honda Accord e a um luxury toaster, revolta quase toda visual | [fonte](https://x.com/richardrx/status/2059997257156399233)
## Leave the over-used parts alone; improve around them
Ao ser tentado a reformar um produto que funciona e tem boa adoção, pergunte "Which part is so used that touching it would feel hostile?", congele essa parte e melhore em volta | porque: partes muito usadas formam um "cognitive map" (usuários memorizaram onde
tudo está e qual gesto faz o quê), e o mapa é parte do produto; redesign agressivo cobra custo de reaprendizado e sinaliza que você acha que sabe mais; causa: status-quo bias (as pessoas mantêm o estado atual quando o ganho parece menor que o esforço de
reaprender) | evidência: Snapchat's Feb 2018 redesign (separar amigos de conteúdo de marca/criador) gerou petição de 1.2M-signature no Change.org pedindo reversão; Kylie Jenner's "does anyone else not open Snapchat anymore?" precedeu queda forte das ações |
[fonte](https://x.com/richardrx/status/2054180098392178796)
## Don't hire a designer to make software "pretty"
Ao escopar design como cosmético e não como alavanca de conversão, retenção e expansão, aponte design para 3 resultados | porque: estética é subjetiva, não escala e não salva produto de churn alto;
a interface conduz o comportamento do usuário até um KPI e estética às vezes é subproduto; contratar design por aparência é o maior erro financeiro dos founders técnicos | [fonte](https://x.com/richardrx/status/2029226965580804593)
1. Conversion via lower cognitive load: Hick's Law (cada opção extra na tela eleva tempo de decisão e abandono) | remova fricção (Ability no modelo Fogg) para a tarefa-alvo ser o caminho de menor resistência
2. Retention via perceived progress: usuários dão churn quando não veem valor, não quando a UI é feia | progresso de onboarding (contrast + progress effect) dá momentum até o valor, medido como TTV;
  Goal Gradient Effect: fluxo de reserva com título "Just two steps left for your Bahamas trip!" e um único CTA primário
3. Expansion via loss aversion: desenhe planos para o usuário bater limites de valor e então fazer upgrade para evitar perder uma eficiência que acabou de descobrir
## Treat the interface as data, not opinion
Ao decidir como o time raciocina sobre mudanças de design e com o que as reuniões de produto começam, comece de LTV, CAC e activation rate e julgue a entrega pelo MRR do próximo trimestre |
trate onboarding mal desenhado como custo mensal calculável, feature escondida como receita não capturada e cada campo extra de formulário como abandono com endereço específico | trate design como alavanca,
como funil para um growth engineer ou estrutura de custo para um CFO | porque: com churn subindo, um fundador abre analytics (onde usuários travaram, hesitaram, qual tela precedeu o cancelamento) e o outro debate paleta de cores em reunião;
um constrói empresa, o outro constrói portfólio | [fonte](https://x.com/richardrx/status/2038566978760122661)
## Measure changes; don't argue from opinion
Quando o time lança mudanças de UI por "I think this is ugly / too long / annoying" e pula a pergunta "What's the actual impact of this change on the result?", rode processo onde há direção: A/B tests com hipótese clara e KPI |
diga "I measure", não "I think", e confie nos dados, não no ego | porque: times dizem "change the color, swap the CTA, kill the pop-up" e não testam nada; a fé no instinto vence a fé em data science;
product design é experimentação e análise, não chute, e sem testes não há melhoria nem crescimento | evidência: um experimento de pricing page gerou 68% more AOV (average order value), "and it wasn't even the coolest experiment we ran";
before/after de bloco de pricing: mesmo produto, tiers redesenhados, selo "+68% AOV" na variante vencedora | [fonte](https://x.com/richardrx/status/2026605258152038780)
## Better design wins even when the tech is worse
Quando você está convencido de perder injustamente por ter tecnologia superior, pare de tratar design como decoração | audite a experiência sentida de ponta a ponta: fricção de onboarding, clareza de copy, tom de mensagem de erro,
a sensação de que um humano se importou | trate isso como o campo real de competição, não a tecnologia bruta | Richard endossa a nota "dear founder" de @oykun | porque: concorrente com tecnologia pior vence com melhor design: onboarding mais suave,
copy mais clara, features mais fáceis, mensagens de erro humanas, produto que parece cuidado | [fonte](https://x.com/richardrx/status/2036374984206025082)
## Make the dashboard answer "what do I do now?"
Ao construir ou auditar tela rica em dados (dashboards, relatórios, analytics), faça o dashboard responder 1 pergunta: "What do I do now to get more value?" | aplique as 8 regras abaixo | detalhe em `references/rcd-dashboards.md` |
porque: dashboard é a porta de entrada do software, não NASA mission control; gráficos coloridos, contadores com cinco casas decimais e tabelas infinitas sobrecarregam o usuário, que se sente burro e dá churn, e responder a pergunta impulsiona o LTV |
evidência: escada LEGO "Raw data -> Actionable": collection -> preparation -> visualization -> analysis -> storytelling, subindo de -value a +value | [fonte](https://x.com/richardrx/status/2022255404743381289)
1. Define your "who": liste as 3 maiores dores dos usuários e as 3 maiores entregas de valor suas e combine | 2. Treat noise as a cognitive tax: todo pixel que não comunica (bordas grossas, sombras pesadas, preenchimentos coloridos) disputa atenção,
  menos tinta = mais sinal | 3. Show insights, not raw data: ruim "sales Jan-Dec", bom "Revenue up 15% vs last month, likely cause: Twitter", com card expansível (e upsell gratuito de 15 dias para agir nisso)
4. Run the "so what?" test (de *Making Ideas Happen*, Scott Belsky): para cada componente, se um número está vermelho, ponha o botão de correção ao lado | 5. Round everything: remova decimais,
  símbolos de moeda e centavos que o ICP não precisa ("R$10,234.56" -> "10k"), white space reduz ansiedade | 6. Group by business context, não por tipo de gráfico (vendas num bloco, suporte noutro): o olho escaneia Z-within-F,
  use proximidade/semelhança da Gestalt para encurtar o scan
7. Use size + position as hierarchy: "if everything is important, nothing is", dê à North Star metric a maior fonte da tela (errado: um "13" pequeno enterrado na borda direita da linha do meio; certo: "13" grande no topo esquerdo no padrão F) |
  8. Design for humans: celebre quando uma meta é batida, redirecione com bom humor quando algo quebra (exceto erro, perda ou dinheiro: sem graça, `references/copy.md`), reforce comportamento positivo para criar hábito e retenção
## (Earlier draft) The 10 design principles
Ao cruzar a evolução do RCD, trate este item como rascunho anterior do framework canônico, "focused on influencing behavior and generating revenue" | a lista de 9 princípios em `references/rcd.md` o substitui |
mantenha só 3 enquadramentos, o resto se sobrepõe ao RCD | [fonte](https://x.com/richardrx/status/2041117825436106979)
"Everything is an experiment": cada mudança de interface é uma hipótese; sem métrica de sucesso você não sabe o que funciona
"Remember the Swiss Army knife": toda feature adicionada eleva curva de aprendizado, carga cognitiva e custo de manutenção; passado um pico, cada feature reduz a utilidade percebida, então ache seu ideal
"Cancellation begins after signup": CS reativo não corrige churn; use intervenções que antecipem o abandono antes de virar intenção
