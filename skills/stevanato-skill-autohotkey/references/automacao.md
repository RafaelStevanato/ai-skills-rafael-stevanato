# AUTOMATIZAR: rotina de desktop com parada (leia antes de criar ou editar uma ação)
1. **Ligue o gatilho à ação.**
   - Use hotkey para comando, hotstring para expansão e `SetTimer` para intervalo.
   - Para texto fixo com símbolos, use hotstring em modo texto, como `:T:;soma::1+1=2`.
   - Bandeja sem GUI = padrão para ações rápidas; abra `gui.md` só se a ação exigir formulário, escolha ou acompanhamento; motivo: evite roubar o foco do alvo.
   - Em rotina residente, limite `A_TrayMenu` a comandos úteis e mantenha a saída acessível.
   - Use `ToolTip` temporário para estado local ou `TrayTip` para conclusão em segundo plano.
   - Pronto quando cada gatilho define o contexto, a ação e a forma de interrompê-la.
2. **Execute no menor degrau suficiente.**
   - Em CLI, confira o código de saída e o artefato esperado antes de continuar.
   - Para Excel, Word ou Outlook clássico, confirme o servidor COM disponível e identifique o documento ou item pela chave do pedido.
   - Instância nova com `ComObject` = padrão; use `ComObjActive` só para sessão aberta identificada; motivo: preserve o trabalho em curso.
   - Feche apenas objetos que a rotina criou.
   - Para Explorer ou execução de comandos via COM, verifique `Shell.Application` ou `WScript.Shell`.
   - Para janela, filtre `WinGetList` pelos seletores observados e recuse zero ou múltiplos resultados.
   - Fixe o HWND da execução e confira a identidade da janela antes de cada efeito.
   - Para mensagem documentada, use `SendMessage` com Timeout se precisar da resposta ou `PostMessage` se puder conferir o efeito depois.
   - Pronto quando cada ação tem um destino único e um sinal de conclusão que independe do envio do comando.
3. **Limite a repetição.**
   - Em cada ciclo, confira cancelamento, prazo e alvo antes de emitir nova entrada.
   - Para ciclos com entrada sintética, aplique a linha Repetição de `armadilhas.md`.
   - Impeça reentrada enquanto a operação anterior estiver pendente.
   - Pronto quando o caminho crítico confirma o efeito e a parada impede a próxima ação sem deixar teclas pressionadas.
