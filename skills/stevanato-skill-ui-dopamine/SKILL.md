---
name: stevanato-skill-ui-dopamine
description: >-
  UI e UX para web, celular e desktop. Crie ou revise front-end, tela de app, painel ERP, landing page, jornada de estudo, navegação, ajustes, botões, animação, sons, tema claro ou escuro e microcopy.
  Traz o padrão visual da casa (vidro sóbrio, ação única, dez cores) e um kit web para copiar. Avalie conversão (preço, checkout, onboarding, retenção).
  Projete design system, Figma e WCAG. Valide `DESIGN.md`. Avalie "anti-slop", "Slop Index" ou tela com cara de IA.
license: Apache-2.0 (LICENSE-APACHE) e fonte disponível RCD com veto a apostas (LICENSE-RCD)
---
# UI Dopamina
- `S` = pasta absoluta deste arquivo. Resolva caminhos a partir dela e use aspas duplas nos comandos. No Windows, troque `python3` por `python`.
- **Veto (skill inteira):** nunca aplique a produto de apostas, cassino, jogo de azar ou loot box. A cláusula 2 de `LICENSE-RCD` prevalece inclusive sobre o brief.
- Antes do 1º uso na sessão, em cada raiz de projeto, rode `python3 "S/scripts/check_usage_boundary.py"` na raiz, nunca na pasta da skill. Repita ao mudar de raiz.
- Exit `2` = pare e diga o motivo. Só o usuário cria `.rcd-boundary-ok` por falso positivo. Sem execução válida, não prossiga.

## Tese
- Projete para quem perde o fio com facilidade: a tela mostra onde a pessoa está, o que falta e o próximo passo, sem estímulo que não responda a ela.
- O teste de cada tela: a pessoa muda uma coisa em um clique, sem trocar de lugar e sem procurar.
- O acabamento é de console, calmo e presente: fundo vivo, uma navegação, um palco e fichas de vidro. Sem neon e sem exagero.
- Tela espremida ou confusa é o pior defeito. Falta espaço: guarde o raro. Nunca reduza letra, alvo ou respiro.

## Escolha 1 modo e leia só a rota dele
| Modo | Gatilho | Leia |
|---|---|---|
| BUILD (padrão) | Criar, alterar ou revisar tela, componente, tema ou animação | `references/padrao.md`, `references/acao.md` e `references/build.md` |
| CONVERSÃO | Pedido de diagnóstico, estratégia ou melhora de resultado em página, preço, checkout, onboarding, retenção, métrica ou posicionamento | `references/rcd.md`. Some BUILD se o pedido incluir implementação |
| SYSTEM | Design system, marca, assets, Figma, tendências, crítica heurística, WCAG, design-to-code ou deck | `references/system.md` |
| VALIDATE | Lint, diff, export ou contraste de `DESIGN.md` | `references/design-md.md` |
| EVALUATE | Nota de slop, design genérico ou com cara de IA (URL, print, código, Figma) | `references/avaliacao.md` |
- "Revise meu design": slop, IA, genérico, nota ou índice -> EVALUATE. Usabilidade ou crítica -> SYSTEM papel 6. Acessibilidade -> papel 8. Sem sinal, pergunte qual.
- Ajuste de um componente: leia só o trecho de `padrao.md` ou `acao.md` que trata dele e a prova de `build.md`.
- Texto corrido e copy longa -> `stevanato-skill-prose-ptbr`. Código de qualquer tela -> some `stevanato-skill-code`, que também guarda o roteiro de app Rust para Windows.
- Instale hook do gate ou do veto só com aprovação e `references/hooks.md`.

## Quem vence
- Direção explícita do usuário ou do brief vence as regras de design. Marque a linha com `BRIEF: <direção>` na sintaxe do arquivo. Escolha técnica que o gate acusa leva `motivo: <porquê>`.
- Marca com identidade pronta mantém fonte, cor e formas. O padrão da casa entra em lugares, ação, medidas, movimento e acesso.
- Documento, prova, contrato e folha de resposta mantêm o desenho original. O padrão fica em volta deles.
- Depois do brief, valem as regras daqui, as de `padrao.md` e `acao.md`, e só então as referências por assunto.

## Regras inegociáveis em todo modo (falha reprova a entrega)
1. Mostre o conteúdo disponível no primeiro quadro, sem depender de rolagem ou animação de entrada (M1). Página pública funciona sem JS. Em app, o HTML já traz título, destinos e nome das ações.
2. Mantenha texto, glifo e controle inteiros em toda largura. Reticências só em nome próprio e metadado de uma linha (X2, X11).
3. Alinhe colunas comparáveis pela mesma linha de base, com botões ancorados (X3).
4. Confira o centro geométrico e o óptico de cada símbolo (X1).
5. Meça contraste por estado e tema: 4,5:1 em texto, 3:1 em texto grande, foco e limite de controle (X5).
6. Faça cada controle responder a toque, mouse e teclado, com foco visível. Nenhuma ação existe só no ponteiro (M8).
7. Deixe uma ação principal por vez, em tinta cheia: a da tela ou, com folha aberta, a da folha. As outras são translúcidas e legíveis. Vermelho só para sair, parar, remover, gravando e erro.
8. Transforme em barra o botão que conclui um trabalho, por 1 s no mínimo e com o percentual real. Confirme nele por 1 s, sem travar a tela.
9. Nenhum controle muda de lugar ou de tamanho por estado, carga ou erro. O movimento fica dentro dele ou em volta.
10. Respeite movimento reduzido, transparência reduzida e alto contraste do sistema. Som e fundo animado têm chave para desligar.
