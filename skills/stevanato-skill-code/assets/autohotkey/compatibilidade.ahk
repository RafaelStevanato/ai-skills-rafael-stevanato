#Requires AutoHotkey v2.0
#SingleInstance Off
#NoTrayIcon

try {
    painel := Gui(, "Compatibilidade")
    campo := painel.AddEdit("w200")
    painel.Show("Hide")
    texto := "Ação +^!#{} 漢字"
    ControlSetText texto, campo.Hwnd
    if !(ControlGetText(campo.Hwnd) == texto)
        throw Error("O controle alterou o texto literal.")

    campo.GetPos(,, &logica)
    ControlGetPos(,, &medida,, campo.Hwnd)
    resultado := "AHK " A_AhkVersion " (" A_PtrSize * 8 " bits) | Windows " A_OSVersion
    resultado .= " | SO " (A_Is64bitOS ? 64 : 32) " bits | A_IsAdmin=" A_IsAdmin
    resultado .= "`nDPI do sistema=" A_ScreenDPI " | Monitores=" MonitorGetCount()
    resultado .= " | Largura Gui=" logica " | ControlGetPos=" medida
    resultado .= "`nok 1 | Texto literal preservado no Edit de teste."
    codigo := 0
} catch Error as falha {
    resultado := "Falha na linha " falha.Line ": " falha.Message
    codigo := 1
}

try FileAppend resultado "`n", "*", "UTF-8"
catch OSError
    MsgBox resultado, "Compatibilidade do AutoHotkey"
ExitApp codigo
