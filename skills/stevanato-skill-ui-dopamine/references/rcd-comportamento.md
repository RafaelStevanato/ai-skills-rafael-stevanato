# Ciência comportamental e persuasão RCD (leia quando decidir default, prova, hierarquia visual, carga cognitiva ou pós-compromisso)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
## You can't un-hear your own product
nunca confunda usuário confuso com usuário burro; quando achar o onboarding desnecessário porque "o produto é simples", ou uma pergunta que o suporte responde toda semana parecer já respondida na tela, colete feedback contínuo de quem nunca viu o produto,
nunca guie essas pessoas nem nomeie as coisas por elas, e observe o comportamento
Use suporte/CX como coletor de insight e tabule cada problema por %, impacto, insight | use Clarity/PostHog para heatmaps e session replays | faça entrevistas amostrais de usuário e benchmarking de concorrentes
porque: curse of knowledge: o conhecimento do produto reescreve a percepção de forma permanente, e o óbvio vira "tap-tap-tap" para quem usa pela primeira vez | evidência: estudo tapping-vs-listening: quem bate (tappers) ouve a música inteira na cabeça,
quem ouve (listeners) só recebe as batidas; listeners acertaram 3 de 120 músicas (2.5%), bem abaixo da expectativa dos tappers | [fonte](https://x.com/richardrx/status/2062509937037590997)
## Set the default - it's the most underrated lever in conversion
em toda escolha do usuário (tier de preço, cadência de cobrança, número de seats, notificações, checkout), defina o default antes de gastar horas reescrevendo CTAs | porque: status-quo bias + redução de carga cognitiva: a opção pré-selecionada captura a
esmagadora maioria das escolhas, o cérebro preguiçoso toma o caminho mais fácil | evidência: estudo de doadores de órgãos (Science, 2003): países opt-out registram ~6× mais doadores que opt-in; Alemanha (opt-in) ~12% vs Áustria (opt-out) ~100%;
cultura e religião não explicam, é uma caixa pré-marcada; opt-in baixo (Dinamarca 4.25%, Alemanha 12%, Reino Unido 17.17%, Países Baixos 27.5%) vs opt-out ~100% (Áustria, França, Hungria, Portugal);
Richard elevou o ticket médio em 60% e viu até 4× LTV aplicando isso à aquisição de planos | [fonte](https://x.com/richardrx/status/2057872036718899256)
Pré-selecione o tier médio que você quer vender (o default leva 60 a 80% das escolhas) | default de cobrança em anual (eleva o MRR contratado sem mudar o preço) | comece o seletor de seats na contagem típica do seu ICP (anchoring)
Faça reverse trial: premium é o default, free é o opt-out, o usuário precisa abrir mão ativamente do que tem | mantenha defaults eticamente defensáveis (truque de checkbox vira churn e reclamação) | prefira smart defaults a copy |
defina o default do que é trivial para você: o usuário não gasta energia decidindo isso
## Reinforce the decision the user just made
logo após cadastro, compra ou qualquer compromisso relevante em que arrependimento ou dúvida possam surgir, alimente deliberadamente a necessidade de validação: envie e-mail de boas-vindas forte com próximos passos claros e faça o novo usuário se sentir
acolhido e validado pela escolha (analogia: alguém entra num grupo de apaixonados por carro elétrico logo após comprar o carro) | porque: choice-supportive bias: após o compromisso, pessoas buscam ativamente informação que sustente a escolha |
[fonte](https://x.com/richardrx/status/2049392897598849333)
## Architect for what users fear losing, not just what they gain
em trials, fluxos de retenção/renovação e offboarding onde o usuário acumula dados, histórico ou workflows, projete em torno do que ele teme perder | porque: loss aversion + sunk cost: o que o usuário teme perder cimenta conversão e retenção mais que features
(ganhos); abandonar um ecossistema construído dói mais que pagar assinatura | evidência: sunk cost mantém muitos usuários em certos LLMs: medo de perder memória/histórico, mesmo podendo exportar com copiar/colar;
exemplo de pista com enquadramento de perda: "Only 2 rooms left" numa listagem de hotel | [fonte](https://x.com/richardrx/status/2028471666297217460)
Converta com risco zero: deixe o usuário importar dados reais do concorrente em shadow mode e testar sem medo | retenha: faça o usuário construir workflows e acumular histórico desde o dia 1 (na renovação ele pesa a dor de reconstruir do zero,
não a mensalidade) | no offboarding, não adicione fricção: torne o cancelamento fácil e a perda tangível (ex.: "You'll instantly lose 41 active automations and 6 months of data")
## Use precise numbers, not round ones, to signal truth
em toda afirmação, estatística ou número de prova social (landing pages, anúncios, resultados, depoimentos), escreva o número preciso: "526 houses," não "over 500" | porque: precise-number effect: números redondos sinalizam marketing,
números específicos sinalizam realidade, e a confiança sobe | evidência: Schindler & Yalch (2006), 199 participantes, desodorante fictício: alegações de "47%" ou "53%" mais duradouro foram julgadas ~10% mais precisas que a alegação arredondada "50%",
mudando só a precisão; outdoor real: "LAST YEAR WE SOLD 526 HOMES. YOUR COUSIN SOLD 2. LIST RESPONSIBLY." | [fonte](https://x.com/richardrx/status/2024141244717281514)
## Guide the eye - don't give every option equal weight
quando houver 3 planos, dois botões de mesmo peso ou qualquer interface "democrática" onde tudo parece igual (erro comum de fundador e padrão de UI gerada por IA), torne a opção que gera valor visualmente dominante e reduza a ênfase do resto (ex.: "Cancel" em
estilo ghost ao lado de um primário forte e colorido) | destaque a solução de maior valor quando você conhece as dores e desejos do ICP: trate isso como dever | espere que decisões lentas se acumulem numa percepção de "difícil de usar" que vira churn |
guiar o usuário é respeito, não manipulação | porque: Von Restorff effect: o cérebro usa contraste para decidir rápido; opções com o mesmo peso visual criam fricção mental, o tempo de decisão sobe e a conversão cai |
evidência: diálogo de confirmação ruim = os dois botões com o mesmo peso de verde; bom = "Cancel" em ghost-text ao lado de um "Delete now" vermelho sólido | [fonte](https://x.com/richardrx/status/2014317885494059106)
## Cut cognitive load - every choice you remove can lift conversion
em checkout, signup e telas de assinatura, onde o usuário decide ou digita sob dúvida, reduza a interface à decisão essencial (produto complexo não pede interface complexa) | quando não puder cortar opções,
quebre o fluxo em etapas menores (ex.: checkout de 4 passos) | espere a falha invisível: usuários fecham a aba ("silent churn") sem reclamar nem abrir ticket, e o seu CAC foi desperdiçado | faça dogfooding do seu onboarding como se fosse um estranho |
porque: cada campo, escolha ou bloco de texto complexo gasta energia mental e dispara analysis paralysis | evidência: remover 1 campo de checkout elevou a conversão em 10%; Richard viu telas de assinatura retrabalhadas elevarem o LTV em 200% só simplificando a
decisão; checkout mobile rotulado "Analysis paralysis": opções de pagamento divididas em etapas menores, conselho de quebrar escolhas em ~4 passos | [fonte](https://x.com/richardrx/status/2013597792447394034)
