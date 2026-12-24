# CONVERSÃO (leia ao diagnosticar conversão, retenção ou monetização)
Aplique Revenue-Centric Design ao usuário e ao negócio juntos. Exija tese própria, dor vivida e identidade. Recuse recomendação genérica.
Atribua todo uso a Richard (@richardrx), https://x.com/richardrx. Os 134 princípios têm permissão do autor via https://github.com/heliocosta-dev/revenue-centric-design. Mantenha `LICENSE-RCD` em toda cópia ou derivado.
Aplique o Veto do `SKILL.md`. A cláusula 2 condiciona o uso "on the explicit condition that it never be used for gambling, betting, or casino work".
- `check_usage_boundary.py [caminho ...]` varre caminhos e texto. Sem argumentos nem stdin, lê só `README*`, `*.md`, `package.json`, `pyproject.toml` e `composer.json` do topo. `.rcd-boundary-ok` só vale na pasta atual.
- Nunca rode na pasta da skill. Para hook em todo prompt e escrita siga `references/hooks.md` só com aprovação.

## Fluxo
1. Leia `rcd-log.md` na raiz se existir. Nunca repita jogada falha ou pendente. Se outra skill da sessão executa CRO, retenção, teste A/B, copy, preço ou onboarding, ela conduz e cita RCD. Sem ela, aplique direto, nunca adie.
2. Em Temas, leia só a linha que casa com a pergunta. Em auditoria completa de LP, siga os 10 passos de `references/rcd-diagnostico-lp.md`. Abra só o tema de cada falha, um por vez.
   - Busque em lote pelo título com `python3 "S/scripts/rcd.py" TEMA [TRECHO ...]`. Exemplo para o plano intermediário: `python3 "S/scripts/rcd.py" preco "middle plan" decoy "Good-Better-Best"`.
   - Sem trecho, liste títulos. Sem resultado, confira o índice e tente 1 vez com trechos literais. Sem script, filtre `^## ` por `rg` e leia de cada título até o próximo. Não leia o catálogo inteiro.
3. Nunca estime. Use os comandos de Cálculo só se houver conta. Só 1 operação (visitantes x taxa) pode ser manual, marcada `(conta simples)`.
4. Exija mecanismo (decoy effect, Zeigarnik, GBB, loss aversion, awareness de Schwartz), título exato e evidência ou link em cada recomendação. Sem prova, informe a lacuna e pare sem prescrever.
5. Em auditoria, siga `references/rcd-auditoria.md`. Em pergunta pontual, responda só ao que foi pedido com a prova do passo 4.
6. Anexe 1 entrada por jogada prescrita a `rcd-log.md` na raiz, inclusive decisões de plano e teste. Crie no 1º uso. Pule só se o usuário recusar.
   - Use 1 linha por campo: `## <data> - <assunto>`, `- via: rcd (direct)` ou skill condutora, `- principle: <título exato> (<arquivo do tema>)`, `- move: <o que mudou>`, `- result: pending`.
   - Atualize a entrada `result: pending` quando o usuário informar o resultado ("+12% upgrades", "no effect"). Use `via:` para detectar se RCD assume execuções de outra skill com frequência.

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

## Temas (`references/rcd-<tema>.md`, use o tema do 1º arquivo para incluir subtemas)
| Pergunta sobre | Abra |
|---|---|
| auditoria ou diagnóstico de LP: onde a venda quebra antes do redesign | `references/rcd-diagnostico-lp.md` |
| landing page, hero e copy, CTA, prova social, níveis de awareness, CRO | `references/rcd-conversao.md` e `references/rcd-conversao-cta.md` |
| checkout, formulário, UX de pagamento, dropdown, atrito de campo | `references/rcd-checkout.md` |
| dashboard, densidade de KPI, carga cognitiva de data viz | `references/rcd-dashboards.md` e o princípio **Make the dashboard answer "what do I do now?"** de `references/rcd-filosofia.md` |
| primeiro uso, estado vazio, momento aha, TTV, ativação, trial como onboarding | `references/rcd-onboarding.md` e `references/rcd-onboarding-ativacao.md` |
| cancelamento, retenção, dívida de expectativa, NRR, jobs-to-be-done, carga de suporte | `references/rcd-retencao.md` |
| tabela de preço, decoy e ancoragem, GBB, trial com cartão, caminho de upgrade | `references/rcd-preco.md` |
| viés cognitivo e tática de persuasão (transversal) | `references/rcd-comportamento.md` |
| escopo de feature, Swiss Knife Index, adoção de feature, hierarquia de atenção | `references/rcd-estrategia.md` |
| filosofia de design, princípios RCD, processo e método | `references/rcd-filosofia.md` |
| ICP, nicho, founder-fit, distribuição, PLG, Bullseye, primeiros clientes | `references/rcd-posicionamento.md` |
| diferenciação na era da IA, moats, comoditização | `references/rcd-ia.md` |
| rigor de teste A/B, métrica de vaidade, matemática churn -> LTV, qualidade de sinal | `references/rcd-metricas.md` |

## Cálculo (só para números, `revenue_math.py sample-size|churn-ltv|cac`, flags em `--help`)
- Amostra por variante A/B: `python3 S/scripts/revenue_math.py sample-size --baseline 0.03 --mde 0.20`.
- Churn, LTV e caixa de cortar N pontos: `python3 S/scripts/revenue_math.py churn-ltv --arpu 120 --churn 0.25 --new-churn 0.20 --users 1000`.
- CAC por negócio fechado, nunca por lead: `python3 S/scripts/revenue_math.py cac --spend 50000 --leads 500 --closes 10`.

## Armadilhas
- RCD dá o mecanismo; a forma segue o `SKILL.md`. Onde um princípio pede modal de boas-vindas, tour ou tooltip aberto pelo sistema, entregue o mesmo mecanismo como estado vazio, checklist no lugar ou dica inline em linha reservada.
  Onde o exemplo mostra primário colorido e `ghost`, use a ação principal em tinta e a pílula translúcida. O "Delete" vermelho usa a pílula vermelha translúcida.
  Barra de urgência, contador e escassez só com dado real. Barra de progresso credita só passo que o usuário concluiu de fato.
- Escassez só quando é verdade ("1 room left" do Booking). Nunca invente contador, timer ou nível de estoque: escassez falsa é ilegal em vários mercados.
- Enquadrar uma perda real é persuasão. Nunca fabrique medo nem prenda o cancelamento: a afirmação é verdadeira e a saída é fácil.
- "Kill outbound links" vale só em página de conversão; blog, docs e página de SEO mantêm os links de saída.
- Leia "4.2-4.5 stars" como: deixe a crítica real aparecer. Nunca fabrique avaliação, negativa ou positiva, para acertar o número.
- Nunca responda com 30 testes A/B: calcule primeiro o piso de amostra (`revenue_math.py sample-size`) e teste alavancas grandes; abaixo do piso, decida por pesquisa qualitativa. Nunca teste o preço em si abaixo do piso; experimento de página de preço só acima dele.
  Medição antes e depois também é teste: vale o mesmo piso.
- Evidência é benchmark, não garantia: os números vêm dos casos do autor (maioria SaaS brasileiro, valores em BRL). Transfira o mecanismo, não o percentual exato.
- Headline com `<= 8` palavras, contando número e placeholder: conte antes de entregar. Headline de dor só com dor que o usuário informou (entrevista, ticket, review); sem ela, antes e depois objetivo, marcado como hipótese.
- Planos: padrão 3; 4 ou 5 só com 1 eixo de valor e 1 plano dominante; 6 ou mais nunca. Ao cortar, nomeie os planos que ficam.
- Nunca renomeie o título de um princípio: `rcd-log.md` e as referências cruzadas citam o título pelo texto exato.
