# Avaliação EVALUATE (leia quando avaliar um design contra o catálogo de tells e escrever um Slop Report)
Leia os parâmetros, apenas o modo e os canais aplicáveis, Fluxo e Armadilhas. Agrupe capturas, buscas e notas independentes. Não recapture evidência do BUILD sem mudança na tela ou lacuna.
Escreva a análise no idioma do usuário; IDs e nomes de tells e cabeçalhos do molde ficam em inglês.
Motivo: IDs e nomes em inglês ficam pesquisáveis com grep contra o catálogo.
## Parâmetros
- `target`: live URL, screenshot(s), caminho de código ou export do Figma | padrão: pergunte ao usuário
- `brief`: brand brief ou direção explícita do usuário que o design seguiu | padrão: nenhum
- `context`: tipo de design: `landing`, `saas`, `editorial`, `ecommerce` ou `auto` | padrão: `auto`
- `output`: caminho do relatório | padrão: `./SLOP-REPORT.md`
- `compare`: caminho de relatório anterior (modo tracking, evolução temporal) ou de outro target (modo comparison) | padrão: nenhum
- Em `references/contextos.md`, leia Como usar e só o contexto ativo. Para `auto`, leia Heurísticas. Em página mista, aplique Páginas multi-contexto e cada contexto envolvido.
## Modos
- Standard (padrão): rode 1 avaliação de 1 design | produza Slop Report com scores, tells, section ledger e fixes priorizados.
- Comparison: use para avaliação lado a lado de 2 designs diferentes (ex.: análise de concorrente, variantes A/B) | preencha `compare` apontando para outro target ou para relatório existente.
- Tracking: avalie o mesmo design ao longo do tempo para medir melhora | use em revisão semanal ou de sprint | use para medir progresso após redesign | use para validar que as correções moveram o score (rode de novo com `compare` = caminho do relatório anterior).
- Acrescente 7 itens ao relatório em tracking: tabela de score progression com tendências (melhorou / regrediu) | tells resolvidos | tells novos | regressões (eixos ou seções que pioraram) | section ledger evolution |
  métricas de velocity (tells resolvidos por semana, taxa de melhora do score) | recomendações para a próxima iteração.
- Moldes (`assets/slop-report*.md`): leia `assets/slop-report-evolucao.md` para o formato completo do tracking | standard e comparison usam `assets/slop-report.md`.
## Canais de evidência
- Nunca pontue checagem que você não observou | marque como Unverifiable e exclua do score. Check Unverifiable não conta como tell nem como aprovação; eixo sem nenhum check observável entra como `NA` no `score.py overall`.
- Code (CSS/JSX/HTML): verifica fonts, hex, gradients, shadows, radii, gating por `opacity:0`, imports de ícone, layout skeletons | não verifica centralização óptica, contraste renderizado, seams, se controles respondem.
- Screenshot(s): verifica tudo o que é visual (palette, type, layout, alinhamento, centralização, clipping, contraste, seams) | não verifica motion de hover/scroll, controles mortos, invisible-content trap, comportamento responsivo.
- Live URL (browse + screenshot): verifica tudo acima mais interações, motion e fold ownership | não verifica o que você não exercitou.
- Com código, rode antes de ler arquivos inteiros (CSS cru e classes Tailwind, HTML e TSX). Preserve `\{\{` em `initial=`.
  `grep -rnoE "fonts\.googleapis|next/font|lucide-react|linear-gradient|bg-gradient-to-|box-shadow|shadow-|border-radius: *9999|rounded-full|backdrop-filter|backdrop-blur|opacity: *0|opacity-0|initial=\{\{ *opacity: *0|overflow: *hidden|overflow-hidden|clip-path|position: *fixed|\bfixed\b" <alvo>`
- Trate cada hit como pista, nunca como veredito | confirme cada hit na entrada dele em `references/tells-c-t-w-k.md` ou `references/tells-l-m-x.md` antes de registrar.
## Aquisição de evidência (SOP)
Roteie por tipo de `target` | termine toda rota com o inventário de evidência.
- Arquivo local (`index.html`): com navegador, abra por `file://` e siga a rota Live URL; sem navegador, siga a rota de código.
- Live URL: prefira esta rota sempre que o alvo estiver acessível | é o canal mais rico.
- Live URL: use a automação de navegador da sessão (MCP de navegador como Playwright ou Chrome DevTools) | fallback sem MCP: `npx playwright screenshot`.
- Live URL: salve todo artefato capturado no scratchpad | cite cada achado como `file + region`.
1. Carregue a página em desktop (1440×900) e mobile (390×844) | espere network idle.
2. Tire screenshot full-page dos 2 viewports logo após o load, antes de qualquer scroll | seção em `opacity:0` aguardando scroll reveal aparece em branco aqui (evidência de M1).
3. Role do topo ao fim | tire 2ª captura full-page | compare as 2 mentalmente para achar conteúdo preso a reveal, seams (C11, X13) e fold ownership (L16).
4. Passe o mouse no CTA e nos demais controles (M2 a M4). Confira foco, teclado e ações reversíveis (M8 e X14). Nunca confirme operação real para testar uma interface.
   - Em apps, confira o percurso de `references/produto.md`. Com prévia, use entrada de toque de verdade ou emulada e verifique a matriz de `references/trilha.md`.
   - Confira contraste, retorno do foco e os gestos de `references/dopamina.md` nos dois ajustes de movimento do aparelho. Em simulados, confira o original conforme `references/interacao.md`.
5. Tire zoom crops em 2x de: tudo perto de borda cortada (X2) | números e ícones em círculo ou tile (X1) | colunas de pricing lado a lado (X3) | rótulos de botão (X5).
6. Puxe as fontes renderizadas para os greps de código: nomes de fonte do painel de rede ou de `<link>`/`@font-face` | valores hex computados das stylesheets.
- Sem automação de navegador: busque HTML/CSS (`curl`) e rode o canal de código nele | peça ao usuário prints full-page de desktop + mobile.
- Sem automação de navegador: marque toda checagem só-visual e toda checagem de interação como Unverifiable até os prints chegarem | nunca pontue checagem visual a partir de HTML bruto.
- Screenshots: leia cada imagem | peça full-page de desktop + mobile antes do sweep se vieram só recortes parciais.
- Screenshots: nunca use print só do hero para sustentar L11, L15 ou o eixo cohesion | marque todas as checagens de interação (M1, M8, X14, tells de hover) como Unverifiable.
- Code path: rode os greps | leia todo arquivo que eles acertarem | leia os componentes de layout/página e os estilos globais.
- Code path: suba o dev server se o projeto roda local e continue pela rota Live URL | prefira código mais render ao vivo (única combinação que verifica tudo).
- Figma export: trate o export como Screenshots para tells visuais | leia fonts, hex e espaçamento do arquivo (são exatos).
- Figma export: marque as checagens de motion e interação como Unverifiable | pontue o Axis 5 como `NA` salvo se protótipos foram compartilhados.
- Inventário de evidência: escreva o que foi capturado e o que é Unverifiable | alimente o cabeçalho do relatório com ele.
## Fluxo EVALUATE
1. Siga o SOP. Leia `references/tells-c-t-w-k.md` e `references/tells-l-m-x.md` por inteiro, `references/contextos.md` pelo contexto e `references/premium.md` em eixos, pares e notas. Em Adding Soul, leia testes e correções só dos eixos que falharam.
   - Pronto quando o inventário diz o que foi capturado e o que é Unverifiable.
2. Varra os eixos 1-6 grupo a grupo | cite-or-cut: registre tell só com evidência concreta (valor hex, nome de fonte, `file:line` ou região do screenshot).
   - Cheque a nota de premium pair de cada candidato | nunca registre a versão bem-feita de um padrão como tell.
   - Pronto quando todo grupo do catálogo foi varrido e todo tell registrado tem citação.
3. Rode a checagem das regras inegociáveis (listadas no `SKILL.md`) | marque cada regra pass, fail ou unverifiable, com evidência | reporte como `references/pontuacao.md` descreve.
   - Pronto quando todas as regras têm status e evidência.
4. Pontue os eixos 7-8 com `references/premium.md`: 7 elementos de signature (S1-S7) e 4 checagens de cohesion (H1-H4) em 0, 50 ou 100.
   - Escreva justificativa de 1 linha em cada | pronto quando os 11 itens têm score e justificativa.
5. Calcule `python3 S/scripts/score.py axis CRIT MAJOR MINOR` por eixo contado por tells.
   - Calcule `python3 S/scripts/score.py overall 1:80:2 2:65:2 ... [--cap 59] [--cap 69]` com pesos e cada gate disparado via `--cap`.
   - Nunca calcule à mão. Aplique fórmulas, caps e gates de `references/pontuacao.md`. Exemplo de CI só para travar PR.
   - Pronto quando todo eixo tem nota vinda do script e o overall traz cada `--cap` acionado.
6. Escreva o relatório em `output` | leia `assets/slop-report.md` e emita exatamente essa estrutura.
   - Termine com os 3-5 fixes priorizados que mais movem o score, maior delta ponderado primeiro.
   - Ranqueie signature ausente acima de qualquer tell isolado (costuma superar 1 tell).
   - Pronto quando o relatório contém toda seção de `assets/slop-report.md`.
7. Aplique tags, limites e checklist de `references/exclusoes.md`. Leia exemplos e documentação só para exclusões e Challenging só para revisar outro relatório. 1 única falha significa "report not ready".
## Armadilhas
- O brief vence a lei: não registre como tell escolha que o usuário ou a marca dirigiu explicitamente (cor, layout, efeito) | a lei diz que a palavra do usuário vence 100%.
- Peça o brief quando o design claramente seguiu um | anote cada tell excluído no relatório com tag de justificativa: `BRIEF:`, `motivo: DESIGN DECISION:`, `motivo: CONTEXT:` ou `motivo: PREMIUM PAIR:` | tell sem tag conta (ver `references/exclusoes.md`).
- Contexto inverte tell: mono em dado real está correto | janela de produto populada e verossímil é signature, não o tell de fake-window | micro-grid denso com textura é premium; graph paper de página inteira é slop | cheque sempre o premium pair antes de registrar.
- Não premie o clean miss: zero tells com signature fraca é a falha mais comum de designs que *tentaram* evitar slop | aplique o signature gate sem clemência.
- Severity discipline: reserve Critical para *broken* (as regras inegociáveis) | classifique blue-purple gradient como major (é barulhento, mas não quebrado).
- One-axis bleed: alguns tells poderiam cair em 2 eixos (cut-off glow é cor e execução) | o catálogo atribui cada tell a exatamente 1 eixo | conte o tell só lá.
- Portfolio tells: L19 (reciclar o próprio estilo de casa) exige trabalho anterior do mesmo autor para verificar | marque L19 Unverifiable sem esse trabalho | nunca chute.
- Falha de coleta: tente 1 vez a alternativa do canal. Sem prova, registre Unverifiable. Após 2 revisões sem avanço, relate pendências e não aprove o relatório.
