---
name: stevanato-skill-ui-dopamine
description: >-
  UI e UX mobile-first. Use para criar ou refazer interfaces, navegação, trilhas de progresso, tema OLED,
  botões, animações e microcopy no front-end. Inclui direção visual, design system, WCAG, conversão
  (landing page, preço, checkout e onboarding), validação de DESIGN.md e avaliação de slop.
  Não use para lógica sem interface ou redação avulsa.
license: Apache-2.0 (LICENSE-APACHE) e fonte disponível RCD com veto a apostas (LICENSE-RCD)
---
# UI Dopamina
Mostre onde a pessoa está, o que já conquistou e qual ação a faz avançar. A interface responde ao gesto e sai do caminho quando a tarefa exige concentração.

## Entrada
- `S` = pasta absoluta deste arquivo. Resolva os caminhos relativos a partir dela.
- Antes do primeiro uso na sessão em cada raiz de projeto, execute `python3 "S/scripts/check_usage_boundary.py"` nessa raiz, nunca na pasta da skill.
- Veto da licença a apostas, cassino, jogo de azar e loot box. Em exit `2`, pare e diga o motivo. Só o usuário cria `.rcd-boundary-ok`.
- Respeite o pedido explícito e a identidade do produto. Registre exceção de design na linha afetada com `BRIEF: <direção>` em comentário na sintaxe do arquivo (`// BRIEF:`, `/* BRIEF: */` ou `<!-- BRIEF: -->`).
- Escolha um modo pela entrega. Leia o procedimento antes de agir.

| Modo | Entrega | Procedimento |
|---|---|---|
| BUILD (padrão) | Criar, adaptar ou revisar UI em código, inclusive CSS e componentes | `references/build.md` |
| CONVERSÃO | Diagnosticar conversão, preço, checkout, onboarding ou retenção | `references/rcd.md` |
| SYSTEM | Especificar fluxo, direção, identidade, Figma, tokens, design system ou WCAG | `references/system.md` |
| VALIDATE | Validar, comparar ou exportar `DESIGN.md` | `references/design-md.md` |
| EVALUATE | Avaliar código, URL ou captura e dar nota de slop | `references/avaliacao.md` |

- "Revise meu design" com nota ou sinais de IA -> EVALUATE. Com heurísticas de uso -> SYSTEM, papel 06. Auditoria de acessibilidade -> SYSTEM, papel 08.
- CONVERSÃO entrega diagnóstico. Use BUILD quando o pedido inclui implementação. Papéis 01, 05 e 09 passam o `DESIGN.md` por VALIDATE.

## Direção de produto
- Adote a clareza de progresso do Duolingo e a navegação do Exams. Dê personalidade ao caminho e precisão à tarefa.
- Em BUILD e SYSTEM de aplicativo, comece por `references/produto.md`. Em edição pontual, leia só as referências do gesto ou componente afetado.
- Use trilha apenas se a ordem e a retomada importam. Para busca, comparação e trabalho denso, preserve a estrutura que torna os dados legíveis.
- Preserve o conteúdo e os controles de um original que o usuário precisa reconhecer. Confira a referência antes de redesenhar.

## Seis regras absolutas
1. Mostre o conteúdo disponível no primeiro quadro. Nunca dependa de JS ou rolagem para revelá-lo (M1).
2. Preserve texto, glifo e controle inteiros em toda largura (X2). Reserve reticências a metadado secundário de uma linha.
3. Alinhe bases, colunas comparáveis e ações equivalentes (X3).
4. Confira o centro geométrico e o óptico de cada símbolo (X1).
5. Meça contraste nos estados de cada tema. Exija 4.5:1 no texto normal e 3:1 em texto grande, foco e controles (X5).
6. Faça cada controle responder por toque, mouse e teclado quando aplicável (M8). Mantenha ação essencial acessível sem hover.

## Motor de dopamina
- Responda no mesmo quadro (`< 16ms`). Diferencie prévia, navegação e operação. Nunca atrase uma rota para exibir uma animação.
- Mantenha o alvo estável. Anime o símbolo, a cor e a profundidade. Deixe o controle no lugar durante hover, foco e mudança de estado.
- Mostre um próximo passo por vez. Confirme trabalho real, preserve a escolha em caso de falha e facilite a retomada.
- Use movimento para indicar ação, posição ou resultado. Respeite `prefers-reduced-motion` e o ajuste interno do produto.

## Slop Index = 0
- Corte gradiente roxo ou azul de efeito, texto em gradiente, vidro sem fundo complexo, card em volta de tudo e grade decorativa.
- Remova eyebrow, pill sem função, emoji como ícone, métrica inventada, rótulo genérico e pontuação decorativa. Evite `U+2014` e `U+2013` em títulos e texto corrido.
- Consulte o par autoral em `references/premium.md` antes de banir um padrão. No BUILD e SYSTEM, justifique exceção contextual com `motivo:` na linha.

## Referências sob demanda
| Quando | Ler |
|---|---|
| Caminho, progresso sequencial, balão, retomada ou prévia por toque | `references/trilha.md` |
| Hierarquia, cards, relevo, cor, tipografia, ilustração ou ícone | `references/visual.md` |
| Tema claro ou OLED, tokens globais, Tailwind ou overrides da biblioteca | `references/tokens.md` |
| Navegação, formulários, listas, modo foco, alternativas e prova | `references/interacao.md` |
| Escrever rótulo, CTA, erro, vazio ou mensagem de resultado | `references/copy.md` |
| Hover, tempo, carga fantasma, posição ou resposta ao gesto | `references/dopamina.md` |
| Ação, cor, ícone, exclusão ou indisponibilidade | `references/botoes.md` |
| Confirmação, diálogo, trabalho assíncrono ou prova das fases | `references/fases.md` |
| Portar o molde de fases ou investigar salto de quadro | `references/fases-armadilhas.md` |
| Conferir sinais visuais no BUILD ou medir no EVALUATE | `references/tells-c-t-w-k.md` e `references/tells-l-m-x.md` |
| Usuário pede instalar hook do gate ou do veto | `references/hooks.md` |
| Aprofundar CONVERSÃO ou SYSTEM | `references/rcd-<tema>.md` ou `references/papeis/NN-*.md` conforme o modo |
| Gerar relatório ou implementar fases | `assets/slop-report*.md` conforme EVALUATE ou `assets/fases/*` conforme a prova das fases |

## Ferramentas
- Use `python3 "S/scripts/slop_scan.py"` no diff ou passe arquivos. Provas de gesto no navegador em `references/build.md`.
- Calcule notas com `score.py axis|overall` e métricas com `revenue_math.py sample-size|churn-ltv|cac` pelos respectivos procedimentos.
- Ao alterar o verificador correspondente, rode `python3 -B "S/scripts/test_slop_scan.py"` ou abra `anchor_probe.test.html` e `fase_probe.test.html` de `S/scripts/`. Confira `ok N` na saída ou título.
