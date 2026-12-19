# BUILD (leia antes de criar, alterar ou revisar UI)
## Contrato de BUILD e SYSTEM
- Slop Index = 0. Exceção só com `BRIEF:` ou `motivo:` na mesma linha. Controle que se move, botão apagado e `disabled` nativo só com `BRIEF:`.
- Bana gradiente roxo/azul em qualquer lugar. Em botão, texto ou hero, bana todo gradiente de 2 paradas. Vete glassmorphism sem fundo complexo, em movimento ou muito texturizado por baixo.
- Vete eyebrow, pill decorativa, bento grid decorativo ou simétrico (célula sem função distinta), card em cada elemento e emoji Unicode. Ícone de biblioteca só em controle utilitário de até `32px`.
- Vete metadado falso, métrica inventada, pontuação final decorativa em título, travessão (`U+2014`) e meia-risca (`U+2013`) em título ou corpo.
- Bana Unleash, Unlock, Supercharge, Elevate, Seamless, Seamlessly, Leverage, Dive In, Tapestry, Next-generation e Next-level em placeholder, título e descrição de feature.
- Responda no mesmo quadro (`< 16ms`). Antecipe só o que puder reverter. Em erro, restaure a escolha. Reserve a carga fantasma no destino desde o 1º paint sem dado. Nunca abra spinner de tela inteira, toast, modal, popover ou tooltip por conta do sistema.
- Anime `transform` e `opacity`, nunca o layout. Aceite transição em cor, fundo, borda e sombra. Use mola e compressão tátil `scale(0.97)` apenas em `:active`. Respeite `prefers-reduced-motion` e o ajuste do produto.
- Nada em 1 quadro: entre e saia por `opacity` em tempo de token, nunca por montagem, `display` ou corte. Navegação e filtro trocam a visão no mesmo frame.
- Reprove botão que muda X, Y ou Z na mesma rolagem, perde cor ou ícone da família ou falha nas fases. Preserve atalhos por coordenada fixa. No EVALUATE isso não muda a nota.
- Diferencie prévia, navegação e operação. Nunca atrase a rota. Só a operação usa `carga -> feito -> assenta` no botão, com `espera` antes se abrir superfície. Dentro dele admita `clip-path`, traço do aro e contorno do pulso.

## 1. PRE-FLIGHT
- Curto: 1 componente existente, sem mudar fluxo, assinatura, tokens compartilhados nem vizinhos. Leia Contrato, PRE-FLIGHT, passos 3 e 4 e só os temas tocados do Mapa em lote. Dúvida ou efeito externo -> completo. Confira choques entre estilos globais e conteúdo especializado.
- Só recusa de ação com módulo pronto e visual intacto: `references/botoes.md` §§1-2, `references/fases.md` §§1,4-6, `references/interacao.md` em Alvo e foco e `references/dopamina.md` em Mesmo frame, faixa de status, Botão fixo e Movimento.
- Completo (tela ou componente novo, revisão ou refatoração). Em app, use a navegação do Exams em `references/produto.md`. Em marca, pela assinatura de `references/premium.md`. Leia visual, interação, copy e dopamina pelos temas aplicáveis. Com operação, leia fases e botões.
- Em redesign, identifique o fluxo atual, componentes compartilhados e estados antes de trocar a aparência. Registre uma referência de cada superfície que deve manter fidelidade.
- Em revisão ou refatoração, faça o passo 4 primeiro e registre os achados. Planeje a tela corrigida. Corrija na ordem estrutura (cards, bordas) -> ações e densidade -> cor -> tokens -> copy -> motion. Pule o passo 2 se dado real já flui.
- Defina o plano antes da primeira edição. Use os campos abaixo para tomar decisões de implementação. Apresente ao usuário apenas as escolhas que afetem o resultado.

| Campo | Decisão verificável |
|---|---|
| `goal` e `primary` | Uma tarefa e uma ação principal na tela |
| `top20` | Duas ou três ações que ficam ao alcance imediato |
| `density` e `structure` | Densidade de leitura e função de cada card conforme `references/visual.md` |
| `nav` e `anchors` | Destinos no celular e desktop, retorno e regiões fixas ou vãos que ancoram controles |
| `signature` | Artefato S1 que orienta a ação ou identifica a marca. Defina ponto de vista e referência fora do nicho |
| `ghost` e `peak` | Regiões sem dados e momento em que o avanço se confirma |
| `families` e `phases` | Cor, ícone e resposta de cada ação local ou operação, ritmo curto ou longo e destino do efeito |
| `original` | O que precisa continuar fiel à fonte durante a tarefa |

- Pronto quando cada campo aplicável orienta uma decisão e o usuário consegue chegar ao objetivo e voltar.

### Mapa (aplique cada regra do tema)
| Se alterar | Leia |
|---|---|
| Caminho sequencial, balão, retomada ou prévia por toque | `references/trilha.md` |
| Aparência, hierarquia, borda, cor, ícone, sombra, assinatura | `references/visual.md` |
| Ações, tabela, formulário, foco, navegação, prova, simulado, fluxo | seção correspondente de `references/interacao.md` |
| Rótulo, CTA, erro, estado vazio ou outro texto visível | `references/copy.md` |
| Hover, estímulo, carga, feedback, posição de controle, animação ou progresso | `references/dopamina.md` |
| Botão de ação, carga, confirmação, diálogo ou feedback de ação | `references/fases.md` |
| Família, cor, ícone, vão, estado inválido, ação de linha ou exclusão | `references/botoes.md` |
| Fases do zero, porte do molde ou salto de 1 quadro | `references/fases-armadilhas.md` por sintoma |
| Tema claro ou OLED, token, `globals.css`, `tailwind.config.*`, `components/ui/*` | `references/tokens.md` |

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
- Derive componente do domínio e da tarefa, nunca de template. Nomeie por substantivo de domínio ou tarefa (`InvoiceRow`, `UsageMeter`, `InviteMemberForm`), nunca por forma (`FeatureCard`, `StatCard`, `InfoBox`).
- Leia antes os tokens e componentes do repo (`globals.css`, `tailwind.config.*`, `components/ui/`) e estenda-os; nunca crie conjunto paralelo. Token novo ou alterado: `references/tokens.md`.
- Aplique `references/dopamina.md` aos controles de toda a área alterada. Defina foco, toque, hover, pressão e movimento reduzido no mesmo lugar.
- Em tela nova, decida o artefato de assinatura antes das seções (seção Assinatura de `references/visual.md`).
- Pronto quando cada ação chega ao destino, o conteúdo preserva `original` e todo token e componente estende o padrão do projeto.

## 4. SELF-CHECK (todo turno com criação ou edição de UI)
- Rode `python3 "S/scripts/slop_scan.py"` uma vez no fecho para as linhas novas do git. Em revisão, refatoração, fora de git ou `.js`/`.ts` que monta UI, passe os arquivos (`slop_scan.py [ARQUIVO|PASTA...]`).
- Corrija `FALHA` (exit 1) ou o comando (exit 2). Leia também stderr. Corrija cada `REVISE` ou justifique (`motivo: <porquê>`). Se houver `+N achados`, restrinja o lote por arquivo e confira os restantes.
- Julgue `reveal de entrada`: dado tardio construído no lugar passa, conteúdo do 1º payload escondido viola M1. O gate não vê excesso de cards, hierarquia fraca ou salto em runtime.
- Para app, faça a conferência de `references/produto.md` no fluxo alterado. Em edição pontual, limite o percurso ao gesto e ao retorno afetados.
- Com navegador, injete `S/scripts/anchor_probe.js` em 1 viewport estreito e 1 largo. Rode `__ancora.foto()` após carregar. Na mesma rolagem, exercite hover, press, carga, erro, sucesso e rollback. Rode `__ancora.confere()`. Exija `FALHA 0` no `resumo`.
- Use `data-ancora` se o rótulo muda. Declare iframe não verificado se aparecer `iframes fora da medida`. Mesmo `transform` sem mudança de layout desloca a caixa de clique no hover com `translate`.
- Prove as fases das operações no mesmo ciclo (`references/fases.md` §6). Em prévia, confira o estado visível sem navegar. Sem navegador, declare "âncora não verificada" e "fases não verificadas" onde couber.
- Varra C/T/W/K em `references/tells-c-t-w-k.md` e L/M/X em `references/tells-l-m-x.md`. Curto: filtre todos os eixos afetados, incluindo M e X para estado de ação (`rg '^\| (M|X)[0-9]+ '`). Amplie ao primeiro efeito colateral.
- Completo: confira os 98 tells. Com EVALUATE, faça uma só varredura com prova para os dois modos. Sempre rode os 8 testes de `references/premium.md` (`rg "^Teste de alma:"`). Em falha, leia o eixo de Adding Soul. Zero tell com S1-S7 fracos ainda é slop.
- Confira PRE-FLIGHT, fixtures, aprovação antes de backend, foco visível de volta ao alvo, temas, 1 próximo passo por viewport, halo só se útil, fim de fluxo com resultado e próxima ação, contrato e 6 regras absolutas.
- Corrija cada falha e repita só a prova afetada. Após 2 tentativas sem avanço, pare e informe as linhas e provas pendentes. Nunca aprove estado não exercitado.
- Após os testes, siga a política de publicação do `AGENTS.md` do projeto até a verificação em produção. Não reconfirme uma publicação já autorizada.
- Feche com `SELF-CHECK: pass` + a linha de resumo do gate + o estado da prova de âncora e da prova de fases, ou com as linhas que falharam.

## Armadilhas (vistas em ensaio desta skill)
- A prova de âncora rodada em 1 viewport aprovou uma tela que deslocava o botão a 390 px: uma coluna de grid `auto` cedeu 3 px. Use `minmax(0, 1fr)`.
- Um fantasma de 18 px virou mensagem de erro de 54,6 px e empurrou o botão 16,4 px: reserve a altura do maior estado.
- `--virtual-time-budget` do Chrome headless congela `requestAnimationFrame`: o número que anda fica no valor antigo. Prove em tempo real.
- O gate acusa escolha legítima de marca: marque `BRIEF:` em vez de contorcer o código.
- Um agente declarou `FALHA 0` em estado que não testou: a prova só vale nos viewports e estados em que rodou.

## Manutenção
- Com aprovação, `--hook` segue `references/hooks.md`.
- Testes: `python3 -B "S/scripts/test_slop_scan.py"` imprime `ok N`. Abra `anchor_probe.test.html` e `fase_probe.test.html` no navegador e leia `ok N` no título.
