# Estratégia de produto e disciplina de features (leia quando decidir roadmap, corte de feature, adoção de feature ou escopo de produto)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.

## Feature requests from cancellations don't buy features
Quando pedidos de clientes que cancelam pressionam o roadmap: registre cada pedido com cliente e data e agregue a demanda | priorize por severidade de bug, fit com o ICP e estratégia, nunca pelo último cancelamento |
mande trabalho novo ao parking lot por padrão | ao cobrarem prazo, informe a fila real ("20 requests are ahead of yours"), nunca faça promessa falsa | porque: cancelamento não compra feature;
o ICP está definido e boleto fica num pacote do que deliberadamente não se faz; bug fura a fila | evidência: 3 oficinas cancelaram o RepareCar por falta de emissão de boleto (bank-slip); pedido registrado no Linear com nome e data;
20+ pedidos na mesma fila, o mais antigo desde junho; suporte semi-automatizado: IA faz a triagem, humano responde pergunta nova, ambos abrem tickets no Linear, tarefa diária do Claude prioriza | [fonte](https://x.com/richardrx/status/2086931878251057479)
## Building is the comfort zone; distribution is the game
Quando o roadmap cresce e a distribuição segue sem teste: antes de cada item de roadmap da fase de sobrevivência, pergunte quantos meses de runway a feature custa | pergunte se a feature facilita a venda ou só adia a venda |
se a resposta honesta for "it's the comfortable thing to build", gaste o tempo no trabalho que dói: vender | porque: fundador constrói porque vender dói; na fase de sobrevivência faz os dois trabalhos,
quase sempre escolhe construir (zona de conforto) e finge que a próxima feature facilitará a venda | evidência: Richard gastou 90% do tempo aperfeiçoando um produto de delivery um ano antes do iFood existir, e ele morreu bonito;
Humane levantou ~US$240M com fundadores ex-Apple e hardware lindo, as devoluções superaram as vendas até o verão de 2024 e a HP levou os ativos por US$116M | [fonte](https://x.com/richardrx/status/2079575881115226453)
## 94% of features are filler - Pendo's data and what to do about it
Quando auditar roadmap inchado ou justificar corte de features: classifique cada feature por correlação de uso (A, B ou C, abaixo) | encolha o produto com base em uso e/ou geração de caixa |
porque: feature sem uso causa baixa ativação, churn, superfície de ataque maior e custo de sustentação e complexidade maiores; algumas features vendem sem uso, mas isso não explica a lacuna |
evidência: Pendo analisou apps de ~2,500 companies; o produto médio chega a ~6% de adoção de features e o top-10% chega a só 15.6%; ~94% das features são raramente ou nunca usadas (84.4% até no decil superior) |
[fonte](https://x.com/richardrx/status/2078079228717764886)
A. Core: os 6% que carregam o produto (15% se você está no top-10%) | B. Strategic: contribui para vendas | C. Discard
## PMF is step 8 in a 10-step sequence - founders start there too early
Quando o fundador diz que "want PMF" sem a base: rode a sequência abaixo em ordem | exija evidência em cada portão: ICP e dor verificados, nicho/TAM viável, validação paga da tese, só então PMF |
escale só depois de medir e corrigir os vazamentos de acquisition, activation e retention | porque: o fundador começa pelo passo 8 cedo demais, sem a base dos passos 1 a 7 | [fonte](https://x.com/richardrx/status/2075192130184630688)
1. Defina o ICP: ele existe de verdade ou é quem você queria que fosse? | 2. Levante dores e desejos do ICP: são reais? verificados onde, com quantos? | 3. Entenda o nível de awareness: conhece a dor? a solução? a sua? |
  4. Fatie niche/sub-niche: quais as particularidades, eles se excluem?
5. Dimensione o TAM do nicho e do sub: há mercado suficiente, e sobra o bastante depois de nichar? | 6. Decida ativamente quem a solução atende: dá para se destacar ali? | 7. Valide a tese: a dor do ICP resolvida de um jeito que paga; eles estão pagando?
8. Alcance o PMF: o produto gruda? os usuários recomendam sem pedir? o negócio se sustenta sem você empurrar? | 9. Corrija ineficiências em acquisition, activation, retention: sempre vazam; medido onde? | 10. Scale
## Feature creep ("fiturite") is a business cost, not just a UX one
Quando o produto cresce em features sem ritual de subtração: faça a poda do produto com 4 perguntas: quem são os usuários mais estratégicos? o que eles usam? o que não é usado e posso abstrair? o que se alinha à visão? |
trate a poda como linha de custo: a grama cresce sozinha, você tem de cortar | corte features de baixo uso que atendem subnichos de baixo pagamento ou alto churn; sirva melhor quem paga mais e fica mais |
porque: todo pedido de usuário não atendido virado feature acaba tornando o produto difícil de operar: curva de aprendizado mais íngreme e experiência pior por sobrecarga cognitiva e choice paradox;
custa ao negócio: mais gasto de dev em features para poucos usuários, mais manutenção e times inteiros para áreas pouco necessárias | evidência: o problema do carro do Homer Simpson | [fonte](https://x.com/richardrx/status/1985329704312709254) |
[fonte](https://x.com/richardrx/status/2074118439321350163)
## Maturing the product means doing the same thing better, not adding power-user features
Quando o produto fica mais denso e a conversão cai: pare de adicionar profundidade por padrão | amadureça primeiro: fluxos mais suaves, correção de bugs, direção de atenção | se o produto sobe de mercado de propósito, recalcule TAM/SAM e preço;
depois alinhe ICP, copy, visual e cuidado de detalhe a esse mercado menor e de maior valor | porque: fundador técnico densifica o produto para heavy users e ele vira cockpit de Boeing 747 (caro, complexo, difícil para o usuário médio);
amadurecer é fazer melhor o que o produto já faz; produto para power users tem topo de funil menor, então precisa cobrar mais; você mudou de mercado (TAM/SAM mudou) e o preço precisa acompanhar; sem ajustar o ICP, o fundador lê "product is bad" |
evidência: os cinco caminhos para $100M de Christoph Janz vão do elephant (poucos clientes pagando muito) ao fly (milhões pagando pouco), e os cinco funcionam; o problema é virar elephant sem notar e seguir cobrando preço de mouse |
[fonte](https://x.com/richardrx/status/2072718071060447691)
Copy: mais executiva, menos de ferramenta | Visual: mostre o resultado, menos os internos do produto | Cuidado de detalhe: ICP que paga alto tolera menos design AI-slop
## Run every feature through a two-layer "Swiss Knife filter" before building
Quando um item de roadmap atrai e ninguém aplicou filtro antes de se comprometer a construir: nunca pergunte "is this good?"; pergunte se a feature merece o custo permanente que impõe ao produto |
porque: feature entregue fica para sempre e cobra aluguel para sempre | [fonte](https://x.com/richardrx/status/2059236567533650119)
Camada 1, merece existir? Passe nos 4; reprovou em 1, mate a feature sem culpa: 1. Cognitive load: mais superfície = mais a aprender + tempo de decisão pela Hick's law | 2. ICP specificity: um CRM para clínicas de estética facial cobra 5x um genérico |
3. Operational cost: manter/suportar/documentar, não construir | 4. Reinforces the core claim
Camada 2, construir agora? Pontue 2 eixos: easily rejectable (há um "no" claro?) e easily implementable (custo da versão de validação, não da versão dos sonhos) | construa primeiro as no-brainers
Ranqueie os sobreviventes por (New Users + New Revenue + Impact Level) / Effort
## Feature adoption is a design problem, not a communication problem
Quando 3 semanas após o lançamento só ~9% dos usuários ativos abriram a feature e ~4% a usaram 2 vezes, apesar de changelog, e-mail e badges "new": pare de tratar adoção como anúncio |
use empty states direcionais que exponham a feature onde o usuário precisa | use onboarding disparado pelo comportamento que sinaliza a necessidade (usuário de CRM chega à página de vendas -> apresente a IA que quebra objeções) |
meça uma feature adoption rate que mede hábito/frequência adequada, não cliques | mande para revisão toda feature abaixo de um limiar de adoção | porque: lançar a feature não a faz ser descoberta;
usuários seguem o caminho habitual e não veem o que não procuram; 2 assassinos: inattentional blindness e status-quo bias (o custo de reaprender supera o benefício percebido, mesmo quando o jeito novo é melhor) |
[fonte](https://x.com/richardrx/status/2057162392048476345)
## Compute your Swiss Knife Index to expose feature creep
Quando o roadmap virou lista de desejos dos usuários e toda feature nova parece progresso (sobretudo com a IA barateando a construção): calcule Swiss Knife Index (SKI) = (features used by >40% of active users in a 30-day window) ÷ (total features) |
sinalize SKI abaixo de 0.3: você tem um Swiss army knife desajeitado | audite todo trimestre com dados reais de uso, não com opinião do time | esconda, não apague: mova features raramente usadas para configurações avançadas (alcançáveis para os 3%,
sumidas para os 97%) | barre toda feature nova com "which existing feature do I kill to make cognitive room?" | teste de tornassol: qual feature você mostraria primeiro com 30 segundos para vender? mantenha o resto invisível até ser preciso |
porque: o valor do produto se mede por features realmente usadas, não por features entregues; produto inchado é caro de sustentar e difícil de vender, não é rico | evidência: curva do SKI: a utilidade percebida sobe e depois cai após o ponto ótimo enquanto a
complexidade segue subindo | [fonte](https://x.com/richardrx/status/2057124008445796659)
## Design the attention hierarchy to direct behavior, not just organize info
Quando "My interface looks good, but people don't use the main features" e a feature-chave está enterrada atrás de 3 cliques que o usuário nunca fará: planeje a hierarquia para influenciar comportamento: torne a feature que gera valor e retém a coisa mais
proeminente | nunca só arrume a informação com capricho | porque: produto que organiza entrega acesso, produto que direciona entrega ativação, e a hierarquia visual decide qual dos dois o usuário recebe;
ela decide o que o usuário vê primeiro, acha com esforço ou nunca descobre; sem intenção, o produto se sabota: usuários usam o mais saliente, que raramente é o que retém | evidência: demo tipográfica (headline enorme "YOU WILL READ THIS FIRST") prova que o
olho segue peso visual, não ordem de leitura | [fonte](https://x.com/richardrx/status/2039399756452057159)
## Ground feature discipline in the academic feature-fatigue research
Quando precisar da evidência para cortar features ou separar apelo pré-compra de utilidade pós-compra: aplique o SKI como critério de decisão fundamentado em feature fatigue; ver **Compute your Swiss Knife Index to expose feature creep** e
**Past the optimal feature count, a technically bigger product becomes functionally worse** em `references/rcd-estrategia.md` | porque: acima de um limiar de carga cognitiva a avaliação subjetiva do produto não fica neutra, cai em frustração,
confusão e abandono de tarefa, e atinge CAC e LTV direto; mais features ajudam a comparação pré-compra via distinction bias, mas atrapalham a decisão via analysis paralysis (mais opções = decisões mais longas e mais não-decisões,
e sem decisão não há conversão); cada feature extra aumenta a curva de aprendizado (perda mensurável de produtividade em B2B); quando o valor demora, usuários dão churn em silêncio antes do fim do trial, culpando a si mesmos, não o produto |
evidência: Thompson, Hamilton & Rust (2005), "Feature Fatigue," JMR 42(4); distinction bias (Hsee & Zhang 2004); analysis paralysis (Iyengar & Lepper 2000) | [fonte](https://x.com/richardrx/status/2034248739557159293)
## Past the optimal feature count, a technically bigger product becomes functionally worse
Quando ouvir "my interface looks good, but people don't use the main features", sinal de que passou do ponto ótimo: leia a curva do SKI: a utilidade atinge o pico (~10 features no exemplo) e depois cai enquanto a complexidade segue subindo |
reduza a carga cognitiva para o resto voltar a ficar visível; mais visibilidade não é a correção | sinalize toda feature usada por menos de 10% da base ativa; ela justifica a existência ou sai |
nunca assuma um número universal ideal de features; ache o ideal só para seu ICP, contexto e dispositivo | porque: contagem de features e utilidade percebida se relacionam de forma não linear;
existe um ponto ótimo e depois dele cada feature adicionada reduz a utilidade percebida e eleva o custo de sustentação e a curva de aprendizado | evidência: gráfico do SKI: a curva verde de utilidade percebida tem pico no ponto ótimo (10.3 features, 97);
a curva vermelha de complexidade sobe de forma monótona e ultrapassa a utilidade na "decline zone" | [fonte](https://x.com/richardrx/status/2033880553607364684)
## Focus on your core; trying to be "all-in-one" dilutes your value proposition
Quando o produto é tentado a "embrace the world" e virar ferramenta faz-tudo, abandonando o ICP específico que o tornou amado: lembre quem é seu ICP | construa para o ICP, mesmo à custa de apelo amplo | foque no core sem trégua |
porque: perseguir TAM maior ficando genérico destrói a retenção de heavy users e não converte novos usuários; o mesmo erro de roadmap ocorre em carros e em software; quando UI/UX tenta cobrir tudo, a proposta de valor se dilui |
evidência: a Porsche perseguiu o TAM da China com EVs genéricos e abandonou o ICP (máquinas viscerais flat-six); perdeu ~€3.9B revertendo o roadmap; o lucro operacional caiu de €4,000M (2022) para €40M (9M 2025), margem 18% -> 0.2%;
números da Porsche vêm do post citado, trate como ilustrativos | [fonte](https://x.com/richardrx/status/2031722047080960265)
