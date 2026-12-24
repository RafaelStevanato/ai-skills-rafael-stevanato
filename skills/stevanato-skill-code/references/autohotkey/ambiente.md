# PREPARAR: AutoHotkey no perfil do usuário (leia ao instalar, trocar de PC ou validar um script)
1. **Localize o interpretador sem elevar.**
   - Consulte `HKCU\Software\AutoHotkey` antes de `HKLM\Software\AutoHotkey`. Leia `InstallDir` e confira os executáveis em `v2`.
   - Prefira o binário compatível já instalado. Preserve o v1 de outros scripts e as associações existentes.
   - Se precisar instalar e tiver autorização, use `winget install --id AutoHotkey.AutoHotkey --exact --source winget --scope user --silent --disable-interactivity`.
   - Sem WinGet, use a opção de usuário do [instalador oficial ou ZIP v2](https://www.autohotkey.com/download/). Para uso portátil permitido, extraia o ZIP em pasta própria e chame o binário pelo caminho completo.
   - Se o Windows bloquear a execução por política, pare a instalação e informe a restrição. Preserve UAC, políticas, antivírus e permissões.
   - Pronto quando o binário escolhido existe e a origem e o escopo estão identificados, ou o bloqueio está documentado.
2. **Separe carga de execução.**
   - No PowerShell, ajuste o exemplo ao caminho observado. Use `AutoHotkey32.exe` para Windows x86 ou DLL de 32 bits carregada no processo.
   ```powershell
   $raiz = Get-ItemPropertyValue 'HKCU:\Software\AutoHotkey' -Name InstallDir -ErrorAction Stop
   $ahk = (Resolve-Path -LiteralPath "$raiz\v2\AutoHotkey64.exe" -ErrorAction Stop).Path
   $arquivo = (Resolve-Path -LiteralPath '.\Painel.ahk' -ErrorAction Stop).Path
   & $ahk /ErrorStdOut=UTF-8 /Validate $arquivo 2>&1 | Out-String
   if ($LASTEXITCODE -ne 0) { throw "Falha de carga ($LASTEXITCODE)" }
   ```
   - Mantenha o pipe no PowerShell para aguardar o executável gráfico. Leia a primeira falha de carga em stderr. Veja [opções do v2](https://github.com/AutoHotkey/AutoHotkeyDocs/blob/v2/docs/Scripts.htm#validate).
   - Em outro PC ou ao suspeitar do ambiente, rode `& $ahk /ErrorStdOut=UTF-8 'S\assets\autohotkey\compatibilidade.ahk' 2>&1 | Out-String`. Troque `S` pela pasta desta skill. Exija `ok 1`, `A_IsAdmin=0` e `$LASTEXITCODE` igual a 0 para confirmar a prova sem elevação.
   - Execute o fluxo autorizado com dados de teste e observe o resultado. Use `& $ahk $arquivo` para iniciar o residente sem prender o terminal.
   - Pronto quando a carga passa e o efeito e a parada foram observados ou constam como pendentes. Separe a prova do ambiente da prova no aplicativo real.

## Armadilhas
| Sintoma | Evidência | Ação |
|---|---|---|
| Comando ausente | A instalação de usuário criou `InstallDir` no HKCU sem pôr o interpretador no PATH. | Use o caminho explícito. Evite depender do launcher ou da associação de `.ahk`. |
| Falso sucesso | `/Validate` deu 2 com parêntese aberto e 0 com `FileRead` de arquivo inexistente. Nenhum executou a primeira instrução. | Capture erros de execução com `try`/`catch`. Em lote, devolva código diferente de zero em caso de falha. |
| Dados divergentes | No Windows x64, as visões 32 e 64 de `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion` deram diretórios distintos para `ProgramFilesDir`. | Para chave redirecionada, guarde `A_RegView`, selecione `SetRegView(32)` ou `SetRegView(64)` e restaure a visão em `finally`. |
| Utilitário errado | Só o processo x86 em Windows x64 enxergou `Sysnative\cmd.exe`. | Para um binário nativo em [WOW64](https://learn.microsoft.com/windows/win32/winprog64/file-system-redirector), use `A_WinDir "\Sysnative"` só se `A_Is64bitOS && A_PtrSize = 4`. Nos demais casos, use `System32`. |
| Ponteiro truncado | `A_PtrSize` valeu 4 e 8 no mesmo Windows. | Em `DllCall`, use `Ptr` para HWND e ponteiros, `UInt` para DWORD e o tipo de retorno documentado. Calcule offsets e alinhamento pela arquitetura do processo. |
