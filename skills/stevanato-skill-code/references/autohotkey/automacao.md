# AUTOMATIZAR: rotina de desktop com parada (leia antes de criar ou editar uma ação)
1. **Ligue o gatilho à ação.**
   - Use hotkey para comando, hotstring para expansão e `SetTimer` para intervalo.
   - Aplique Hotkey em `armadilhas.md` a atalhos locais. Mantenha `#HotIf` rápido e sem efeitos. Revalide o alvo dentro do callback.
   - Para disparar ao soltar, use `Up`. Para conter autorrepetição com uma thread por hotkey, use `KeyWait` com prazo e aborte se a tecla continuar pressionada.
   - Para tecla que muda entre ABNT2 e outro layout, confira VK e SC no KeyHistory. Use SC para posição física e texto literal para caracteres.
   - Para texto fixo com símbolos, use hotstring em modo texto, como `:T:;soma::1+1=2`.
   - Bandeja sem GUI = padrão para ações rápidas; abra `gui.md` só se a ação exigir formulário, escolha ou acompanhamento; motivo: evite roubar o foco do alvo.
   - Em rotina residente, limite `A_TrayMenu` a comandos úteis e mantenha a saída acessível.
   - Use `ToolTip` temporário para estado local ou `TrayTip` para conclusão em segundo plano.
   - Pronto quando cada gatilho define o contexto, a ação e a forma de interrompê-la.
2. **Execute no menor degrau suficiente.**
   - Em CLI, confira o código de saída e o artefato esperado antes de continuar. Para argumentos ou espera, consulte Processos abaixo.
   - Para Excel, Word ou Outlook clássico, confirme o servidor COM disponível e identifique o documento ou item pela chave do pedido.
   - Instância nova com `ComObject` = padrão; use `ComObjActive` só para sessão aberta identificada; motivo: preserve o trabalho em curso.
   - Feche apenas objetos que a rotina criou.
   - Para Explorer ou execução de comandos via COM, verifique `Shell.Application` ou `WScript.Shell`.
   - Para janela, filtre `WinGetList` pelos seletores observados e recuse zero ou múltiplos resultados.
   - Fixe o HWND da execução. Confira PID, classe e controle antes de cada efeito. Se a janela sumir ou o controle for recriado, descarte os identificadores e resolva o alvo de novo.
   - Para controle nativo ou mensagem, consulte Win32 abaixo. Para contêiner sem controle acionável, siga UIA.
   - Pronto quando cada ação tem um destino único e um sinal de conclusão que independe do envio do comando.
3. **Limite a repetição.**
   - Em cada ciclo, confira cancelamento, prazo e alvo antes de emitir nova entrada.
   - Para ciclos com entrada sintética, aplique a linha Repetição de `armadilhas.md`.
   - Impeça reentrada enquanto a operação anterior estiver pendente. Libere a trava em `finally`. Para timer, aplique Callback de `armadilhas.md`.
   - Pronto quando o caminho crítico confirma o efeito e a parada impede a próxima ação sem deixar teclas pressionadas.

## Processos
- Passe o caminho absoluto do executável e delimite cada caminho com aspas, como em `Run('"' exe '" "' arquivo '"', pasta, , &pid)`. Use o formato de argumentos da ferramenta. Evite concatenar entrada externa em comandos de shell.
- Use `RunWait` só se puder esperar a saída. Com prazo, use `Run` e `ProcessWaitClose(pid, segundos)` para um processo identificado. Zero indica encerramento, PID indica prazo esgotado. Confira o efeito antes de repetir.
- Se abrir um documento, atalho ou app de instância única, trate PID vazio ou de processo intermediário como inconclusivo. Localize o documento ou a janela final.
- Em filho sem stdout redirecionado, `FileAppend` para `"*"` falhou com OSError 6. Redirecione a saída no chamador ou passe um arquivo de resultado exclusivo no perfil.

## Win32
- Resolva `campo := ControlGetHwnd("Edit1", hwnd)` só após confirmar o ClassNN. Use `ControlSetText(texto, campo)` e confira `ControlGetText(campo) == texto`. Verifique também se o aplicativo aceitou a alteração.
- Em botão identificado, tente `ControlClick(botao,,,,, "NA")` para evitar ativação. Confirme a transição esperada. Se não houver confirmação, verifique o estado antes de repetir ou mudar de mecanismo.
- Para mensagem documentada, use `SendMessage` com Timeout positivo em milissegundos se precisar da resposta ou `PostMessage` se puder conferir o efeito depois.
- Em um Edit, `SendMessage(0xE,,,,campo,,,,200)` consultou WM_GETTEXTLENGTH. Capture `TimeoutError`. Zero no parâmetro Timeout espera indefinidamente.
- Não passe endereços locais em mensagens privadas para outro processo. Prefira a API documentada pelo aplicativo.

## UIA
- Inspecione a árvore acessível com Accessibility Insights ou cliente UIA disponível. Limite a busca ao ancestral do alvo e combine AutomationId e ControlType. Recuse múltiplos candidatos.
- Verifique se o elemento está habilitado e expõe o padrão. Use Value em campo editável, Invoke para ação, Toggle para alternância e SelectionItem para seleção. Releia o estado após a chamada.
- Se o elemento expirar, consulte a árvore novamente antes de agir. Se o HWND representar só o contêiner, busque descendentes na árvore.
- Sem biblioteca ou se o provedor não anunciar padrões, consulte `uia.md` para verificar o controle via COM nativo.
- No ensaio com os mesmos HWNDs, o cliente .NET viu dois Pane sem padrões. O cliente COM nativo identificou Edit com Value e Button com Invoke. Confira o provedor antes de cair em coordenadas.
