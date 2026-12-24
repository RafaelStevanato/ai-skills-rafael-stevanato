# UI Automation por COM (leia para sondar um controle com HWND próprio sem biblioteca)
| Situação | Ação |
|---|---|
| Controle Win32 já identificado | Execute a consulta abaixo em outro processo. Passe o HWND do controle e o PID confirmado. A consulta não altera o controle. |
| Apenas janela hospedeira | Use ElementFromHandle como raiz. Localize o descendente conforme UIA em `automacao.md`. O padrão da raiz não descreve os filhos. |
| Padrão indisponível | Trate ponteiro nulo como ausência mesmo com HRESULT de sucesso. Não chame métodos nesse ponteiro. |
| Evento na própria GUI | Evite consultar a própria interface na thread que a atende. Veja [threads e UIA](https://learn.microsoft.com/windows/win32/winauto/uiauto-threading). |

## Consulta
- Restrinja estes índices às interfaces [IUIAutomation](https://learn.microsoft.com/windows/win32/api/uiautomationclient/nn-uiautomationclient-iuiautomation) e [IUIAutomationElement](https://learn.microsoft.com/windows/win32/api/uiautomationclient/nn-uiautomationclient-iuiautomationelement).
- Consulte Value com `TemPadrao(campo, pid, 10002)` ou Invoke com `TemPadrao(botao, pid, 10000)`. Capture falhas de COM no chamador para distinguir erro de padrão ausente.
- Deixe o AHK gerenciar o objeto COM criado por `ComObject`. Libere uma vez cada referência recebida em ponteiro bruto.

```ahk
TemPadrao(controle, pid, id) {
    if WinGetPID(controle) != pid
        throw TargetError("O controle mudou de processo")
    uia := ComObject("{FF48DBA4-60EF-4201-AA87-54103EEF594E}", "{30CBE57D-D9D0-452A-AB13-7AC5AC4825EE}")
    ComCall(6, uia, "Ptr", controle, "Ptr*", &elemento := 0)
    if !elemento
        throw TargetError("Elemento indisponível")
    try {
        ComCall(16, elemento, "Int", id, "Ptr*", &padrao := 0)
        if !padrao
            return false
        ObjRelease(padrao)
        return true
    } finally ObjRelease(elemento)
}
```
