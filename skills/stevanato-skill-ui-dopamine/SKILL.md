---
name: stevanato-skill-ui-dopamine
description: >-
  UI e UX mobile-first. Crie ou revise front-end, painéis ERP, listas operacionais, navegação, trilhas, OLED, botões, animações e microcopy.
  Avalie conversão (landing page, preço, checkout, onboarding, retenção). Projete design system, Figma e WCAG. Valide `DESIGN.md`. Avalie "anti-slop", "Slop Index" ou tela com cara de IA.
license: Apache-2.0 (LICENSE-APACHE) e fonte disponível RCD com veto a apostas (LICENSE-RCD)
---
# UI Dopamina
- `S` = pasta absoluta deste arquivo. Resolva caminhos a partir dela e use aspas duplas nos comandos.
- **Veto (skill inteira):** nunca aplique a produto de apostas, cassino, jogo de azar ou loot box. A cláusula 2 de `LICENSE-RCD` prevalece inclusive sobre o brief.
- Antes do 1º uso na sessão, em cada raiz de projeto, rode `python3 "S/scripts/check_usage_boundary.py"` na raiz, nunca na pasta da skill. Repita ao mudar de raiz.
- Exit `2` = pare e diga o motivo. Só o usuário cria `.rcd-boundary-ok` por falso positivo. Sem execução válida, não prossiga.
- Priorize UX anti-slop para quem tem deficiência dopaminérgica. Mostre posição, progresso e próximo passo. Corte estímulo sem ação ou avanço e preserve a concentração.
- Direção explícita do usuário ou brief vence as demais regras de design. Marque a linha com `BRIEF: <direção>` (`// BRIEF:`, `/* BRIEF: */`, `<!-- BRIEF: -->`).
- Em conflito, vale a mais estrita. Antes de banir ou acusar, confira o par em `references/premium.md`. Versão bem feita não é tell.
- **Rodada de melhoria:** a partir do estado atual das telas e jornadas reais, escale além de tells superficiais para cortar passos, atrito cognitivo e estados frágeis sob rede lenta ou erro.
- **4 travas de melhoria:** vete ajuste visual que adicione polling, fetch sem cache/custo de franquia Cloudflare, risco de XSS/CSP ou inchamento de código e contexto (`zero-bloat`); sem ganho real, pare sem editar.

## Escolha 1 modo e leia só a rota ativada
| Modo | Gatilho | Leia |
|---|---|---|
| BUILD (padrão) | Criar, alterar ou revisar UI (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.astro`, `.html`, `.css`, Tailwind, `components/ui/*`) | `references/build.md` |
| CONVERSÃO | Diagnóstico ou auditoria de página, preço, checkout, onboarding, retenção, métrica ou posicionamento | `references/rcd.md`. Use BUILD se o pedido incluir implementação |
| SYSTEM | Design system, marca, padrões UX, assets, tokens, Figma, tendências, crítica heurística, WCAG, design-to-code ou deck | `references/system.md` |
| VALIDATE | Lint, diff, export ou contraste de `DESIGN.md` | `references/design-md.md` |
| EVALUATE | Nota de slop, design genérico ou com cara de IA (URL, screenshot, código, Figma) | `references/avaliacao.md` |
- "Revise meu design": slop, IA, genérico, nota ou índice -> EVALUATE. Usabilidade ou crítica -> SYSTEM papel 6. Sem sinal, pergunte qual.
- Acessibilidade -> SYSTEM papel 8. Exclua lógica sem UI. Texto corrido e copy longa -> `stevanato-skill-prose-ptbr`. Sem ela, escreva só microcopy de interface.
- Após BUILD, EVALUATE é opcional com render ou código. Volte ao BUILD para corrigir. Reuse a prova só se alvo, versão, estado e viewport conferirem.
- Instale hook do gate ou veto só com aprovação e `references/hooks.md`.

## Regras inegociáveis em todo modo (falha = tell crítico e reprova a entrega)
1. Mostre conteúdo disponível no primeiro quadro, sem depender de JS, rolagem ou animação de entrada (M1).
2. Preserve texto, glifos e controles inteiros em toda largura, inclusive com clip, notch, overflow ou altura fixa. Reserve reticências a metadado secundário de uma linha (X2, X11).
3. Alinhamento paralelo (X3): linha de base comum entre colunas comparáveis; botões ancorados.
4. Confira o centro geométrico e o óptico de cada símbolo (X1).
5. Meça contraste a cada mudança de cor, por estado e tema. Exija WCAG 2.2 AA, 4.5:1 em texto normal e 3:1 em texto grande, foco e controles (X5).
6. Faça cada controle responder por toque, mouse e teclado quando aplicável (M8). Mantenha ação essencial acessível sem hover.
7. Aplique hover e troca de abas fluidos, elásticos e lúdicos. Use só movimento normal em todo projeto. Prove `references/dopamina.md` (hover e §5), inclusive em ajustes curtos.
8. Transforme cada botão de conclusão em barra contextual lisa por no mínimo 1 s. Complete a barra antes de confirmar o sucesso por 1 s. Siga `references/fases.md`.
9. Quando houver lateral, permita recolher até os ícones e expandir com fluidez. Persista a escolha e prove a restauração conforme `references/produto.md` §§2 e 4.
10. Exija verde para entrar, vermelho para sair, excluir e indicar erro, azul para download, branco para visualizar documento e amarelo para upload. Aplique `references/botoes.md` §1 em todos os temas.
