# Contextos de design (leia ao avaliar, para ajustar peso e tolerância)
Defina `context` como `landing`, `saas`, `editorial`, `ecommerce` ou `auto`. Priority pesa mais no contexto. Tolerance aceita exclusão `motivo: CONTEXT:` com justificativa (`references/pontuacao.md`).
Tolerância vale só na EVALUATE, nunca como licença para criar. S1 e S7 são elementos do eixo 7 (`references/premium.md`).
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
- K13 Hairline borders (Tolerance) -> fio entre linhas e em volta de ficha é legítimo.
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
## Página mista
Escolha o contexto primário pelo trabalho da página, troque por seção quando preciso e anote no Section Ledger a seção avaliada sob outro contexto.
## Heurísticas de detecção de contexto
`context: auto` é o padrão | use estes sinais:
- `saas`: pricing cards com tiers | CTAs "Start free trial", "Book demo" | pricing cards, feature grids, integrations.
- `ecommerce`: grid de produtos com preços | ícone de carrinho, "Add to cart" | product cards, cart, checkout.
- `editorial`: byline, reading time, corpo de artigo | taxonomia de categoria/tag | articles.
- `landing`: hero único + CTA + testimonials apenas | nenhuma UI de produto mostrada | hero + CTA + social proof apenas.
Se os sinais conflitarem, pergunte ao usuário ou use `landing`.
