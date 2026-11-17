# Contextos de design (leia quando avaliar uma página e precisar ajustar pontuação ou exclusões por contexto)
Use na EVALUATE para ajuste de pontuação e para exclusões `motivo: CONTEXT: <justificativa>` (regras em `references/exclusoes.md`).
IDs de tell: `references/tells-c-t-w-k.md` (C, T, W, K) e `references/tells-l-m-x.md` (L, M, X).
Defina `context` como `landing`, `saas`, `editorial`, `ecommerce` ou `auto`.
S1 e S7 não são tells do catálogo: são elementos do eixo 7 (signature), definidos em `references/premium.md`.
## Como usar
1. Identifique o contexto antes da varredura; com `auto`, use as heurísticas de detecção no fim deste arquivo.
2. Aplique os pesos de prioridade: trate os tells Priority como mais danosos no contexto.
3. Aplique as tolerâncias só na EVALUATE: exclua tells da tabela Tolerance com justificativa mais leve | documente cada exclusão.
4. Use `motivo: CONTEXT: <justificativa>` só para tells da tabela Tolerance do contexto ativo.
5. Anote tells específicos de contexto: alguns padrões só são tell em certos contextos.
Escopo das tolerâncias, BUILD e SYSTEM: mantenha o banimento total de eyebrows, kickers, pills decorativas (K2, K20, L5, L6) e em dashes (W1).
Escopo das tolerâncias, BUILD: use os tells Priority e a Guidance como restrições de design.
## Landing Page / Marketing (`landing`)
- L1 Default hero stack (Priority) -> o hero É a página: hero genérico afunda tudo.
- L2 Split hero (Priority) -> mesmo motivo: o esqueleto é reconhecível de imediato.
- S1 Signature artifact (missing) (Priority) -> landing sem objeto focal é template.
- C1 Blue->purple gradient (Priority) -> a assinatura da "AI landing page": perda instantânea de credibilidade.
- K9 Default CTA button pair (Priority) -> a ação é o ponto: botões genéricos matam conversão.
- L4 Pre-footer CTA slab (Priority) -> o fechamento importa: fechamento de template é oportunidade perdida.
- K2 Pill / eyebrow badge (Tolerance) -> convenção comum, dano baixo se o resto for forte.
- K14 Countdown timer (Tolerance) -> legítimo se atrelado a prazo real (lançamento, fim de promoção).
- L9 Email-pill + button form (Tolerance) -> padrão de captura: o formulário em si não é o problema.
- K10 Testimonial card (Tolerance) -> o formato é esperado: foque em saber se o conteúdo é real.
- L16 (fold ownership) -> classifique como crítico: hero que não domina o 1º viewport é falha estrutural.
- S1 -> posicione acima da dobra.
- S7 (real specificity) -> exija: logos falsos, depoimentos placeholder e copy quase lorem são matadores instantâneos de credibilidade.
## SaaS Product / Dashboard (`saas`)
- X1 Nothing actually centered (Priority) -> dashboards vivem ou morrem pelo alinhamento.
- X3 Ragged comparison columns (Priority) -> a comparação de preço costuma ser o ponto de decisão.
- K6 Kitchen-sink card (Priority) -> UI sobrecarregada sinaliza pensamento de produto fraco.
- K22 Metadata pills everywhere (Priority) -> estética de kit de dashboard = sem marca.
- L3 Three-tier pricing preset (Priority) -> a página de preço É o pitch do produto.
- L15 SaaS meta-skeleton (Priority) -> o clone Stripe/Linear/Vercel é o slop de SaaS mais comum.
- K1 Icon-pack icons (Tolerance) -> ícones de UI de sistema são esperados em UI de produto.
- K13 Hairline borders (Tolerance) -> padrão de UI legítimo para separar cards.
- T4 Mono as house voice (Tolerance) -> aceitável para código, dados e timestamps em UI de produto.
- K7 App window mock (Tolerance) -> legítimo se mostrar UI de produto real, não filler.
- Eixo Execution (6) -> dê mais peso: execução impecável compensa layout genérico | classifique alinhamento quebrado, falha de contraste e dead controls como fatais.
- K7 (fake window) -> julgue pelo conteúdo: UI de produto real, detalhada e populada é assinatura, não tell | marque só mock vazio com traffic lights e kanban placeholder.
- L15 -> aplique junto com os tells de seção quando a página segue a sequência Stripe E cada seção é um template conhecido.
## Editorial / Magazine (`editorial`)
- T1 Google-shelf signature face (Priority) -> a identidade editorial vive no tipo.
- T2 Recognizable slop pairing (Priority) -> o pareamento tipográfico É a voz.
- T3 Didone-as-luxury reflex (Priority) -> o piloto automático do "premium editorial".
- L7 Big serif statement block (Priority) -> o clichê da batida de filosofia.
- W2 Wall of copy (Priority) -> o editorial deveria saber melhor.
- L10 Image card with overlay caption (Priority) -> o piloto automático do grid de revista.
- C7 Cream/beige editorial default (Tolerance) -> escolha de paleta editorial legítima se consistente.
- L5 Kicker + serif-H2 section head (Tolerance) -> convenção editorial esperada.
- K21 Hairline rules as decoration (Tolerance) -> elemento editorial tradicional.
- T6 Letterspaced serif wordmark (Tolerance) -> pode ser a identidade real da marca.
- Eixo Typography (2) -> dê peso efetivo 3x: tipografia genérica afunda a peça.
- C7 -> julgue pela intenção: textura de papel deliberada (grain, texture, variação tonal) é premium | fill chapado ("I need a background that isn't white") é slop.
- Meça comprimento de linha (45-75 chars), line height do body (1.4-1.6) e espaçamento de parágrafo: nenhum tell do catálogo cobre.
## E-commerce / Retail (`ecommerce`)
- X3 Ragged comparison columns (Priority) -> a comparação de produtos precisa ser escaneável.
- X5 Unreadable contrast (Priority) -> preço e CTA precisam ser legíveis de imediato.
- K23 Faked or missing logos (Priority) -> sinais de confiança são tudo no comércio.
- W3 Fake metrics (Priority) -> prova social inventada destrói a confiança.
- M8 Dead controls (Priority) -> add-to-cart que não funciona = venda perdida.
- L3 Three-tier pricing preset (Priority) -> a UX de seleção de assinatura/plano importa.
- K14 Countdown timer (Tolerance) -> legítimo para promoções reais, flash deals e estoque.
- K22 Metadata pills (Tolerance) -> tags de produto, categorias e badges são esperados.
- K17 Floating tag on image (Tolerance) -> etiquetas de preço e badges de promoção em imagem de produto são padrão.
- L12 Numbered steps (Tolerance) -> indicadores de progresso do checkout são esperados.
- K23 e W3 -> classifique como efetivamente críticos | use badges de pagamento, selos de segurança e logos de clientes reais.
- K14 -> julgue pela realidade: fim de promoção real é legítimo | countdown evergreen falso é slop manipulador | documente qual caso se aplica.
- Eixo Execution (6) -> trate como crítico para conversão: classifique problemas de alinhamento, falhas de contraste e estados confusos como falhas de negócio.
## Páginas multi-contexto
Trate página mista (SaaS + blog editorial; e-commerce + lookbooks estilo revista) em 3 passos: 1) identifique o contexto primário: o trabalho principal da página | 2) troque o contexto por seção, com tolerâncias diferentes por seção | 3) documente no relatório cada seção avaliada sob contexto não padrão.
Exemplo: abra com "> Context: `saas` (primary), `editorial` for Blog section" e preencha o Section Ledger:
| Section | Context | Verdict | ... |
|---------|---------|---------|-----|
| Hero | saas | SUSPICIOUS | ... |
| Features | saas | CLEAN | ... |
| Blog | editorial | INFLATED | ... |
## Heurísticas de detecção de contexto
`context: auto` é o padrão | use estes sinais:
- `saas`: pricing cards com tiers | CTAs "Start free trial", "Book demo" | pricing cards, feature grids, integrations.
- `ecommerce`: grid de produtos com preços | ícone de carrinho, "Add to cart" | product cards, cart, checkout.
- `editorial`: byline, reading time, corpo de artigo | taxonomia de categoria/tag | articles.
- `landing`: hero único + CTA + testimonials apenas | nenhuma UI de produto mostrada | hero + CTA + social proof apenas.
Se os sinais conflitarem, pergunte ao usuário ou use `landing`.
