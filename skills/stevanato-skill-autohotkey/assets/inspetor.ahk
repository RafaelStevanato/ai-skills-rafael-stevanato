#Requires AutoHotkey v2.0
#SingleInstance Off
#NoTrayIcon

try {
    if A_Args.Length {
        alvo := Integer(A_Args[1])
        hwnd := DllCall("GetAncestor", "Ptr", alvo, "UInt", 2, "Ptr")
        controle := alvo != hwnd ? alvo : 0
    } else {
        ToolTip "Aponte para o controle. Leitura em 3 segundos."
        Sleep 3000
        ToolTip()
        MouseGetPos , , &hwnd, &controle, 2
    }
    if !hwnd
        throw TargetError("Sem janela")
    pid := WinGetPID(hwnd)
    WinGetClientPos(,, &largura, &altura, hwnd)
    dpi := 0
    try dpi := DllCall("GetDpiForWindow", "Ptr", hwnd, "UInt")
    dados := "ahk_exe " WinGetProcessName(hwnd) "`nahk_class " WinGetClass(hwnd)
    dados .= "`nClassNN: " (controle ? ControlGetClassNN(controle, hwnd) : "não identificado")
    dados .= "`nPID " pid " | HWND " hwnd " | Cliente " largura "x" altura
    dados .= "`nDPI da janela " (dpi ? dpi : "indisponível") " | Sistema " A_ScreenDPI
    dados .= "`nIntegridade (RID) do script " Integridade(ProcessExist()) " | Alvo " Integridade(pid)
    if WinGetPID(hwnd) != pid
        throw TargetError("Janela substituída")
    codigo := 0
} catch Error {
    dados := "Janela indisponível. Aponte para uma janela aberta e tente de novo."
    codigo := 1
}
if A_Args.Length
    FileAppend dados "`n", "*", "UTF-8"
else
    MsgBox dados, "Alvo sob o ponteiro"
ExitApp codigo

Integridade(pid) {
    processo := DllCall("OpenProcess", "UInt", 0x1000, "Int", 0, "UInt", pid, "Ptr")
    if !processo
        return "indisponível"
    try {
        if !DllCall("Advapi32\OpenProcessToken", "Ptr", processo, "UInt", 8, "Ptr*", &token := 0)
            return "indisponível"
        try {
            ; invariante: TokenIntegrityLevel contém um SID obrigatório com uma subautoridade.
            info := Buffer(64)
            if !DllCall("Advapi32\GetTokenInformation", "Ptr", token, "Int", 25, "Ptr", info, "UInt", info.Size, "UInt*", &usado := 0)
                return "indisponível"
            sid := NumGet(info, 0, "Ptr")
            rid := DllCall("Advapi32\GetSidSubAuthority", "Ptr", sid, "UInt", 0, "Ptr")
            return NumGet(rid, 0, "UInt")
        } finally DllCall("CloseHandle", "Ptr", token)
    } finally DllCall("CloseHandle", "Ptr", processo)
}
