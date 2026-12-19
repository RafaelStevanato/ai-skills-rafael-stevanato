#Requires AutoHotkey v2.0
#SingleInstance Force

ToolTip "Aponte para o controle. Leitura em 3 segundos."
Sleep 3000
ToolTip()
MouseGetPos , , &hwnd, &controle
try {
    if !hwnd
        throw TargetError("Sem janela")
    dados := "ahk_exe " WinGetProcessName(hwnd) "`nahk_class " WinGetClass(hwnd)
    dados .= "`nClassNN: " (controle ? controle : "não identificado")
    MsgBox dados, "Alvo sob o ponteiro"
} catch TargetError, OSError {
    MsgBox "Janela indisponível. Aponte para uma janela aberta e tente de novo."
}
