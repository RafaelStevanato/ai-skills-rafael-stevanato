# RCD: conversão, retenção e monetização (leia no modo CONVERSÃO: landing page, preço, checkout, onboarding, churn, métrica de produto, posicionamento)
Fonte: Richard (@richardrx), https://x.com/richardrx. 134 princípios destilados com permissão do autor a partir dos posts dele (designer de produto, ex-Volkswagen, PayPal, IBM), via https://github.com/heliocosta-dev/revenue-centric-design. Licença: `LICENSE-RCD`, que acompanha toda cópia ou derivado. Mantenha a atribuição a @richardrx e o link da fonte em todo uso.
Revenue-Centric Design (RCD): sirva o usuário e o negócio em toda decisão de design, nunca só um dos 2. Conversão 1 de 1: ancore página e produto em porquê intransferível (tese clara, dor vivida, identidade própria); recomendação genérica não entra.

## Veto (cláusula 2 da licença; vale para a skill inteira)
- A regra e o comando estão no Veto do `SKILL.md`; a cláusula 2 de `LICENSE-RCD` é a origem: o autor liberou o reuso "on the explicit condition that it never be used for gambling, betting, or casino work".
- Modo gate: `check_usage_boundary.py [caminho ...]` varre os caminhos e os argumentos de texto; sem argumento, lê só `README*`, `*.md`, `package.json`, `pyproject.toml` e `composer.json` do topo da pasta atual. `.rcd-boundary-ok` vale só na pasta atual. Nunca rode na pasta da skill: o `SKILL.md` e a licença dela disparam a guarda.
- Hook em todo prompt e em toda escrita: `references/hooks.md` (só com aprovação do usuário).

## Fluxo
1. Leia `rcd-log.md` na raiz do projeto, se existir. Nunca repita jogada que falhou nem jogada que ainda aguarda resultado.
2. Abra só o tema que a pergunta pede (tabela Temas) e, dentro dele, leia só os princípios cujo título casa com a pergunta. Em auditoria completa de landing page, rode os 10 passos de `references/rcd-diagnostico-lp.md` e abra, 1 por vez, só o arquivo do passo que falhou.
3. Número só por script, nunca por estimativa (`--help` lista as flags): `python3 S/scripts/revenue_math.py sample-size --baseline 0.03 --mde 0.20` (n mínimo por variante de teste A/B) | `python3 S/scripts/revenue_math.py churn-ltv --arpu 120 --churn 0.25 --new-churn 0.20 --users 1000` (churn -> LTV e o caixa de cortar N pontos de churn) | `python3 S/scripts/revenue_math.py cac --spend 50000 --leads 500 --closes 10` (CAC por negócio fechado, não por lead). Conta de 1 operação (visitantes x taxa) vale à mão, marcada `(conta simples)`.
4. Recomendação só fica pronta quando (a) nomeia o mecanismo (decoy effect, Zeigarnik, GBB, loss aversion, nível de awareness de Schwartz), (b) cita o princípio pelo título exato e (c) traz a evidência ou o link da fonte dele.
5. Auditoria (página, preço, onboarding, cancelamento) sai no molde de `references/rcd-auditoria.md`.
6. Anexe o que prescreveu ao `rcd-log.md` na raiz do projeto (crie no 1º uso; pule só se o usuário recusar o registro), 1 entrada por jogada prescrita, inclusive decisão de plano e de teste: `## <data> - <assunto>` | `- via: rcd (direct)` ou a skill que conduziu | `- principle: <título exato> (<arquivo do tema>)` | `- move: <o que mudou>` | `- result: pending`, atualizado quando o dado chegar ("+12% upgrades", "no effect"); quando o usuário informar o resultado de uma entrada `result: pending`, troque o valor dessa entrada. O campo `via:` é telemetria de gatilho: use-o para ver se o RCD conduz com frequência uma execução que outra skill deveria conduzir (auditoria completa de página, build de cancelamento).
- RCD dá o princípio e a evidência. Se a sessão tiver skill de execução para CRO, retenção, teste A/B, copy, preço ou onboarding, ela conduz o fluxo e cita o RCD; sem ela, aplique o RCD direto, nunca adie.

## Espinha (9 regras; aplique todas; contexto e fontes em `references/rcd-filosofia.md`)
1. **Neutrality is omission**: interface que não direciona prejudica a conversão.
2. **Who talks to everyone convinces no one**: sem ICP o valor é genérico, e valor genérico retém pior.
3. **Value first, ask later**: a prova chega antes de o usuário questionar a escolha.
4. **Your promise is the size of your proof**: o mercado acredita no que você demonstra, não no que você afirma.
5. **Same competes on price, different on category**: contraste de mecanismo, narrativa ou experiência; sem contraste, sem margem.
6. **Default is the decision you made for the user**: a maioria nunca muda a configuração; o estado inicial define o comportamento da massa.
7. **Retention is built, not requested**: mostre o que o usuário acumulou; perda percebida retém mais que benefício prometido.
8. **Expansion is born of usage**: upsell que interrompe gera resistência; upgrade no momento do limite converte sem atrito.
9. **Price is a filter**: o preço define quem entra, quem fica e quem expande; preço errado atrai o ICP errado.

## Temas (abra só o que a pergunta pede)
| Pergunta sobre | Abra |
|---|---|
| auditoria ou diagnóstico de LP: onde a venda quebra antes do redesign | `references/rcd-diagnostico-lp.md` |
| landing page, hero e copy, CTA, prova social, níveis de awareness, CRO | `references/rcd-conversao.md` |
| checkout, formulário, UX de pagamento, dropdown, atrito de campo | `references/rcd-checkout.md` |
| dashboard, densidade de KPI, carga cognitiva de data viz | `references/rcd-dashboards.md` e o princípio **Make the dashboard answer "what do I do now?"** de `references/rcd-filosofia.md` |
| primeiro uso, estado vazio, momento aha, TTV, ativação, trial como onboarding | `references/rcd-onboarding.md` |
| cancelamento, retenção, dívida de expectativa, NRR, jobs-to-be-done, carga de suporte | `references/rcd-retencao.md` |
| tabela de preço, decoy e ancoragem, GBB, trial com cartão, caminho de upgrade | `references/rcd-preco.md` |
| viés cognitivo e tática de persuasão (transversal) | `references/rcd-comportamento.md` |
| escopo de feature, Swiss Knife Index, adoção de feature, hierarquia de atenção | `references/rcd-estrategia.md` |
| filosofia de design, princípios RCD, processo e método | `references/rcd-filosofia.md` |
| ICP, nicho, founder-fit, distribuição, PLG, Bullseye, primeiros clientes | `references/rcd-posicionamento.md` |
| diferenciação na era da IA, moats, comoditização | `references/rcd-ia.md` |
| rigor de teste A/B, métrica de vaidade, matemática churn -> LTV, qualidade de sinal | `references/rcd-metricas.md` |

## Armadilhas
- RCD dá o mecanismo; a forma segue o `SKILL.md`. Onde um princípio pede modal de boas-vindas, tour ou tooltip aberto pelo sistema, entregue o mesmo mecanismo como estado vazio, checklist no lugar ou dica inline em linha reservada. Barra de urgência, contador e escassez só com dado real. Barra de progresso credita só passo que o usuário concluiu de fato.
- Escassez só quando é verdade ("1 room left" do Booking). Nunca invente contador, timer ou nível de estoque: escassez falsa é ilegal em vários mercados.
- Enquadrar uma perda real é persuasão. Nunca fabrique medo nem prenda o cancelamento: a afirmação é verdadeira e a saída é fácil.
- "Kill outbound links" vale só em página de conversão; blog, docs e página de SEO mantêm os links de saída.
- Leia "4.2-4.5 stars" como: deixe a crítica real aparecer. Nunca fabrique avaliação, negativa ou positiva, para acertar o número.
- Nunca responda com 30 testes A/B: calcule primeiro o piso de amostra (`revenue_math.py sample-size`) e teste alavancas grandes; abaixo do piso, decida por pesquisa qualitativa. Nunca teste o preço em si abaixo do piso; experimento de página de preço só acima dele. Medição antes e depois também é teste: vale o mesmo piso.
- Evidência é benchmark, não garantia: os números vêm dos casos do autor (maioria SaaS brasileiro, valores em BRL). Transfira o mecanismo, não o percentual exato.
- Headline com `<= 8` palavras, contando número e placeholder: conte antes de entregar. Headline de dor só com dor que o usuário informou (entrevista, ticket, review); sem ela, antes e depois objetivo, marcado como hipótese.
- Planos: padrão 3; 4 ou 5 só com 1 eixo de valor e 1 plano dominante; 6 ou mais nunca. Ao cortar, nomeie os planos que ficam.
- Nunca renomeie o título de um princípio: `rcd-log.md` e as referências cruzadas citam o título pelo texto exato.
