# BUILD: os 4 passos de toda tarefa de código de UI (leia antes de criar, alterar ou revisar arquivo que renderiza UI)
`S` = caminho absoluto da pasta do `SKILL.md`.

## 1. PRE-FLIGHT
- Tela ou componente novo: leia `references/visual.md`, `references/interacao.md`, `references/copy.md`, `references/dopamina.md` e `references/premium.md`; com botão de ação, também `references/fases.md` e `references/botoes.md`.
- Edição pontual: leia a referência de cada eixo que a mudança toca (mapa do `SKILL.md`) e aplique todas as regras dela.
- Antes da 1ª linha de UI, escreva esta linha (1 linha só na saída; aqui ela está quebrada para caber):
  `PRE-FLIGHT: goal=<the one task this screen serves> | primary=<the one primary action> | top20=<2-3 actions that get prime space> |
  density=<compact|default|comfortable> | structure=<flat | N cards: reason each> | nav=<sidebar | underline tabs | segmented | none> |
  signature=<S1 artifact; point of view + reference outside the niche> | anchors=<fixed regions or slots that hold the actions> |
  ghost=<regions that load as ghosts> | peak=<the value moment and its stimulus> | families=<each action button: family + color token + icon> | phases=<each action: long or short rhythm + where the effect lands>`
- Pronto quando: todo campo preenchido | `primary` nomeia 1 elemento | cada card tem 1 dos 3 motivos de `references/visual.md` | `anchors` nomeia região que não rola ou slot fixo | `peak` nomeia 1 momento | todo botão de ação aparece em `families` e em `phases`.

## 2. Mock-first (tela nova)
- Fixtures tipadas em 1 arquivo ao lado da feature (`<feature>.mock.ts`, ou a extensão da stack), no formato da resposta planejada da API.
- Valor verossímil de domínio: nome, preço, data e ID plausíveis. Nunca `Lorem ipsum`, `John Doe`, `Item 1`, `$99`. Dado de fixture não é métrica inventada: esse ban vale para copy.
- Linhas de borda: nome de 60 caracteres | zero | número de 7 dígitos | campo opcional ausente | erro.
- Renderize das fixtures os estados loading, empty, error, partial, success e overflow.
- Zero schema, migração, endpoint ou fetch real antes de o usuário aprovar a UI.
- Pronto quando cada estado renderiza com zero chamada de rede.

## 3. Construa
- Derive componente do domínio e da tarefa, nunca de template. Nomeie por substantivo de domínio ou tarefa (`InvoiceRow`, `UsageMeter`, `InviteMemberForm`), nunca por forma (`FeatureCard`, `StatCard`, `InfoBox`).
- Leia antes os tokens e componentes do repo (`globals.css`, `tailwind.config.*`, `components/ui/`) e estenda-os; nunca crie conjunto paralelo. Token novo ou alterado: `references/tokens.md`.
- Decida o artefato de assinatura antes das seções (seção Assinatura de `references/visual.md`).
- Pronto quando todo token e componente usado já existia no repo ou foi estendido dele.

## 4. SELF-CHECK (antes de encerrar todo turno que criou ou editou arquivo de UI)
- Revisão ou refatoração: rode este passo primeiro e registre os achados; escreva o PRE-FLIGHT da tela como ela deve ficar; corrija na ordem estrutura (cards, bordas) -> ações e densidade -> cor -> tokens -> copy -> motion; pule o passo 2 se dado real já flui.
- Gate: `python3 S/scripts/slop_scan.py` lê as linhas novas do git. Em revisão, refatoração, fora de git ou em `.js`/`.ts` que monta UI, passe os arquivos. `FALHA` (exit 1): corrija e rode de novo | `REVISE`: corrija ou mantenha com motivo | exit 2: o gate não rodou, conserte o comando. `reveal de entrada` sai como `REVISE`: o gate não distingue dado que chegou e se constrói no lugar (permitido) de conteúdo do 1º payload escondido (regra absoluta 1). Julgue.
- Escolha legítima fica com `BRIEF: <direção>` ou `motivo: <porquê>` em comentário na mesma linha. Controle que se move e botão apagado só passam com `BRIEF:`.
- Prova de âncora, quando houver navegador: injete `S/scripts/anchor_probe.js`. Em cada viewport (1 estreito e 1 largo), com a tela carregada, rode `__ancora.foto()`, passe por hover, press, carga, erro, sucesso e rollback, e rode `__ancora.confere()` até o `resumo` dar `FALHA 0`; se o resumo trouxer `iframes fora da medida`, declare o iframe não verificado. Dê `data-ancora` ao controle cujo rótulo muda. Sem navegador, declare "âncora não verificada".
- Prova de fases, quando houver navegador: `references/fases.md`, seção 6 (`S/scripts/fase_probe.js`, `__fase.confere()` até `FALHA 0`). Sem navegador, declare "fases não verificadas".
- Varra os tells de `references/tells-c-t-w-k.md` e `references/tells-l-m-x.md` e rode os testes de alma de `references/premium.md` (Adding Soul); corrija cada falha.
- Confirme: PRE-FLIGHT cumprido | todo estado renderiza das fixtures e nenhum backend nasceu antes da aprovação | 1 próximo passo com halo por viewport | nenhum controle muda de posição | toda região sem dado no 1º paint nasce como fantasma |
  nenhuma mudança visual de ação espera a rede | todo fim de fluxo nomeia o resultado e a ação seguinte |
  foco visível | todo botão de ação tem família e fases | nenhum botão apagado, `ghost` ou com `disabled` nativo | nada aparece nem some em 1 quadro.
- Feche com `SELF-CHECK: pass` + a linha de resumo do gate + o estado da prova de âncora e da prova de fases, ou com as linhas que falharam.

## Armadilhas (vistas em ensaio desta skill)
- A prova de âncora rodada em 1 viewport aprovou uma tela que deslocava o botão a 390 px: uma coluna de grid `auto` cedeu 3 px. Use `minmax(0, 1fr)`.
- Um fantasma de 18 px virou mensagem de erro de 54,6 px e empurrou o botão 16,4 px: reserve a altura do maior estado.
- `--virtual-time-budget` do Chrome headless congela `requestAnimationFrame`: o número que anda fica no valor antigo. Prove em tempo real.
- O gate acusa escolha legítima de marca: marque `BRIEF:` em vez de contorcer o código.
- Um agente declarou `FALHA 0` em estado que não testou: a prova só vale nos viewports e estados em que rodou.
