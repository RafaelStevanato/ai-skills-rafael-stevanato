# O padrão em egui, Tauri e Android (leia a seção da plataforma antes de portar)
Porte regra, medida e tom, nunca o CSS. Gere os tons com `python3 "S/scripts/tons.py" COR` e guarde-os em um só arquivo de tema. As medidas são em ponto lógico: px no CSS, ponto no egui, dp e sp no Android.
## Toda plataforma nativa
- Mantenha igual: lugares, linhas da ficha, uma ação principal, dez cores, fases da barra, aviso com Desfazer, dez sons e ficha Aparência.
- Adapte ao sistema: tecla de voltar, menu de contexto, escala de letra, alto contraste, movimento reduzido, bandeja e notificação.
- Tarefa longa que acaba com a janela fora de foco pede atenção na barra de tarefas ou em notificação. Mostre o aviso quando a pessoa voltar.
- Teste cada tela com letra e escala maiores antes de aprovar. Prove as peças em uma tela de amostra, com dado fixo e sem abrir dispositivo real.
## egui (Windows)
- Pinte o céu uma vez por quadro no fundo da janela, em malha de dois triângulos com cor por vértice. Some ruído de meio tom para não listrar.
- O egui não desfoca o que está atrás. Desenhe a onda em textura pequena, desfoque-a na CPU ou no wgpu e pinte o recorte dentro da ficha. Sem isso, use a ficha a 80% e nada atrás de texto.
- Ficha: `Frame` com raio 22, margem 20 por 10, fio de 7% e uma linha clara no alto. Sombra curta, sem `Shadow` colorida.
- Anime com `ctx.animate_value_with_time` ou mola própria sem passar do alvo. Peça novo quadro só enquanto houver movimento. Sem foco ou escondida, a janela não repinta.
- Anel: trace a borda em dois arcos a partir do alto, do valor 0 a 1. Reserve 5 pontos em volta para ele não cortar.
- Todo controle nasce de `ui.allocate_response` com 44 de altura e `widget_info` com nome, papel e estado. Desenho menor que o alvo é permitido.
- Lista no lugar, menu e aviso vão em `Area` com `Order::Foreground`, com uma pilha única para o `Esc`.
- Carregue a fonte com pesos 450 e 650 e texto com gama linear. Meça cada linha em 100, 125, 150 e 200% de escala.
- Prefira a moldura do sistema. Se a barra de título for própria, ela segue o tema, preserva arrastar, dois cliques, encaixe do Windows e os três botões do sistema.
- Janela abaixo de 760: destinos embaixo e faixa de 48 no alto.
- Compilação, bandeja e instalador: roteiro Rust Windows de `stevanato-skill-code`.
## Tauri
- Copie o kit web. O WebView2 aceita desfoque, `popover`, `dialog` e `@property`.
- Ponha `data-tauri-drag-region` na régua, fora dos controles. O kit aceita janela a partir de 360 de largura.
- Troque `Alt+número` por `Ctrl+número` e acrescente `Ctrl+Tab`. Bloqueie recarregar, zoom do navegador e menu de contexto padrão, mas ofereça os seus.
- Guarde preferência no Rust quando outra janela ou o início do sistema precisar dela. Aplique tema e cor antes de mostrar a janela.
- Comando demorado devolve andamento por evento, e a barra mostra esse número. Pause a onda com a janela escondida.
- Mantenha CSP fechada: nada de script remoto, fonte remota nem `innerHTML` com dado do usuário.
## Android (Views e Compose)
- Barra inferior com alvo de 48 dp, desenho de disco de até 58 dp no destino central e recuo da área do sistema. O gesto de voltar fecha uma camada por vez, na mesma ordem do `Esc`.
- Ficha opaca: em Views não há desfoque barato. Use fio de 1 dp a 8% e uma linha de luz no alto a 22%. Compose só desfoca por `RenderEffect` a partir da API 31, com a mesma placa opaca de reserva.
- Linha de 50 dp, nome em 16 sp, corpo 15 sp e apoio 13 sp. Nada abaixo de 12 sp. A linha cresce com letra de 200%, sem altura fixa.
- Chave, trilho e faixa têm as medidas do kit. O toque no número volta ao valor de fábrica, com Desfazer.
- Folha sobe de baixo, com alça, e fecha por arraste, voltar e botão. Em tela larga, ela fica à direita.
- Botão principal ocupa a largura no alcance do polegar. O anel corre nela durante o toque. Barra e fases são iguais.
- Defina `contentDescription`, `stateDescription`, papel e ordem do TalkBack. Agrupe a linha em um só foco.
- Leia `ANIMATOR_DURATION_SCALE`: em zero, corte a animação e pare o fundo. Siga o modo silencioso e o Não perturbe. Use a resposta tátil do sistema só em ligar, desligar e concluir.
- Pare o fundo em bateria fraca, tela apagada e outra janela em foco. Limite a 30 quadros por segundo.
- Dispense a Central quando os ajustes cabem em uma página.
- Widget, relógio e notificação seguem o desenho do sistema e levam só tom, letra e palavra do padrão.
