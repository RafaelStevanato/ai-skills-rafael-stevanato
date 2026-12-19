# Falhas do AutoHotkey v2 (leia quando escolher um mecanismo ou investigar um sintoma)
## Armadilhas
| Chave | Falha e mecanismo | Correção |
|---|---|---|
| Versão | Sem diretiva, o launcher infere v1 ou v2 pela sintaxe e pode pedir confirmação ou abrir o interpretador errado. | Inicie com `#Requires AutoHotkey v2.0` e `#SingleInstance Force` em linhas separadas. |
| Acentos | O v2 lê código sem BOM como UTF-8 por padrão. Um `.ahk` em ANSI pode corromper acentos de GUI e hotstrings. | Salve em UTF-8 e confira um texto acentuado no destino. |
| UAC | O Windows pode ignorar teclas e cliques de um processo comum em janela elevada sem avisar. | Compare os níveis de integridade. Prefira ambos sem elevação e informe se o alvo exige privilégios. |
| Foco | `WinWait` e `WinWaitActive` sem Timeout podem bloquear a thread indefinidamente. | Passe Timeout em segundos nas duas esperas. Se precisar de foco, use `WinActivate(hwnd)` e aborte se `WinWaitActive(hwnd, , 3)` retornar 0. |
| UIA | Electron, UWP, Chromium, WinUI e o novo Bloco de Notas do Windows 11 podem expor só um contêiner Win32. | Inspecione a árvore com Accessibility Insights. Identifique o elemento por ancestral, AutomationId e ControlType. Use o padrão disponível, como Invoke ou Value, via UIA e confira a mudança. |
| Hotkey | Sem escopo, o atalho também dispara em outros aplicativos. | Limite hotkeys e hotstrings locais com `#HotIf WinActive(seletor)` e encerre o bloco com `#HotIf` vazio. |
| Repetição | Uma sequência de entrada pode impedir a troca de foco e tornar a parada local inacessível. | Defina uma hotkey de emergência fora do contexto local antes de iniciar o ciclo. Em `finally`, solte as teclas que a rotina reteve. |
| Texto | `Send` interpreta `+^!#` e chaves `{}` como sintaxe de teclado. | Use `SendInput("{Text}" texto)` para conteúdo literal e confira o foco imediatamente antes do envio. |
| Colagem | Sem cópia de segurança, a escrita apaga formatos anteriores. Sem limpar, `ClipWait` pode aceitar o texto antigo. | Salve `salvo := ClipboardAll()`. Limpe `A_Clipboard` e produza o texto. Registre `DllCall("GetClipboardSequenceNumber", "UInt")` após cada escrita própria, inclusive a limpeza. Aborte se `ClipWait(2)` falhar. Confira foco e conteúdo antes de colar e aguarde o consumo. Em `finally`, restaure `A_Clipboard := salvo` só se a sequência ainda for sua. |
| Coordenadas | O v2 inicia em `Client` para mouse e pixels, o v1 em `Window`. Omitir a origem ao chamar `CoordMode` seleciona `Screen`. | Declare `CoordMode("Mouse", "Client")` e `CoordMode("Pixel", "Client")` na inicialização. Recalibre no alvo e avise que DPI, escala e tema podem deslocar cliques ou invalidar a busca. |
| Callback | Um loop síncrono longo em evento de GUI pode congelar a janela e impedir Cancelar. | Faça uma etapa curta por disparo de `SetTimer`. Ao cancelar, marque a parada e desative o timer com `SetTimer(etapa, 0)`. Confira a marca antes de retomar a etapa interrompida. |
