---
name: stevanato-skill-ui-dopamine
description: >
  UI e front-end (tela, componente, botão e estado de ação, animação, microcopy), conversão (landing page, preço, checkout, onboarding, retenção), design system (tokens, Figma, auditoria WCAG, design-to-code, `DESIGN.md`) e nota de slop: use em toda tarefa que cria, altera, revisa ou avalia interface, e quando o usuário disser "anti-slop", "Slop Index" ou que a tela tem cara de IA.
license: Apache-2.0 (LICENSE-APACHE) e fonte disponível RCD com veto a apostas (LICENSE-RCD)
---
# UI Dopamina: anti-slop, fases do botão, carga fantasma e botão fixo
Filosofia suprema (vence o estímulo em todo conflito): UX profissional e anti-AI-slop. Trate todo operador do sistema como pessoa com deficiência dopaminérgica, que precisa de estímulo bem feito para navegar. Estímulo que não confirma uma ação, não mostra progresso nem aponta o próximo passo é decoração: corte.
- `S` = caminho absoluto da pasta deste arquivo (troque nos comandos).
- **Precedência:** pedido explícito do usuário ou do brief vence toda regra daqui. Marque a linha, na sintaxe de comentário do arquivo, com `BRIEF: <direção>` (`// BRIEF:`, `/* BRIEF: */`, `<!-- BRIEF: -->`).
- Entre 2 regras em conflito vale a mais estrita. A versão bem feita de um padrão não é tell: confira o par premium em `references/premium.md` antes de banir.
- **Veto (skill inteira):** nunca aplique a produto de apostas, cassino, jogo de azar ou loot box. Antes do 1º uso da skill na sessão, em cada raiz de projeto (repita se a raiz mudar), rode `python3 "S/scripts/check_usage_boundary.py"` na raiz do projeto, nunca na pasta da skill. Exit `2` = pare e diga o motivo; só o usuário cria `.rcd-boundary-ok`.

## Roteador (1 modo por tarefa; leia o arquivo do modo antes de agir)
| Modo | Quando | Leia e siga |
|---|---|---|
| BUILD (padrão) | cria, altera ou revisa arquivo que renderiza UI (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.astro`, `.html`, `.css`, config do Tailwind, `components/ui/*`) | `references/build.md` |
| CONVERSÃO | página que não converte, preço, checkout, onboarding, retenção, métrica de produto, posicionamento | `references/rcd.md` (entrega diagnóstico ou auditoria; BUILD só quando o usuário pede a mudança no código) |
| SYSTEM | design system, identidade de marca, padrões de UI/UX, assets de marketing, tokens, spec de Figma, crítica heurística, tendências de design, auditoria WCAG, design-to-code, deck | `references/system.md` |
| VALIDATE | lint, diff ou export de um arquivo `DESIGN.md` | `references/design-md.md` |
| EVALUATE | nota objetiva de quanto um design parece genérico ou feito por máquina (URL, screenshot, código, export do Figma) | `references/avaliacao.md` |
- "Revise meu design": sinal de slop, genérico, IA, nota ou índice -> EVALUATE | sinal de heurística, usabilidade ou crítica -> SYSTEM papel 6 | sem sinal -> pergunte qual.
- Acessibilidade de um design -> SYSTEM papel 8 | contraste WCAG de um `DESIGN.md` -> VALIDATE | texto corrido e copy longa -> `stevanato-skill-prose-ptbr` (quando instalada; sem ela, escreva só microcopy de interface).
- Encadeie: EVALUATE sobre a saída do BUILD quando existe render ou código (opcional; as correções priorizadas voltam ao BUILD) | tokens dos papéis 01, 05 e 09 saem como `DESIGN.md` e passam por VALIDATE.

## Regras absolutas (todo modo; falha = tell crítico e reprova a entrega)
1. Conteúdo visível por padrão (M1): nunca condicione conteúdo a animação de entrada (`opacity:0` + reveal).
2. Corte limpo (X2, X11): nunca fatie texto ou controle com clip, notch, overflow ou altura fixa. Glifo, linha ou controle cortado ao meio é fatia; reticência em 1 linha de dado secundário não é.
3. Alinhamento paralelo (X3): linha de base comum entre colunas comparáveis; botões ancorados.
4. Centralização real (X1): o que deve estar no centro está, na matemática e na óptica.
5. Contraste legível (X5): separe texto e fundo por diferença real de valor; WCAG 2.2 AA, 4.5:1 em texto normal, 3:1 em texto grande e componente de UI; meça a cada mudança de cor.
6. Controle funciona (M8): todo controle com cara de interativo responde.

## Slop Index = 0 (bana em BUILD e SYSTEM; exceção só com `BRIEF:` ou `motivo:` em comentário na mesma linha)
- Cor e superfície: gradiente roxo/azul | gradiente de 2 paradas em botão, texto ou hero | glassmorphism sem fundo complexo, em movimento ou muito texturizado por baixo.
- Componente e layout: eyebrow | pill decorativa | bento grid decorativo ou simétrico (célula sem função distinta) | card em volta de todo elemento | emoji Unicode em UI (ícone de biblioteca só em controle utilitário de até `32px`).
- Copy: metadado falso | métrica inventada | pontuação final decorativa em título | travessão (`U+2014`) ou meia-risca (`U+2013`) em título ou corpo | Unleash, Unlock, Supercharge, Elevate, Seamless, Seamlessly, Leverage, Dive In, Tapestry, Next-generation ou Next-level em placeholder, título ou descrição de feature.
- Zero tell não é pronto: com assinatura fraca (S1 a S7) a tela ainda é slop. No EVALUATE valem as severidades do catálogo e as tolerâncias de `references/contextos.md`, para a nota de design de terceiro ficar calibrada.

## Motor de dopamina (núcleo de BUILD e SYSTEM; regra completa e números em `references/dopamina.md`)
- **Mesmo frame:** toda ação muda a tela em `< 16ms`: o botão entra em fase e o fantasma do resultado nasce no lugar (rollback em erro); nenhuma espera muda.
- **Fases do botão (crítico; campo `phases`, prova `__fase`):** toda ação se conta no próprio botão, em cadência que o olho acompanha: `carga -> feito -> assenta`, com `espera` antes quando ela abre superfície. `references/fases.md`.
- **Botão vivo (crítico; campo `families`):** nenhum botão apagado, cinza, `ghost` ou escondido atrás de hover; ação diferente = cor e ícone diferentes. `references/botoes.md`.
- **Nada em 1 quadro:** o que uma ação cria, abre, remove ou troca entra e sai por `opacity`, em tempo de token; nunca por montagem, `display` ou corte de animação. Navegação e filtro trocam a visão no mesmo frame.
- **Carga fantasma:** informação nova se constrói no lugar, nunca surge do nada. Região sem dado no 1º paint nasce como fantasma com a geometria final. Nada de spinner de tela inteira nem de toast, modal, popover ou tooltip aberto pelo sistema.
- **Botão fixo (crítico: o operador automatiza cliques por hotkey em coordenada fixa; campo `anchors`, prova `__ancora`):** nenhum controle muda de X, Y ou Z. O centro e a caixa de layout dependem só do viewport. Anime no lugar; nunca desloque o controle.
- **Movimento:** só `transform` e `opacity` movem (dentro do botão, também `clip-path`, traço do aro e contorno do pulso: `references/fases.md`); cor, fundo, borda e sombra podem transicionar; layout nunca se anima; compressão `scale(0.97)` só em `:active`.
- Falha em fases do botão, botão vivo ou botão fixo reprova a entrega em BUILD e SYSTEM (fora das 6 regras absolutas: não muda nota de EVALUATE).

## Mapa de referências (leia só quando a condição vale)
| Arquivo | Leia quando |
|---|---|
| `references/visual.md` | cria ou muda aparência: hierarquia, borda, cor, ícone, sombra, assinatura |
| `references/interacao.md` | a tela tem ação, tabela, formulário, navegação, fluxo ou alternativas de questão, prova ou simulado |
| `references/copy.md` | escreve texto visível: rótulo, CTA, erro, estado vazio, microcopy |
| `references/dopamina.md` | desenha carga, feedback, animação ou posição de controle |
| `references/fases.md` | cria ou altera botão de ação, carga, confirmação, diálogo ou feedback de ação |
| `references/botoes.md` | escolhe cor, ícone ou vão de botão, estado que não vale, ação de linha ou exclusão |
| `references/fases-armadilhas.md` | implementa as fases do zero, porta o molde ou depura salto de 1 quadro |
| `references/tokens.md` | cria ou muda token, `globals.css`, `tailwind.config.*` ou `components/ui/*` |
| `references/tells-c-t-w-k.md`, `references/tells-l-m-x.md` | SELF-CHECK do BUILD e EVALUATE: catálogo de tells por eixo |
| `references/premium.md` | define a assinatura de tela nova; vai banir ou acusar um padrão |
| `references/hooks.md` | o usuário aprova instalar o hook do gate ou do veto |
| `references/rcd-<tema>.md`, `references/papeis/NN-*.md`, `references/pontuacao.md`, `references/exclusoes.md`, `references/contextos.md`, `references/design-md-tokens.md`, `assets/slop-report*.md`, `assets/fases/*` | só quando o arquivo do modo mandar |

## Scripts (`python3 S/scripts/<nome>`; nunca calcule nem varra à mão)
- `slop_scan.py [ARQUIVO|PASTA...]`: gate de UI (`--hook`: `references/hooks.md`) | `anchor_probe.js`: prova de botão fixo no navegador | `fase_probe.js`: prova das fases do botão no navegador |
  `score.py axis|overall`: nota do EVALUATE | `revenue_math.py sample-size|churn-ltv|cac`: número de CONVERSÃO | `check_usage_boundary.py [caminho ...]`: veto.
- Testes: `python3 S/scripts/test_slop_scan.py` imprime `ok N`; `anchor_probe.test.html` e `fase_probe.test.html`, abertos no navegador, põem `ok N` no título.

## Armadilhas
- O gate é piso: ele lê texto de código e não vê card demais, hierarquia fraca nem layout que salta em runtime.
- `transform` não muda o layout, mas muda a caixa de clique: hover com `translate` tira o botão de baixo do cursor do hotkey.
