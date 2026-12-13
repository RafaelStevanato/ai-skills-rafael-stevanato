# BUILD (leia antes de criar, alterar ou revisar código de interface)

## 1. PRE-FLIGHT
- Em redesign, identifique o fluxo atual, componentes compartilhados e estados antes de trocar a aparência. Registre uma referência de cada superfície que deve manter fidelidade.
- Em tela nova de app, use `references/produto.md`. Em tela nova de marca, comece pela assinatura em `references/premium.md`.
- Em edição pontual, siga o mapa do `SKILL.md` pelo alvo da mudança. Confira choques entre estilos globais e conteúdo especializado.
- Defina o plano antes da primeira edição. Use os campos abaixo para tomar decisões de implementação. Apresente ao usuário apenas as escolhas que afetem o resultado.

| Campo | Decisão verificável |
|---|---|
| `goal` e `primary` | Uma tarefa e uma ação principal na tela |
| `top20` | Duas ou três ações que ficam ao alcance imediato |
| `density` e `structure` | Densidade de leitura e função de cada superfície em `references/visual.md` |
| `nav` e `anchors` | Destinos no celular e no desktop, posição dos controles e retorno |
| `signature` | Artefato do produto que orienta a ação ou identifica a marca |
| `ghost` e `peak` | Regiões sem dados e momento em que o avanço se confirma |
| `families` e `phases` | Cor, ícone e resposta de cada ação local ou operação |
| `original` | O que precisa continuar fiel à fonte durante a tarefa |

- Pronto quando cada campo aplicável orienta uma decisão e o usuário consegue chegar ao objetivo e voltar.

## 2. Mock-first (tela nova)
- Fixtures tipadas em 1 arquivo ao lado da feature (`<feature>.mock.ts`, ou a extensão da stack), no formato da resposta planejada da API.
- Valor verossímil de domínio: nome, preço, data e ID plausíveis. Nunca `Lorem ipsum`, `John Doe`, `Item 1`, `$99`. Dado de fixture não é métrica inventada: esse ban vale para copy.
- Linhas de borda: nome de 60 caracteres | zero | número de 7 dígitos | campo opcional ausente | erro.
- Renderize das fixtures os estados loading, empty, error, partial, success e overflow.
- Zero schema, migração, endpoint ou fetch real antes de o usuário aprovar a UI.
- Pronto quando cada estado renderiza com zero chamada de rede.

## 3. Construa
- Reuse o fluxo real e os dados disponíveis. Aplique a mudança no controle ou token compartilhado que originou o problema.
- Desenhe a versão estreita, depois a larga. Preserve a semântica da ação. Para percursos, implemente a matriz de gestos de `references/trilha.md`.
- Nomeie os componentes pela tarefa. Prefira `InvoiceRow`, `UsageMeter` ou `InviteMemberForm` a `FeatureCard`, `StatCard` ou `InfoBox`. Diferencie o que só navega, o que mostra detalhes e o que executa trabalho antes de ligar fases e efeitos.
- Aplique `references/dopamina.md` aos controles de toda a área alterada. Defina foco, toque, hover, pressão e movimento reduzido no mesmo lugar.
- Pronto quando cada ação alcança o destino previsto e o conteúdo especializado conserva os elementos de `original`.

## 4. SELF-CHECK
- Execute `python3 "S/scripts/slop_scan.py"` no diff. Em revisão ou arquivo fora do diff, passe o caminho. Use `--hook` só conforme `references/hooks.md`.
- Exit 2 indica falha de execução. Corrija cada `FALHA` e rode de novo. Decida cada `REVISE` pela evidência visual. Movimento do alvo e botão apagado só admitem `BRIEF:`.
- Compare a tela com os dois catálogos de sinais do `SKILL.md` e os pares de `references/premium.md`. Verifique a tarefa antes de acrescentar ornamento.
- Para app, faça a conferência de `references/produto.md` no fluxo alterado. Em edição pontual, limite o percurso ao gesto e ao retorno afetados.
- Com navegador, injete `S/scripts/anchor_probe.js` em uma tela estreita e uma larga. Aplique `data-ancora` ao controle cujo rótulo varia.
- Na mesma rolagem, use `__ancora.foto()` antes de hover, pressão, carga, erro, sucesso e reversão aplicáveis. Confira `__ancora.confere()` após o gesto. Registre iframes fora da medição.
- Para ações com fases, siga a prova de `references/fases.md`, seção 6. Para prévia local, confirme o estado visível e a ausência de navegação prematura.
- Pronto quando o gate e as provas aplicáveis registram `FALHA 0`, o foco volta ao alvo e o layout continua legível nos temas testados. Sem navegador, registre `âncora não verificada` e `fases não verificadas` onde couber.

## Armadilhas (vistas em ensaio desta skill)
- A prova de âncora rodada em 1 viewport aprovou uma tela que deslocava o botão a 390 px: uma coluna de grid `auto` cedeu 3 px. Use `minmax(0, 1fr)`.
- Um fantasma de 18 px virou mensagem de erro de 54,6 px e empurrou o botão 16,4 px: reserve a altura do maior estado.
- `--virtual-time-budget` do Chrome headless congela `requestAnimationFrame`: o número que anda fica no valor antigo. Prove em tempo real.
- O gate acusa escolha legítima de marca: marque `BRIEF:` em vez de contorcer o código.
- Um agente declarou `FALHA 0` em estado que não testou: a prova só vale nos viewports e estados em que rodou.
