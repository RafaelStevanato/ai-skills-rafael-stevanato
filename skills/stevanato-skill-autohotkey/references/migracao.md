# MIGRAR: equivalência do v1 no v2 (leia antes de converter um legado)
1. **Fixe o comportamento de origem.**
   - Preserve o arquivo v1 e registre cada gatilho, contexto, efeito, preferência e saída de emergência.
   - Marque dependências de `#Include`, bibliotecas externas e chamadas Win32 sensíveis à arquitetura.
   - Pronto quando cada fluxo tem um resultado comparável sem executar ações irreversíveis.
2. **Converta por comportamento.**
   - Troque comandos e expansões `%var%` por chamadas e expressões. Preserve aspas de texto literal.
   - Converta `#If` em `#HotIf` e `#IfWinActive` em `#HotIf WinActive(...)`.
   - Substitua rótulos de timers e `Gosub` por funções e reveja o escopo local das hotkeys.
   - Troque `ByRef` por `&` na declaração e na chamada. Confira o retorno ou a exceção de cada função que substitui `ErrorLevel`.
   - Para `Gui, Add` e g-labels, use controles e `OnEvent` conforme `gui.md`.
   - Confira a linha Coordenadas de `armadilhas.md` antes de reaproveitar posições do v1.
   - Pronto quando cada fluxo tem equivalente v2 conferido contra a origem ou divergência explícita, sem substituir o legado se faltar prova.
