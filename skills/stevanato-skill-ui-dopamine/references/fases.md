# Fases do botão: estados, cadência, peças, efeito e prova (leia quando criar ou alterar botão de ação, carga, confirmação, diálogo ou feedback de ação)
Use fases para operações com trabalho, confirmação ou resultado. Consulte `references/botoes.md` para a família e `references/fases-armadilhas.md` para erros de implementação.

## 1. Contrato de fases (atributo `data-fase` no botão; sem atributo = `parado`)
| Fase | Entra quando | O botão mostra | Fica no mínimo |
|---|---|---|---|
| `espera` | a ação abriu uma superfície e depende do operador (seletor de arquivo, card de confirmação, diálogo, menu, impressão) | aro tracejado que marcha + fôlego de luz + rótulo do que falta | enquanto a superfície está aberta; fechar sem agir volta ao repouso, sem visto |
| `carga` | o trabalho começa | botão inteiro vira barra lisa, com ícone, verbo específico no gerúndio e `aria-busy="true"` | 1 s ou até o resultado real, o que demorar mais |
| `feito` | sucesso real e barra já pintada a 100% | visto desenhado dentro do aro, cor de sucesso e rótulo do resultado | 1 s antes de redirecionar, fechar ou assentar |
| `erro` | o trabalho falhou ou a entrada foi recusada | o mesmo fecho com X, cor de erro e tremor de dentro; causa + conserto na faixa de status | 1800 ms |
| `assenta` | depois de `feito` ou de `erro` (`data-desfecho`) | a cor recolhe ao ícone, o ícone volta e, depois de `feito`, 1 pulso de contorno sai do botão | 600 ms; termina na cara de repouso |
| `nega` | clique em ação que não vale agora | tremor do ícone e do rótulo + motivo na faixa de status | 360 ms |
- Aplique `carga -> feito -> assenta -> parado` a toda ação que conclui trabalho, inclusive entrar e sair. Reserve `espera` à decisão pendente.
- Inicie a operação e o relógio juntos. Revogue o acesso no ato de sair e oculte dados protegidos. Adie só a troca visual.
- Mostre falha após o mínimo de carga, sem completar a barra nem dar visto. Não simule sucesso por tempo decorrido.
- Navegação, prévia, seleção, tema e dispensa respondem pelo próprio estado. Preserve a ação seguinte sem simular carga, gravar progresso ou exibir visto.
- Conserve o aro durante a troca. Adapte o gesto e os rótulos à ação, como “Entrando” e “Acesso liberado”. Anuncie o resultado também em botões só de ícone.
- Use `S/assets/fases/fases.js` como fonte dos tempos do molde. Entregue-os ao CSS por variável, nunca em ms cru. `fase_probe.test.html` compara os mínimos da sonda com essas constantes, descontada a tolerância da amostragem.
- Adapte o componente compartilhado da casa a este contrato. Mantenha os mesmos mínimos inclusive em `data-ritmo="curta"`.

## 2. Peças (só elas se movem; o botão não)
- Invariante: o retângulo do botão é igual em toda fase e em todo viewport (0,5 px). Peça de dentro se move por `transform`, `translate`, `opacity` e `clip-path`.
- Traceje o aro na espera, anime o arco durante a carga e feche com o visto só no sucesso.
- Preencha toda a altura do botão, sem listras ou barra separada. Preserve contraste e legibilidade em cada fase.
- Avance até 90% em 1 s com `cubic-bezier(.28,.16,.62,.68)`. Aguarde o sucesso ali. Complete os 10% finais em 160 ms ainda em `carga`.
- Marque `data-completa` na reta final do molde ou ao atingir 100% em implementações próprias. Pinte ao menos um quadro com a barra cheia antes de mostrar a confirmação. Não anuncie a animação como percentual medido.
- Abra a tinta a partir do ícone por `clip-path: circle()`. Preserve a cor da ação na barra e no visto. Use vermelho no erro de qualquer ação, inclusive nas que já usam vermelho. Siga `references/botoes.md` §1.
- Rótulos: os rótulos de todas as fases ficam empilhados na mesma célula de grid (o mais largo define o vão) e trocam por rolo de 320 ms.
- Pulso: `outline` que abre e apaga no `assenta`. Em vão apertado ou contêiner que rola, sem anel (`data-pulso="dentro"` no molde): ficam o disco que recolhe e o ícone que assenta.
- Troque peças entre 150 e 480 ms.

## 3. Onde o efeito cai
| Ação | O trabalho roda | A tela mostra |
|---|---|---|
| seletor de arquivo (anexar) | depois da escolha | botão de origem em `espera` até a escolha; depois `carga` e `feito` nele mesmo; fechar sem escolher volta ao repouso, sem visto |
| grava (criar, salvar, excluir) | no clique | fantasma do resultado no mesmo quadro; linha, contador e selo reais só junto do visto (segure o dado da tela e solte no `feito`) |
| lê ou baixa | no clique | revele o arquivo ou dado com o visto |
| cópia | no clique | confirme após o retorno da área de transferência e a barra cheia |
| prévia de marco | primeiro toque ou foco | balão local imediato. Abra a ficha só por ativação deliberada (`references/trilha.md`) |
| abre superfície (card, diálogo, menu) | quando o operador confirma | botão de origem em `espera`; carga e visto rodam no botão que executa, dentro da superfície, e ela fecha sozinha depois do visto |
- Resultado que o sistema não vê (diálogo de impressão do navegador): só `espera`, sem visto e sem rótulo que afirme o feito.

## 4. Recusa, curso e clique seguido
- Não vale agora: `aria-disabled="true"` + `title` com o motivo; o clique roda `nega` e manda o motivo à faixa de status. Nunca `disabled` nativo.
- Em curso: o próprio botão ignora o clique; o Esc não fecha a superfície e os botões de saída dela tremem (`nega`).
- Gesto repetido durante a carga (2º arquivo solto, 2º envio): 1 trava por referência + aviso na faixa de status. Nunca perda calada, nunca 2 gravações com o mesmo nome.
- Ignore ativações repetidas durante `carga` e `feito`. Preserve uma execução e uma confirmação.
- Botão que remonta em fase parte do estado visual que o anterior mostrava, nunca do repouso.

## 5. Repouso, entrada e saída
- Em repouso nenhuma peça tem animação aplicada nem camada composta: selo e fôlego em `display: none`, entrada por `@starting-style`, saída com `display` na `transition` (`allow-discrete`).
- O que uma ação cria, abre, remove ou troca (superfície, linha, frase da faixa, botões) entra e sai por `opacity`. A saída espera a animação antes de desmontar.
- Navegação e filtro ficam fora: trocam a visão no mesmo frame (`references/dopamina.md`, seção 5).
- Fantasma de ação: entra por `opacity` no quadro do gesto. A linha real toma o lugar dele sem piscar: o que o fantasma já mostrava fica cheio e só o que é novo acende.
- Diálogo e faixa de status têm altura fixa pelo maior estado: a frase que chega nunca move botão.
- Halo do próximo passo (`references/botoes.md`, seção 2): apaga e acende por fator que transiciona, nunca por corte da animação; pausa enquanto algum botão está em `espera` ou `carga`.

## 6. Molde e prova
- Molde (`assets/fases/*`) só em projeto sem botão de fases: `cp` de `S/assets/fases/fases.css` e `S/assets/fases/fases.js` para a pasta de UI; troque os tokens do cabeçalho do CSS pelos do projeto.
- Porte o JS ao framework da casa (hook, store ou componente) sem mudar atributo, ordem nem tempo. `S/assets/fases/demo.html` mostra 1 botão de cada tipo de ação.
- Injete `S/scripts/fase_probe.js`. Grave cada visão com `__fase.grava('<seletor das superfícies e das linhas>')`, sem navegar.
- Prove resposta rápida, lenta e falha. Confira quadro a quadro se o preenchimento chega às duas bordas antes do visto e só no sucesso.
- Em cada gravação: 1 ciclo de cada tipo de ação da visão, mais cancelar a superfície, erro, clique em ação que não vale e clique seguido. Espere o fim da transição de hover após o repouso e rode `__fase.confere()` até o `resumo` dar `FALHA 0`.
- Leia os achados da sonda por regra. Em `REVISE` por clique sem fase, confira se era dispensa ou resposta local visível, como o primeiro toque de uma prévia.
- Pronto quando o campo `phases` diferencia operações de gestos locais e, para operações, o probe deu `FALHA 0` em 1 viewport estreito e 1 largo.
