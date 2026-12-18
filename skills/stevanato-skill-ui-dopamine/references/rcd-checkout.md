# Checkout e Formulários (leia quando auditar ou construir checkout, signup, formulário de lead ou fluxo com abandono)
Fonte: Richard (@richardrx), https://x.com/richardrx. Licença: `LICENSE-RCD` (veto a apostas). Cite o título exato do princípio em toda recomendação.
## Friction kills conversion - field count, input type, and perceived risk all compound
quando otimizar formulários de lead, pré-checkout ou signup, lembre que esforço percebido difere de esforço real: 5 etapas com 2 campos por tela podem vencer 2 telas com 7 campos cada; corte campos (mais campos baixam a conversão;
campos de texto costumam pesar menos; dropdowns e textareas machucam mais; campo de telefone, ou dado que eleva risco percebido ou invasividade, derruba a conversão); conte esforço percebido, não etapas (tela cheia de texto,
avisos e info secundária eleva cognitive load sem interação); pergunte quanto esforço dá para remover sem destruir o valor de negócio desse dado; dê respiro, remova ruído, firme hierarquia mais clara: faça o form parecer um corredor,
não uma sala de interrogatório; corte fricção em trial signup e checkout; adicione fricção calibrada só em 3 pontos: trial com cartão antecipado, onboarding obrigatório, form de demo enterprise;
ver **Put friction in the right place, not zero friction everywhere** em `references/rcd-onboarding.md` | evidência: estudo HubSpot em 40,000+ landing pages: forms de 3 campos convertem acima de 25%, e mais campos puxam a conversão para baixo;
campo de telefone derruba a conversão para ~13.5% vs 19% sem | [fonte](https://x.com/richardrx/status/2087502085151424711)
## Microcopy at the point of fraud risk beats friction everywhere else
quando usuários são fraudados por um fluxo que seu produto habilita (compartilhar PIN de entrega, engenharia social), proteja o usuário do ambiente real do produto, sobretudo em economias de baixa confiança;
ponha microcopy no momento exato do risco: "Never share your number outside the app. The store and courier already have your contact via chat."; use transparência como antídoto em verticais de baixa confiança (auto repair, delivery) |
porque: 1 linha de microcopy no lugar certo previne golpes que custam mais que a fricção de adicioná-la | [fonte](https://x.com/richardrx/status/2071546806987538924)
## You lose money on the boring screens
quando a conversão vaza entre signup e primeiro valor, ou o onboarding tem muitos forms, remova cognitive load até o usuário não notar o fluxo | porque: formulários de cadastro perdem usuários a cada input e desperdiçam CAC, enquanto fundadores polem o hero |
[fonte](https://x.com/richardrx/status/2003495704849760387)
1 pergunte menos: só o relevante naquele passo (mais perguntas, menos conversão) | 2 evite digitação quando possível: swipe/tap custa menos que digitar, sobretudo em mobile | 3 explique o porquê ao pedir dado sensível (documentos): aumenta a conclusão
4 nunca bloqueie paste: número de cartão e CEP (código postal brasileiro) são copiados, não memorizados | 5 ajude a não errar a senha: adicione toggle opcional de visibilidade | 6 evite dropdowns: escondem as respostas do usuário;
com menos de ~6 opções, use button group
## Checkout is where ~70% of drops happen - every extra input is less conversion
quando auditar ou construir qualquer checkout, fluxo signup-to-paid ou form de alto risco, trate o checkout como a página de maior alavancagem: menos é mais, cada input extra baixa a conversão, e toda nova surpresa negativa é motivo para cancelar |
evidência: checkout do Richard aplicando a lista: ícone de cadeado + "Site Seguro" no header; 4 campos só (nome, sobrenome, e-mail, telefone +55 com máscara numérica); thumbnail do produto no resumo do pedido; "Desconto 5% PIX" e frete grátis no recibo;
lista "Compre com confiança" (100% money-back, suporte 7 dias por semana, 10,000+ sales) com depoimento nomeado; CNPJ no rodapé | [fonte](https://x.com/richardrx/status/1999584679247134761)
1 use só o mínimo de campos | 2 zero surpresa de taxa: frete caro, qualquer frete pago, taxa de serviço, taxa de embalagem; embuta toda cobrança extra no preço do produto | 3 mostre sinais de segurança: cadeado com "Compra segura" eleva a conversão |
4 mostre desconto extra no carrinho se houver: anchoring trabalha a seu favor ali
5 exiba o CNPJ (número de registro de empresa brasileira): empresa real converte mais | 6 mostre fotos do produto, mesmo em produto digital | 7 divida o que puder para reduzir barreiras e cognitive load |
8 use inputs adequados ao mobile (teclado numérico para telefone) | 9 use prova social no checkout | 10 teste: ICPs diferentes percebem risco de forma diferente
## 97% of visitors buy nothing - the leaks are known and fixable
quando diagnosticar por que o tráfego não converte em compra, trate os motivos de abandono de carrinho como mapeados, e design corrige a maioria; corrija os 8 motivos: elimine custos tardios; permita guest checkout; mostre prazo de entrega cedo;
simplifique o checkout; adicione sinais de confiança; mostre o preço total de antemão; teste erros; publique a política de devolução; copie a Amazon: mostra produtos internacionais com "no additional costs after" |
evidência: custos extras tardios (49%), criação de conta forçada (24%), entrega lenta (19%), checkout complicado (18%), desconfiança do site (17%), preço pouco claro (17%), erros no site (12%), política de devolução ruim (11%) |
[fonte](https://x.com/richardrx/status/1998432350842016222)
